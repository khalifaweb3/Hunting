# Durable state, checkpoints, recovery and bounded closure

Keep research files in a user-approved hunt directory **outside** the audited repository; never overwrite existing user data. Use the local scripts/huntctl.py command for append-only bookkeeping, not execution against contracts.

## Minimum directory structure

- state.json: phase, target slug, timestamps, time budget, next action and permission blocker.
- target.json: authorization evidence, policy snapshot, in-scope chains/addresses/source paths and accepted harms; exact tested commit/deployment facts, exclusions and approved methods.
- gates.json: ten numbered gates with boolean pass and direct evidence paths.
- events.jsonl: append-only initialization, decisions, transitions, commands and checkpoints.
- hypotheses.jsonl: observations, disproved leads, reproduced candidates and root-cause fingerprint with references.
- progress.md: dated preflight, actions, budget use, uncertainty, current lane, next falsifier, stop condition.
- coverage.md: denominator for actual in-scope files, dependency closure, contextual files, entry points, branches, state-machine transitions and feature composition cells.
- test-logs/: sanitized original commands, stdout, stderr, seeds and fixture hashes; never include secrets.
- private-report.md: create only when there is reproducible measured accepted impact.

## Checkpoint discipline

Before each experiment, save scope/version, attacker capabilities, precise invariant, hypothesis ID, expected difference, disproof plan, baseline command and current repository HEAD. After each experiment preserve exact command, exit code, raw output, changed balances/state, observed negative control, timestamps, disposition and next action. Do not silently delete rejected or blocked leads.

Every material claim receives its **strongest** label: code, deployed-readonly, local-reproduction, primary-docs, inference or unverified. Only direct appropriate evidence can support reportable reachability, source eligibility or measured harm; model statements and inference do not.

## Resume protocol

1. Open state, latest events and target adapter.
2. Recheck local repository HEAD, working-tree changes, toolchain and recorded scope. Any deployed state facts must refer to an explicitly approved read-only snapshot with chain/block/hash.
3. If authorization, code version, build settings, configuration or relevant evidence changed, block and ask; do not apply old PoC conclusions to a different target.
4. Load only relevant references for the current phase. Check previous experiments/fingerprints before retesting. Reopen only when a concrete change or new counterexample justifies.
5. Record hours used, highest-value untested lane, smallest next decisive experiment and required approvals.

## Coverage denominator and closure

Record files actually read, dependencies affecting the exploit, excluded dependencies and reason, functions and branches actually exercised, handler operations reached, composition cells covered and unresolved questions. Tool output or reading a few important files is not comprehensive coverage.

Stop when a gate-passing candidate exists, each selected high-value lane has a disposition, the timebox is exhausted, authorization is lost, or there is no plausible ordinary attacker path. Before no-report closure, run one last permitted local falsification of the highest-impact remaining hypothesis if budget allows. Preserve untested directions in the conclusion.

If awaiting permission, ask a **specific** approval question identifying operation, endpoint/service, data transmitted and purpose. Approval for installing the current skill to a GitHub review branch does not authorize future searches, RPC calls, contract interactions, pushes or report submissions.
