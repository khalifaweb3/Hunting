#!/usr/bin/env python3
"""Offline, append-only bookkeeping for a permissioned smart-contract hunt.

This program never opens sockets, executes external commands, tests contracts,
reads secrets, sends reports, or changes a target repository.
"""

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import tempfile


PHASES = ("intake", "preflight", "dossier", "model", "experiment", "candidate", "blocked")
OUTCOMES = (
    "reportable",
    "reproduced but blocked by scope",
    "duplicate",
    "known issue",
    "rejected with concrete disproof",
    "no report after bounded coverage",
)
TRANSITIONS = {
    "intake": {"preflight", "blocked", *OUTCOMES},
    "preflight": {"dossier", "blocked", *OUTCOMES},
    "dossier": {"model", "blocked", *OUTCOMES},
    "model": {"experiment", "blocked", *OUTCOMES},
    "experiment": {"candidate", "model", "blocked", *OUTCOMES},
    "candidate": {"experiment", "blocked", *OUTCOMES},
    "blocked": {"intake", "preflight", "dossier", "model", "experiment", "candidate", *OUTCOMES},
}
LABELS = ("code", "deployed-readonly", "local-reproduction", "primary-docs", "inference", "unverified")


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def output_json(value):
    print(json.dumps(value, indent=2, sort_keys=True))


