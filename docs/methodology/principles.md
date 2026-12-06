# Engineering principles

## Design for independent work

Put implementation behind explicit [domain boundaries](domain-model.md). Plan only as far as necessary to create meaningful, verifiable [work items](work-model.md). Persist decisions and handoffs so a fresh coding session can act from the repository and tracker. The user selects the models and tools.

## Work from records

Use the [documentation model](documentation-model.md) to locate the authoritative record for each fact. Link to that record from work items, change requests and other documents. Carry current code, tests and documentation together when their behaviour or constraints change.

## Match the process to the change

Use the smallest set of activities that makes the work understandable, executable and verifiable. Start at any applicable skill. Use the [engineering guide](../../plugins/engineering-core/skills/engineering-guide/SKILL.md) for example routes and session boundaries. Use native Git and the repository’s configured work tracking, review and verification tools.

## Establish quality throughout delivery

Define verifiable behaviour in requirements, assess designs against it, and plan work that can demonstrate it independently. Build evidence as work progresses. Review the implementation, verify the examined outcome and use the evidence in acceptance. Apply these considerations within the activities needed for the change.

## Assign responsibilities

| Responsibility | Decision or output |
| --- | --- |
| Author | Implement the intended change and supply developer evidence. |
| Reviewer | Examine the proposed implementation and report defects and risks. |
| Verifier | Determine whether the examined state satisfies the stated outcome. |
| Parent integration owner | Combine accepted child changes and establish the parent outcome. |
| Receiving owner | Accept the proposed outcome, merge where applicable and confirm closure. |

Use a fresh session or reviewer for independent assurance. Review and verification can share a session proportionate to the risk and scope. Apply repository rules for approval and merge authority. The [Git lifecycle](git-lifecycle.md) and [verification rules](verification.md) describe the handoffs.

## Discover repository configuration

Start at the repository’s agent entry point or existing project conventions. Open only the guidance needed now.

| Guidance | Use it to |
| --- | --- |
| Work tracker | Locate or update work, decisions, relationships and ownership. |
| Triage roles | Interpret or record readiness and disposition. |
| Git workflow | Select refs and worktrees, submit or review changes, and confirm merges. |
| Domain documentation | Locate requirements, contracts, glossaries and decisions. |
| Verification | Find applicable checks, prerequisites and durable evidence. |

Equivalent existing conventions are sufficient. Resolve only missing information that affects the current action. Use [setup](../../plugins/engineering-core/skills/setup-engineering/SKILL.md) when establishing or revising repository conventions.

## Workflow transitions

Use an available destination skill when the next activity fits the session. If it is unavailable, give the recipient the command, intended outcome and link to the work item, proposal, decision or evidence they need. Keep any recorded dependencies or unresolved questions with that artefact. Complete the current activity within its own scope.
