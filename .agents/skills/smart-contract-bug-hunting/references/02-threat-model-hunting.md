# Threat modeling, invariants and creative hunting

## Deep-dive goal card

Before an experiment, record the exact scoped surface and tested commit, asset or capability at risk, ordinary attacker permissions and realistic capital, accepted measurable impact, falsifiable invariant, relevant state writers and readers, authorized setup, valid transaction sequence, strongest counterargument, cheapest falsifier, budget and stop condition.

## Three-pass reading

1. Familiarity: examine every in-scope source file and the dependency closure that materially affects behavior. Summarize entry points, state transitions, external calls, delegate calls, modules, hooks, callbacks, proof checks, access control, token flow and low-level assembly.
2. Critical reasoning: express assets, shares, debts, reserves, fees, claims, limits, roots, domains and nullifiers with correct units and equations. Build a writer-reader matrix, authority graph, feature composition matrix, temporal model and invariant list. Identify what later financial or authorization decision consumes each state variable.
3. Skeptical QA: reread the entire call chain. Try a valid alternate caller, ordering, token, callback success/revert, price/root freshness, epoch, pause, upgrade, retry or supported recovery. Record disproof, not merely the path that supports the theory.

## Invariant record

For each invariant capture ID, scoped version and exact code lines; assets and units; valid preconditions, starting state and actor roles; every writer and associated validation; downstream readers; expected balances, supply, backing, reserves, debt, nullifier or ownership; rejection and recovery behavior; minimum accepted deviation; baseline and negative-control plan; and strongest evidence label.

State-writer symmetry: compare all writers for authorization, validation, units, total/supply updates and cleanup. A missing guard or asymmetric update is a hypothesis until an attacker-reachable impact is measured.

Feature composition: compare deposit, withdraw, bridge, claim, migrate, rebalance, pause, upgrade, yield, emergency paths, callbacks, retries and module calls, as applicable. Test both operation orders. Trace whether feature A changes state under assumptions feature B does not enforce.

Authority and trust: build a graph of users, owners, relayers, verifiers, oracles, adapters, routers, hooks, modules, EntryPoints, keepers and bridge agents. A role cannot be assumed compromised or attacker-controlled. For proof systems trace roots, nullifiers, source/destination domains and verifier keys.

Temporal model: reason about epochs, deadlines, oracle staleness, finality, partial commits, upgrade boundaries, retries and paused settlement.

Semantic validity: compare state mutation checks with fee/credit/limit accounting, event emission, authorization, proof checks, nonce/nullifier consumption, and retry behavior. Seek credits/releases without matching debits or commitments.

## Structured creativity lenses

Apply one controlled variation at a time to a protocol-valid transition:

1. Reorder supported operations.
2. Repeat, retry, replay or batch a valid sequence.
3. Omit optional callbacks, cleanup or acknowledgement through a legitimate failure case.
4. Substitute a valid caller, recipient, token, relayer, root, domain or route.
5. Delay across a limit, oracle window, pause, epoch, upgrade or finality boundary.
6. Nest real callbacks, self-calls, multicalls, hooks or module interactions.
7. Compose a writer in feature A with a decision in feature B under mismatched units or authority.
8. Stress zero/one/max, first/last user, decimals, rounding and exhaustion.

Use three seams: flow (callbacks, partial commits, stale snapshots), numerical (units, precision, thresholds) and trust (authority, root, domain, price or time differences). Transfer invariant mechanisms from prior incidents, not just bug-class names.

## Target-specific questions

Which public method writes each high-value variable? Can claims or cross-chain messages replay? Can value or credit appear without debit or proof? Do sibling paths share authorization and cleanup? Can donation, rebasing, deflationary tokens or valid callbacks corrupt accounting? Do pause, retry and migration eventually settle exactly once? Can initialization or upgrade expose a public window? Does wrapper/multicall/delegatecall bypass path-level checks? Which guard or supported recovery refutes the attack?

Answer with code/line, evidence or local tests. Unknown remains unknown. Hypotheses must name caller, full sequence, legitimate setup, expected state delta, falsifier and accepted impact. Cluster by causal root, preserve rejected attempts, and never upgrade AI intuition into proof.
