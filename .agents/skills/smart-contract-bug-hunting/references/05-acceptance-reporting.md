# Ten-gate acceptance, private reporting and exact outcomes

Before promoting a candidate as reportable, record ten gates in gates.json. Each gate must have pass=true and a nonempty list of evidence paths. Missing evidence means gate failure or blocker. A status is internal and never authorizes disclosure.

## Ten acceptance gates

1. **Scope and provenance:** Explicitly in-scope deployed address or accepted source-only path, eligible asset and harm, correct chain, commit, proxy, implementation and configuration.
2. **Ordinary defeat:** The claimed impact is not defeated by a normal guard, valid parameter, ordering choice or supported recovery under the tested configuration. This is not a claim that no hypothetical recovery exists.
3. **Valid attacker input:** Realistic ordinary attacker permissions, plausible resources, legitimate starting state, correct calldata and supported call order.
4. **Audit gap:** Audit findings, security reviews and their exact versions checked; candidate not already covered, or a concrete unreviewed route is shown.
5. **Known-issue gap:** Program exclusions, known issues, advisories and accessible prior reports checked.
6. **Researcher novelty:** Root cause distinct from the researcher's own previously submitted, rejected and accepted issues.
7. **Measured harm:** Executable isolated local proof with accepted financial/control/freeze impact and before/after measurements.
8. **Severity/configuration:** Match explicit program matrix, likelihood, default/common/rare setup and recovery analysis.
9. **Version correctness:** Tested source/build/proxy/config exactly eligible; fixed and unfixed variants analyzed separately.
10. **Fix and duplicate overlap:** No matching public fixes, open PRs, audit report, contest issue or accessible prior report addressing this same root cause.

If external audit/fix/policy checks need unapproved network access, record them as unavailable and leave novelty gates unresolved. Multiple agreeing AI explanations do not pass any gate. A runnable local PoC does not establish deployed exploitability unless provenance is separately proven.

## Severity honesty

Quantify assets lost, unbacked issuance, access control change or valid liveness freeze. Record ordinary user prerequisite, reachable configuration, exposure, repeatability and workarounds. Match actual bounty-policy impact and likelihood matrix. No severity inflation for merely strange source code, rare specially staged setups or theoretical damage.

## Exactly six terminal outcomes

- reportable: all ten gates have evidence, private human-review draft only.
- reproduced but blocked by scope: valid local proof but deployed/eligible path not established or excluded.
- duplicate: same root cause already covered.
- known issue: expressly acknowledged or excluded.
- rejected with concrete disproof: normal guard, unattainable prerequisite or absence of harm defeats candidate.
- no report after bounded coverage: budget/selected priority lanes exhausted without a validated finding.

An internal blocked phase preserves temporary missing permissions or prerequisites and should close using the closest honest outcome with precise blocker. Never manufacture a finding to avoid an empty result.

## Private report template

Use the bundled assets/private-report-template.md with title and summary, policy/source/deployment provenance, normal attacker powers and legitimate fixture setup, exact offending line and invariant, complete valid call sequence and calldata, offline PoC command and fixtures, before/after outcomes, baseline, negative control and causal repair, configuration/severity/risk analysis, possible recovery, audits/fixes/duplicates checked, unresolved sources and suggested minimal remediation.

After completing evidence, stop and ask the user before any issue, pull request about the vulnerability, report submission, email, disclosure or public-chain interaction. Maintain report privately until expressly approved.
