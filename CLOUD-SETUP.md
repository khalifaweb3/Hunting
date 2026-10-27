# Codex Cloud setup from a phone

The skill is committed as extracted files at `.agents/skills/smart-contract-bug-hunting/`; you do not need to upload or extract a ZIP.

1. On your phone open https://chatgpt.com/codex and connect the private `khalifaweb3/Hunting` GitHub repository. Merge the reviewed skill pull request before selecting the main branch.
2. Create or open your Codex Cloud environment for the `Hunting` repository. Review any setup-script changes; install dependencies only with explicit approval. Disable runtime internet access for offline local-only hunts.
3. Start a new Codex task in this repository. Request that it read `AGENTS.md`, `.agents/skills/smart-contract-bug-hunting/SKILL.md`, and run `python3 .agents/skills/smart-contract-bug-hunting/scripts/self_test.py` (offline).
4. For an actual hunt, supply the authorized policy, in-scope code already present in the workspace, eligible version/commit, allowed tests and accepted impacts. Never treat a public URL or bounty advertisement alone as testing authorization.
5. Prompt: `Use $smart-contract-bug-hunting against the authorized, already-local source at [PATH] using local tests only. First verify scope and record authorization evidence. Maintain a checkpointed evidence ledger; do not make network calls, install dependencies, fetch repositories, use RPC, submit, publish, push or perform transactions without my specific approval. Stop at any scope or provenance ambiguity.`

Cloud task workspaces may be ephemeral. Preserve checkpoints in a private, user-approved location only; committing/pushing a research ledger is itself an external action requiring approval. Never commit credentials or embargoed vulnerability details.
