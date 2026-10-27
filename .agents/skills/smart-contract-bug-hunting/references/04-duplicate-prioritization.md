# Target admission, economics and prior-art firewall

## Bounded admission

Set an initial two-hour admission budget, adjusted based on evidence. A credible candidate target requires explicit authorization, matching eligible code, accepted measurable harm, meaningful value/capability at risk, ordinary attacker reachability and a concrete novelty thesis.

For each factor record an evidence-backed low/medium/high or 0–5 score, plus uncertainty: scope certainty, source/deployment match, unaudited deployed change, accepted reachable impact, credible rewards, competition density, audit saturation, PoC cost, fees and reporting/dispute friction. Use hard exclusions before weighted ranking; a multiplied score is only a heuristic and should not conceal a critical zero.

Reject or block a target when scope, impact, test method or version is excluded; ordinary attacker powers do not suffice; deployed source/config cannot be established when required; the only interesting behavior is fixed, audited or a known issue; external permission is missing; or payout effort is unjustifiable. Old audited code is a lower priority, not proof of safety.

## Non-commodity opportunity lanes

1. Post-audit deployed code, configuration, roles or integration deltas.
2. Fix-commit archaeology: sibling guards, writers, call paths and regressions.
3. Feature composition and cross-position state interference.
4. Proxy, implementation, signer, domain, initializer and privilege provenance.
5. Oracle, bridge, adapter, token, hook and external-failure integration semantics.
6. Temporal retries, partial commits, stale roots and pause/migration behavior.
7. Equivalent route asymmetry in decimals, rounding, limits, fees and access checks.
8. Under-studied language, VM, proof or account-abstraction features.

For each relevant audit record actual reviewed commit, coverage exclusions and mitigations. Use three to five architecturally similar incidents or protocols by real state machine and trust model. Historical exploits generate experiments, not confirmed findings.

## Fix archaeology

Search local merged history and regression tests for patch, fix, accounting, guard, validate, auth, nonce, replay, root, fee, bounds, delegatecall and similar terms. For each candidate patch inspect old behavior, changed lines, restored invariant, regression test, all sibling writers, and scoped fixed/unfixed deployments. Check exact versions rather than transferring a finding from an old fix.

## Duplicate firewall

Create root-cause fingerprint **before** a deep PoC: state or authority corrupted; writer/validation step; broken invariant; downstream economic/authorization decision; ordinary attacker input and valid path; affected version/config; accepted measurable impact.

Compare it to available program known issues, audit findings, contest/bounty disclosures, open and merged fixes, governance discussion, historical source and the researcher's own previous ledgers. Ask before browsing/fetching external data. Missing sources remain **unverified overlap**.

- Same cause and path: likely duplicate. Stop unless program rules distinguish.
- Same root cause with a different damage manifestation: generally still duplicate.
- Independent missing guard, writer, version or remediation path: test after establishing distinct cause.
- Familiar symptom with different causal path: continue only with independent reproducible impact.
- Non-public previous report: preserve exact timestamps and evidence; do not claim novelty or accuse triagers.

Every search log includes query, source, version, date, result and remaining uncertainty. No public search hit is not proof of first discovery.

## Economics and stop-loss

Track time spent, setup cost, research lane, blocked actions, duplicate/rejected/reportable counts, fees and payout credibility. Work on one primary target with a backup. Close a hypothesis after decisive falsification, explicit budget exhaustion or the inability to form a permitted attack path; two arbitrary failed tests are not an automatic stop. Reopen when policy, scope, deployed version or concrete evidence changes.
