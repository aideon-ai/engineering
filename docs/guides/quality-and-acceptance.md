# How to establish and use evidence

Quality starts with a requirement that can be understood and tested. Architecture makes the behaviour feasible, planning locates the relevant test seams and implementation builds checks alongside the change. Later assessment uses those earlier decisions and evidence.

| Activity | Useful result |
| --- | --- |
| Developer testing | A focused check demonstrates the expected failing baseline when feasible, then passes after the change. Expected results come from requirements or worked examples. |
| Review | Separate standards and design findings from findings about intended behaviour. Examine whether the tests would detect a regression. |
| Verification | Record pass, fail or unverified for each criterion, with the examined revision, environment and observed evidence. |
| Acceptance | The receiving owner checks whether the evidence is current and sufficient, then records the decision and confirms the merge and work disposition where applicable. |

A single independent session may review and verify a small change. For cross-domain behaviour, verify the combined candidate as well as the local changes. When a required check cannot run or relevant evidence becomes stale, record the criterion as unverified and route the gap to its owner.

See the [review and verification records](../../plugins/engineering-assurance/skills/verify/assets/review-and-verification.md) for the expected outputs. Use the [evidence validity rules](../methodology/verification.md#evidence-validity) when the examined software or requirements change.
