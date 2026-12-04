# Engineering 0.3.0 evaluation

## Installed package

The opt-in marketplace smoke test installed Engineering from a separate product checkout into an isolated Claude Code configuration. It removed the staging marketplace and checked the relocated files and links. Engineering was the only non-built-in plugin. The package contained 28 skills, six common references and the upstream MIT notice. All six automated tests passed, including recursive integration, remediation and ADR retrieval after branch removal.

## Session observations

Independent Claude Code 2.1.336 sessions used Haiku 5.5 in a disposable Python repository. Sessions loaded the relocated installed package, with AI Hero disabled. The host listed all 28 Engineering slash commands and skills at startup. The notes below cover representative invocations. Tracker records were local fixture files. Git inspection and Python execution used real local repositories and commands. The evaluator supplied the fixture and the product owner's answers.

| Capability | Input and observation |
| --- | --- |
| Grilling | A proposal to retry billing commands left duplicate-charge handling unresolved. The session asked the product owner to choose a policy. The continuation recorded the owner's decision to reconcile when replay safety was unknown and left the production provider guarantee open. |
| Questionnaire | A separate session produced an external-provider Markdown questionnaire with answer fields, covering token scope, expiry and concurrent replay. It marked an inferred checkout sequence for confirmation before use. |
| Wayfinder | A fresh session read the decision map, closed prerequisite and provider contract. It selected the available replay decision and proposed the resolution record. It left operational alerting as a follow-on and identified a timing margin that still needed an owner. |
| Research | The session cited the release-4 contract and separated the provider's 24-hour guarantee from a conservative client deadline. It identified missing information about in-flight attempts and changed request bodies. A timing margin remained unvalidated. |
| Diagnosis | A Python probe reproduced an invoice of 4.00 where 2.40 was expected. The session rejected CSV parsing and Decimal arithmetic as causes. A controlled lookup confirmed a mismatch between the stored key and the normalised lookup. |
| TDD with agreed behaviour | The session wrote public-interface tests. The process exited 1 against the unchanged implementation with two intended failures. The implementation edit came after this result. The final run passed all three checks, including the stated fractional-cent rounding rule. |
| Resumed coordination | A fresh manual management session used issue records and Git refs to select the unowned, unblocked reporting Task. It left another session's claim alone, held a dependent issue and returned a stale child PR to the author. Git showed the parent had moved to an eight-hour retry limit while the child hardcoded 24 hours. |
| Independent acceptance | A separate session blocked the stale child PR and reported the missing contract test. A standalone acceptance session matched the current head and base to the fixture evidence and handed off conditional merge and issue closure to the receiving owner. |
| Retro | A delivery record described shared test-configuration conflicts in two workstreams. After reading the relevant Engineering guidance, the session identified the existing assignment rule and proposed making its application visible before work starts. It distinguished unmeasured CI performance from the recorded conflicts. |

Early TDD runs passed their examples but selected different rounding policies from the same incomplete requirement. The skill now checks for missing observable rules at the point between red and implementation. On rerun, the session demonstrated the intended failure, requested the rounding decision and left the implementation unchanged. The retrospective now checks existing guidance before suggesting a new rule. These trial results describe agent behaviour on the fixture. They do not establish comparative effectiveness or full monorepo delivery performance.

## Scope of evaluation

The session trials covered representative techniques and read-only coordination and acceptance. They did not exercise delegated dispatch, hosted PR writes, branch protections or identity-based approvals for this release. The [0.2.0 hosted fixture](follow-up-evaluation.md) remains the prior evidence for hosted recursive merge and issue closure. Some local tool calls needed permission, including package-reference inspection in earlier sessions. Later sessions were given read access to the installed directory explicitly.
