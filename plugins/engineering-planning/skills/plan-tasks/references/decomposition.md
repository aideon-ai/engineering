# Task decomposition

A Task is a discrete change or verification activity. It is complete when the scoped change or evidence meets the issue criteria.

## Domains and Task size

A domain is a persistent unit of software with a coherent purpose, bounded responsibilities and public contracts. A module, package, library, subsystem or technical capability can be a domain. Domains may be vertical or horizontal and may contain smaller domains. Prefer deep modules that hide substantial complexity behind a small interface. A session should be able to understand and verify a domain without loading most of the application.

Inspect existing code, tests, callers and terminology. Identify responsibility ownership, what is excluded, dependencies and where changes currently spread. Keep an application-sized outcome decomposable into smaller domains.

Assess cognitive load from the number and diversity of user stories, breadth of responsibility, interface complexity and dependency fan-out. Also assess the amount of code and tests needed for ordinary work. Use project-configured thresholds as prompts for assessment. Establish the reason for retaining, splitting or deepening a domain using these signals.

## Decomposition and shared resources

1. Identify the parent outcome and where it can be verified.
2. Inspect the repository's [domains](#domains-and-task-size) and contracts.
3. Keep an ordinary implementation Task within one domain or defined technical package. Give it a useful result that can be tested within that boundary. Split changes across domains, settle shared contracts first and specify where the combined result will be verified.
4. Compare likely edits and generated writes across concurrent Tasks and active work. Check configuration, manifests and lockfiles, schemas, migration numbering and order, test infrastructure, generated artefacts, application composition and shared docs. For each overlap, assign one Task or the parent as owner, or sequence the competing changes. Record who can start immediately, what each blocker supplies and the safe merge order.
5. Stop when an issue can be implemented or verified without the planning session. Group changes when tracking them separately does not add value.

Integration and verification can be Tasks when separate ownership, dependencies or evidence warrant tracking. A parent may have both intermediate work items and direct Tasks.

## Traceability

For substantial or parallel delivery, trace each changed requirement to the work that delivers it and to the level that verifies it. Trace each item back to the outcome, requirement or constraint that justifies it. Resolve conflicting versions of a requirement or contract. Assign missing work or evidence to an owner or record a justified exclusion. Otherwise, leave dependent work blocked. Use links in the existing records.

## Receiving branch

A repository-changing Task branches from its declared receiving branch. Root work uses the project default unless another destination is agreed. Child work uses the parent branch, so the parent branch must be reachable before children need to branch from it.

## Parent integration

The parent owner accepts child changes progressively in dependency order. Each child targets the parent branch. After each batch of accepted children, the parent owner reconciles contracts, code, tests and documentation and verifies the combined state. The parent branch is the base for subsequent work. Once the required child work and parent criteria are satisfied, the parent change request goes to its own receiving branch for review, verification and acceptance at that level.

Use an integration implementation Task for independently tracked repository changes such as composition, conflict remediation after a merge or shared documentation reconciliation. It branches from the parent after the necessary prerequisites are merged and submits its change to that parent. Resolve routine merge conflicts on the relevant child branch before acceptance. Accept the parent on its existing issue and branch.
