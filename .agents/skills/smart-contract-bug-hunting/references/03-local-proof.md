# Local proof and evidence protocol

## Local-only execution

Run tests offline in an isolated workspace using already-present contracts/dependencies. Locally deploy authorized target contracts and fixtures to a local chain. Remote RPC forks, even read-only, need prior specific approval. **Never broadcast any production or public-testnet transaction** under this skill.

Before running scripts, inspect them for network calls, shell hooks, package installation, secrets exposure, destructive writes, broadcast flags or external endpoints. Do not run repository scripts blindly. Do not install missing tools without approval. Foundry, Forge, Anvil, Slither, fuzzers and invariant harnesses may be used only if already available. Log tool versions and exact commands. Scanner alerts are observations, not findings.

## Legitimate fixture versus attacker sequence

Clearly separate the three phases:

- **Legitimate setup:** local deployment, test owner initializing roles/configuration, plausible funded token reserves, normal positions/accounts, pinned time and starting balances. Test fixture minting or vm.deal may only establish realistic legitimate starting state.
- **Attacker actions:** ordinary attacker addresses, available powers and plausible capital, protocol-valid calldata and exact order. No impersonated owner/admin, compromised trusted roles, arbitrary storage writes, fabricated roots/proofs/signatures or impossible capital.
- **Excluded privileged actions:** list every role, fixture modification and cheatcode unavailable to the attacker. Privileged setup is not part of the alleged exploit.

A mock can replace a boundary only when its behavior is immaterial to the alleged cause. A permissive mock cannot prove exploitation of a real integration.

## Four required proof arms

1. Baseline: run legitimate operation under equivalent initial state. Measure balances, supply, escrow, authorization, roots, nullifiers, events and expected output.
2. Attack candidate: run a full valid attacker sequence and measure the invariant deviation and who bears any loss.
3. Negative control: remove a necessary attacker condition or exercise a claimed guard. Show rejection or absence of the measured damage.
4. Causal repair/mutation: in a disposable local copy change the suspected invariant-restoring line and check that the attack impact disappears while baseline behavior remains intact. If technically infeasible, record why and use another independent causal check.

For stateful fuzzing, only model reachable actions, preserve seeds, count reached operations, branches and transitions, and use conditional accounting assertions. A narrow passing fuzz run does not prove whole-system safety; surviving mutants show missing assertions, not exploitation.

## Evidence packet for every candidate

- Bounty policy, eligible scope and accepted impact.
- Source commit and source archive SHA-256; compiler, optimizer, IR, dependencies, VM and test runner.
- If verified with explicit RPC permission, chain, deployed address, proxy, implementation, exact block and hash.
- Legitimate setup, attacker-controlled actions and excluded privileged actions.
- Calldata, caller, order, proofs and source-event fixture hashes; realistic prerequisites and capital.
- Single reproducibility command, seed, original stdout/stderr and exit status, test assertions.
- Before/after measures of assets, supply, reserves, debt, fees, nullifiers, ownership or freeze duration.
- Baseline, candidate, negative control, causal-check outcome; independent reproduction result.
- Recovery/guard attempts, severity matrix fit, default/common/rare configuration, code lines and evidence labels.

Store sanitized test output in local test-logs and keep private keys, personal data and secrets out. A source-level idea or a failed/unrun PoC is not a confirmed vulnerability.

## Independent disproof

Perform a risk review independently checking attacker role, input validity, reachability and violated invariant, and a proof review rerunning the PoC from its written recipe without relying on the original explanation. Try alternative real caller/order/token/recovery/version assumptions that could make claimed loss disappear. Reject or downgrade if an ordinary guard, valid parameter, supported recovery or invalid prerequisite defeats the finding.
