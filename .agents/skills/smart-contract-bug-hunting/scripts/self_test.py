#!/usr/bin/env python3
"""Exercise local checkpoint CLI without network or target-contract execution."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile


TOOL = Path(__file__).with_name("huntctl.py")


def run(*args, expected=0):
    result = subprocess.run([sys.executable, str(TOOL), *args],
                            capture_output=True, text=True, timeout=15, check=False)
    assert result.returncode == expected, (args, result.stdout, result.stderr)
    return result


def main():
    with tempfile.TemporaryDirectory(prefix="huntctl-test-") as scratch:
        folder = Path(scratch) / "hunt"
        run("init", "--dir", str(folder), "--target", "example-vault")
        run("check", "--dir", str(folder))
        run("advance", "--dir", str(folder), "--to", "preflight",
            "--reason", "locally approved", "--evidence", "policy.md", expected=2)
        target = json.loads((folder / "target.json").read_text(encoding="utf-8"))
        target["authorized"] = True
        target["authorization_evidence"] = "signed engagement policy"
        (folder / "target.json").write_text(json.dumps(target), encoding="utf-8")
        for phase in ("preflight", "dossier", "model", "experiment", "candidate"):
            run("advance", "--dir", str(folder), "--to", phase, "--reason", "local phase complete",
                "--evidence", f"{phase}-notes.md")
        run("advance", "--dir", str(folder), "--to", "reportable",
            "--reason", "claim", "--evidence", "poc.log", expected=2)
        run("lead", "--dir", str(folder), "--id", "H-001", "--fingerprint", "unit mismatch",
            "--sequence", "ordinary user deposits then withdraws", "--status", "hypothesis",
            "--evidence", "test-logs/example.log")
        run("note", "--dir", str(folder), "--text", "local fixture confirms a guard",
            "--label", "local-reproduction", "--evidence", "test-logs/example.log")
        run("advance", "--dir", str(folder), "--to", "rejected with concrete disproof",
            "--reason", "guard blocks candidate", "--evidence", "test-logs/example.log")
        run("advance", "--dir", str(folder), "--to", "model", "--reason", "try again",
            "--evidence", "none", expected=2)
        assert len((folder / "events.jsonl").read_text(encoding="utf-8").splitlines()) == 9
        accepted = Path(scratch) / "accepted"
        run("init", "--dir", str(accepted), "--target", "authorized-vault")
        target = json.loads((accepted / "target.json").read_text(encoding="utf-8"))
        target.update({"authorized": True, "authorization_evidence": "signed scope",
                       "commit": "0123456789abcdef"})
        target["scope"]["source_paths"] = ["src/Vault.sol"]
        target["scope"]["accepted_impacts"] = ["unauthorized withdrawal"]
        (accepted / "target.json").write_text(json.dumps(target), encoding="utf-8")
        gates = {str(i): {"pass": True, "evidence": [f"gate-{i}-proof.txt"]}
                 for i in range(1, 11)}
        (accepted / "gates.json").write_text(json.dumps(gates), encoding="utf-8")
        for phase in ("preflight", "dossier", "model", "experiment", "candidate", "reportable"):
            run("advance", "--dir", str(accepted), "--to", phase,
                "--reason", "independently verified local evidence",
                "--evidence", "local-proof.txt")
        run("check", "--dir", str(accepted))
    print("PASS: offline initialization, authorization gate, transitions, leads, events and closure")


if __name__ == "__main__":
    main()