def read_json(path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def write_atomic(path, data):
    """Never leave a partially written JSON state during interrupted execution."""
    descriptor, temporary = tempfile.mkstemp(prefix=".huntctl-", dir=str(path.parent))
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump(data, stream, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def append_event(folder, action, payload):
    event = {"at": now(), "action": action, **payload}
    with (folder / "events.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def directory(value):
    path = Path(value).expanduser().resolve()
    if not path.is_absolute():
        raise ValueError("Hunt directory must resolve to an absolute path")
    return path


def require_hunt(folder):
    for name in ("state.json", "target.json", "gates.json", "events.jsonl"):
        if not (folder / name).is_file():
            raise ValueError(f"Not an initialized hunt; missing {name}")
    state = read_json(folder / "state.json")
    if state.get("phase") not in PHASES + OUTCOMES:
        raise ValueError("Unknown phase in state.json")
    return state


def initialize(folder, target):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}", target):
        raise ValueError("Target name must be 1-80 alphanumeric, dash or underscore characters")
    if folder.exists():
        raise ValueError("Destination already exists; refusing to overwrite existing files")
    folder.mkdir(parents=True)
    (folder / "test-logs").mkdir()
    started = now()
    write_atomic(folder / "state.json", {
        "schema": 1,
        "target": target,
        "phase": "intake",
        "started_at": started,
        "updated_at": started,
        "time_budget_hours": None,
        "spent_hours": 0,
        "next_action": "Obtain explicit scope and local testing authorization.",
        "permission_blocker": None,
        "completed_hypotheses": [],
    })
    write_atomic(folder / "target.json", {
        "target": target,
        "authorized": False,
        "authorization_evidence": "",
        "policy_snapshot": "",
        "scope": {"chains": [], "addresses": [], "source_paths": [], "accepted_impacts": []},
        "repository_path": "",
        "commit": "",
        "deployment_verified": False,
        "deployment_provenance": "",
        "testing_methods_allowed": ["offline-local-only"],
        "approved_external_actions": [],
        "exclusions": [],
    })
    write_atomic(folder / "gates.json", {str(i): {"pass": False, "evidence": []} for i in range(1, 11)})
    (folder / "events.jsonl").touch()
    (folder / "hypotheses.jsonl").touch()
    (folder / "progress.md").write_text(
        f"# {target} research log\n\nStarted: {started}\n\n"
        "## Bounded controls\n\n- Highest-value lanes: TBD\n- Accepted impact: TBD\n"
        "- Decisive experiments: TBD\n- Time budget: TBD\n- Stop condition: TBD\n\n"
        "## Progress and approvals\n\n- Awaiting exact authorization.\n", encoding="utf-8")
    (folder / "coverage.md").write_text(
        "# Evidence-backed coverage\n\n"
        "| Denominator | Inspected/tested | Exclusions or missing |\n"
        "| --- | --- | --- |\n"
        "| In-scope files | 0 | Unresolved scope |\n"
        "| Required dependency closure | 0 | Unresolved |\n"
        "| Contextual dependencies | 0 | Unresolved |\n"
        "| Functions and entry points | 0 | Unresolved |\n"
        "| Branches and transitions | 0 | Unresolved |\n"
        "| Composition cells | 0 | Unresolved |\n", encoding="utf-8")
    append_event(folder, "init", {"target": target, "phase": "intake"})
    output_json({"directory": str(folder), "phase": "intake", "network_actions": 0})


def advance(folder, destination, reason, evidence):
    state = require_hunt(folder)
    origin = state["phase"]
    if origin in OUTCOMES:
        raise ValueError("Terminal outcome is immutable; start a new bounded hunt to reopen")
    if destination not in TRANSITIONS[origin]:
        raise ValueError(f"Invalid transition: {origin} -> {destination}")
    if not reason.strip() or not evidence.strip():
        raise ValueError("Record a concrete reason and evidence path/reference for each transition")
    if destination in {"preflight", "dossier", "model", "experiment", "candidate", "reportable"}:
        target = read_json(folder / "target.json")
        if not target.get("authorized") or not target.get("authorization_evidence"):
            raise ValueError("Authorization is not evidenced in target.json; remain at intake/blocked")
    if destination == "reportable":
        target = read_json(folder / "target.json")
        scoped = target.get("scope", {})
        if not (scoped.get("addresses") or scoped.get("source_paths")):
            raise ValueError("Cannot classify as reportable without explicit scoped targets")
        if not scoped.get("accepted_impacts"):
            raise ValueError("Cannot classify as reportable without a policy-accepted impact")
        if not target.get("commit"):
            raise ValueError("Cannot classify as reportable without pinned tested source commit")
        gates = read_json(folder / "gates.json")
        missing = [
            i for i in range(1, 11)
            if not isinstance(gates.get(str(i)), dict)
            or gates[str(i)].get("pass") is not True
            or not gates[str(i)].get("evidence")
        ]
        if missing:
            raise ValueError(f"Cannot classify as reportable: gates missing proof: {missing}")
    state["phase"] = destination
    state["updated_at"] = now()
    state["next_action"] = "Human review required; no external submission." if destination in OUTCOMES else ""
    write_atomic(folder / "state.json", state)
    append_event(folder, "transition", {"from": origin, "to": destination, "reason": reason, "evidence": evidence})
    output_json({"phase": destination, "outcome": destination if destination in OUTCOMES else None})


def note(folder, text, label, evidence):
    require_hunt(folder)
    if not text.strip() or not evidence.strip():
        raise ValueError("Note and evidence reference are required")
    append_event(folder, "evidence", {"text": text, "label": label, "evidence": evidence})
    print("Evidence checkpoint appended locally.")


def lead(folder, identifier, fingerprint, sequence, status, evidence):
    require_hunt(folder)
    if not all(part.strip() for part in (identifier, fingerprint, sequence, status, evidence)):
        raise ValueError("Lead fields cannot be empty")
    item = {"at": now(), "id": identifier, "fingerprint": fingerprint,
            "attacker_valid_sequence": sequence, "status": status, "evidence": evidence}
    with (folder / "hypotheses.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(item, sort_keys=True) + "\n")
    append_event(folder, "hypothesis", {"id": identifier, "status": status, "evidence": evidence})
    print("Hypothesis appended locally.")


def check(folder):
    state = require_hunt(folder)
    target = read_json(folder / "target.json")
    gates = read_json(folder / "gates.json")
    missing = [str(i) for i in range(1, 11) if str(i) not in gates]
    passed = [str(i) for i in range(1, 11)
              if isinstance(gates.get(str(i)), dict)
              and gates[str(i)].get("pass") is True and bool(gates[str(i)].get("evidence"))]
    result = {"phase": state["phase"], "authorized": bool(target.get("authorized")),
              "authorization_evidenced": bool(target.get("authorization_evidence")),
              "passing_gates_with_evidence": passed, "missing_gate_records": missing}
    output_json(result)
    return 1 if missing or (state["phase"] == "reportable" and len(passed) != 10) else 0


def main():
    parser = argparse.ArgumentParser(description="Offline smart-contract hunt ledger; no external actions")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "show", "advance", "note", "lead", "check"):
        sub.add_parser(name)
    for name, instance in sub.choices.items():
        instance.add_argument("--dir", required=True, help="Local hunt directory, outside target repository")
        if name == "init":
            instance.add_argument("--target", required=True)
        elif name == "advance":
            instance.add_argument("--to", required=True, choices=list(PHASES) + list(OUTCOMES))
            instance.add_argument("--reason", required=True)
            instance.add_argument("--evidence", required=True)
        elif name == "note":
            instance.add_argument("--text", required=True)
            instance.add_argument("--label", choices=LABELS, required=True)
            instance.add_argument("--evidence", required=True)
        elif name == "lead":
            instance.add_argument("--id", required=True)
            instance.add_argument("--fingerprint", required=True)
            instance.add_argument("--sequence", required=True)
            instance.add_argument("--status", required=True,
                                  choices=("observation", "hypothesis", "reproduced", "rejected",
                                           "scope-ambiguous", "blocked", "duplicate", "known-issue", "reportable"))
            instance.add_argument("--evidence", required=True)
    args = parser.parse_args()
    try:
        folder = directory(args.dir)
        if args.command == "init":
            initialize(folder, args.target)
        elif args.command == "show":
            output_json(require_hunt(folder))
        elif args.command == "advance":
            advance(folder, args.to, args.reason, args.evidence)
        elif args.command == "note":
            note(folder, args.text, args.label, args.evidence)
        elif args.command == "lead":
            lead(folder, args.id, args.fingerprint, args.sequence, args.status, args.evidence)
        elif args.command == "check":
            return check(folder)
        return 0
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"huntctl: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
