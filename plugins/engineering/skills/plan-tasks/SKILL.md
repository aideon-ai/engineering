---
name: plan-tasks
description: Plan independently actionable domain changes, integration changes, or verification Tasks.
---

# Plan tasks

1. Read the work item's scope, relevant parent criteria and the repository's domain documentation. Identify implementation boundaries, applicable contracts, prerequisites and where parent verification will occur.
2. Apply the [work model's decomposition rules](../../references/work-model.md#decomposition). Give each implementation Task a testable result within its domain or package. For concurrent changes, agree shared contracts using [design-domains](../design-domains/SKILL.md) and specify the relevant blockers and integration order. Use the [Git lifecycle](../../references/git-lifecycle.md#parent-integration) to decide whether there is a separate integration implementation Task.
3. Record Tasks or return actionable issue drafts with scope, links, dependencies, expected evidence and the intended receiving work item where applicable. Check that each can be started from its inputs by another session and that the parent outcome has a verification point. State the handoff for each Task. A change to code, tests or docs targets the receiving branch by PR. A Task that only runs checks hands off findings for acceptance.
