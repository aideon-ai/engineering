# Evaluation

Engineering's evaluation combines automated checks, local fixtures and observed agent sessions. Each form of evidence supports a different conclusion.

| Evidence | What it establishes |
| --- | --- |
| Package and installation checks | The documented package files are available in a separate checkout. |
| Local Git fixtures | Branch integration, evidence recovery and historical record retrieval in the fixture. |
| Hosted exercises | The operations exercised on the hosting service identified in the evidence. |
| Recorded agent sessions | The observed behaviour under the recorded conditions. |

The 0.5.0 remediation exercises covered review scope, distinct review findings, sensitive data handling and staged contract migration. The migration included a simulated external consumer. Production effectiveness and cost per accepted outcome at scale remain open questions.

## Concurrent delivery

In a local exercise, two sessions adapted to a changed contract within their assigned packages. A fresh management session recovered progress from Git `worktrees` and simulated tracker records. The evaluator dispatched the work manually. The parent remained open because the same type check failed on both the baseline and candidate.

Read the [concurrent development trial](https://github.com/aideon-ai/engineering/blob/74d6858cc0253455fd1ce4a5d64f7eb42af21b5a/tests/engineering/concurrency-evaluation.md), the [evaluation index](https://github.com/aideon-ai/engineering/tree/main/tests/engineering) and the [0.5.0 remediation record](https://github.com/aideon-ai/engineering/blob/74d6858cc0253455fd1ce4a5d64f7eb42af21b5a/tests/engineering/quality-remediation.md) for the scope and limits of the results.

## Effort across the whole change

A shared contract can spare later sessions from repeating an investigation. It also lets a team choose models independently for planning, coding and assurance. To assess cost per accepted change, include coordination and remediation alongside planning, coding, review and verification.

In a paired trial on the Changesets repository, Engineering had lower coding costs and higher planning costs. Its reported total model cost was US$0.2032, compared with US$0.1822 for AI Hero. Tool permissions affected both runs. Both runs ended before feature acceptance. The figures cover the recorded sessions. They leave the cost per accepted feature unknown. [Paired trial record](https://github.com/fenrick/claude-skills/blob/aa749cbd53650cddfd66a42590d3cd0802c385e0/tests/engineering/follow-up-evaluation.md)
