# Work model

## Delivery levels

| Level | Purpose | Completion target |
| --- | --- | --- |
| Epic | A significant delivery outcome | The outcome works at its declared scope. |
| Feature | A cohesive capability increment | The capability works across its affected domains. |
| Story | A coherent requirement change | The affected requirements hold. |
| Task | A discrete change or verification activity | The scoped change or evidence meets the issue criteria. |

Skip levels that add no useful decision or boundary. A parent may have both intermediate work items and direct Tasks. Start work at any actionable level. Defect, enhancement, migration and refactoring describe the nature of the work independently of its level. Technical requirements can directly describe system obligations. Use operational or administrative user stories when they explain who needs a quality attribute and why.

## Decomposition

1. Identify the parent outcome and where it can be verified.
2. Inspect the [domain model](domain-model.md) and repository contracts. Use a Feature for a cohesive delivery increment, even when multiple Features share a domain or a Feature spans domains.
3. Keep an ordinary implementation Task within one domain or defined technical package. Give it a meaningful result that can be tested within that boundary. Split changes across domains, settle shared contracts first and specify where the combined result will be verified.
4. Record prerequisite work and the point at which each dependency is ready. Assign shared scaffolding and configuration to one owner and identify which Tasks depend on it. Contract readiness, implementation readiness and merge order may differ.
5. Stop when an issue can be implemented or verified without the planning session. Group changes whose independent tracking adds no value.

Integration and verification can be Tasks when separate ownership, dependencies or evidence warrant tracking. The [Git lifecycle](git-lifecycle.md) distinguishes integration changes from the parent's acceptance of child PRs.

## Issue handoff

Record the intended outcome, scope, affected domains, relevant requirements or design links, dependencies, parent and acceptance criteria in proportion to the work. Identify who verifies the outcome and where when unclear. Link to a [proposed specification](documentation-model.md#proposed-specification) when the reasoning or change spans issues. A handoff is ready when another session can locate authoritative inputs, identify where it can act and determine how to demonstrate success.

Use the repository's GitHub issue types, labels and triage conventions where applicable. Use parent or sub-issue relationships for decomposition and blocking relationships for dependencies, with explicit issue links if the native relationship is unavailable. Intake identifies and routes work. The project's triage conventions govern readiness and disposition.
