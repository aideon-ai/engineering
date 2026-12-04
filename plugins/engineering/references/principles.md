# Engineering principles

## Design for independent work

Put implementation behind explicit [domain boundaries](domain-model.md). Plan only as far as necessary to create meaningful, verifiable [work items](work-model.md). Persist decisions and handoffs so a fresh coding session can act from the repository and tracker. The user selects the models and tools.

## Work from records

Use the [documentation model](documentation-model.md) to locate the authoritative record for each fact. Link to that record from issues, PRs and other documents. Carry current code, tests and documentation together when their behaviour or constraints change.

## Match the process to the change

Use the smallest set of activities that makes the work understandable, executable and verifiable. Start at any applicable skill. Clarification, diagnosis, research and prototyping can be handled directly or with available specialist skills. Use existing project tools, native Git and GitHub.

## Assign responsibilities

| Responsibility | Decision or output |
| --- | --- |
| Author | Implement the intended change and supply developer evidence. |
| Reviewer | Examine the proposed implementation and report defects and risks. |
| Verifier | Determine whether the examined state satisfies the stated outcome. |
| Parent integration owner | Combine accepted child changes and establish the parent outcome. |
| Receiving owner | Accept the proposed outcome, merge where applicable and confirm closure. |

Use a fresh session or reviewer for independent assurance. Review and verification can share a session proportionate to the risk and scope. Apply repository rules for approval and merge authority. The [Git lifecycle](git-lifecycle.md) and [verification rules](verification.md) describe the handoffs.
