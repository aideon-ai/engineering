# Work model

## Delivery levels

| Level | Purpose | Completion target |
| --- | --- | --- |
| Epic | A large delivery outcome | The outcome works at its declared scope. |
| Feature | A cohesive capability increment | The capability works across its affected domains. |
| Story | A coherent requirement change | The affected requirements hold. |
| Task | A discrete change or verification activity | The scoped change or evidence meets the issue criteria. |

Skip levels that do not add a useful decision or boundary. A parent may have both intermediate work items and direct Tasks. Start work at any level that can be acted on. Defect, enhancement, migration and refactoring describe the nature of the work independently of its level. Technical requirements can directly describe system obligations. Use operational or administrative user stories when they explain who needs a quality attribute and why.

## Decomposition

1. Identify the parent outcome and where it can be verified.
2. Inspect the [domain model](domain-model.md) and repository contracts. Use a Feature for a cohesive delivery increment, even when multiple Features share a domain or a Feature spans domains.
3. Keep an ordinary implementation Task within one domain or defined technical package. Give it a useful result that can be tested within that boundary. Split changes across domains, settle shared contracts first and specify where the combined result will be verified.
4. Compare likely edits and generated writes across concurrent Tasks and active work. Check configuration, manifests and lockfiles, schemas, migration numbering and order, test infrastructure, generated artefacts, application composition and shared docs. For each overlap, assign one Task or the parent as owner, or sequence the competing changes. Record who can start immediately, what each blocker supplies and the safe merge order.
5. Stop when an issue can be implemented or verified without the planning session, and group changes whose independent tracking does not add value.

Integration and verification can be Tasks when separate ownership, dependencies or evidence warrant tracking. The [Git lifecycle](git-lifecycle.md) distinguishes integration changes from the parent's acceptance of child changes.

For substantial or parallel delivery, trace each changed requirement to the work that delivers it and to the level that verifies it. Trace each item back to the outcome, requirement or constraint that justifies it. Resolve conflicting versions of a requirement or contract. Assign missing work or evidence to an owner, record a justified exclusion or leave dependent work blocked. Use links in the existing records.

## Staged changes

**Prefactor when a prerequisite makes later changes safer or independently executable.** Isolate a behaviour-preserving change with its own outcome and regression evidence. Examples include moving a rule behind an existing interface and introducing a seam for a dependency. Make the prerequisite small enough to accept and merge before its consumers start.

**Use expand, migrate, contract for incompatible changes with supported consumers.**

1. Expand the provider with a compatible replacement. Verify representative old and new interactions. Record the supported overlap, version and recovery conditions.
2. Move owned consumers in independently verifiable batches. Track which accepted changes or deployed versions are required. Verify both the local results and the combined candidate at the receiving level.
3. Remove the old path when the exit evidence accounts for every supported consumer and, where relevant, persisted data and recovery. A repository search can establish the absence of local references. Use appropriate evidence for supported external consumers or deployed versions.

Make phases depend on the required outcome. When the prerequisite is a deployment or compatibility observation, a merge or closed work item alone is insufficient. Use the [interface record](../../plugins/engineering-design/skills/design-domains/assets/domain-and-interface.md#interface-contract) and work items to state owners, evidence and dependencies.

## Requirements reasoning

1. Start with the role or system obligation, operating context and underlying need. Trace related requirements, existing behaviour and constraints. Distinguish source-backed rules from assumptions and identify a decision owner for consequential gaps.
2. Give each consequential requirement one identifiable obligation. Check that it is necessary, traceable to a source, consistent with related rules and verifiable. Use Example Mapping if the intended result is unclear. Group concrete examples under the rule they illustrate. Work a typical case and a boundary, exception or counterexample with an observable result. Use a plausible conflicting interpretation to uncover questions. Preserve applicable rules on permissions, retries, duplicate effects and recovery.
3. Tie criteria to observable evidence. For quality requirements, name the measure, threshold, operating conditions and check. Leave thresholds open with a decision owner if they lack a source. Compare coverage against the parent outcome and identify decisions that prevent implementation or acceptance. Preserve design freedom unless a constraint is part of the requirement.

## Issue handoff

Record the intended outcome, scope, affected domains, relevant requirements or design links, dependencies, parent and acceptance criteria in proportion to the work. Identify who verifies the outcome and where when unclear. Link to a [proposed specification](documentation-model.md#proposed-specification) when the reasoning or change spans issues. A handoff is ready when another session can locate authoritative inputs, identify where it can act and determine how to demonstrate success.

Use the configured work tracker and readiness conventions to resolve qualified work references. Intake identifies and routes work. Triage assesses readiness and disposition. Use the [work item template](../../plugins/engineering-planning/skills/plan-tasks/assets/work-item.md) to publish or assess a record independently of where its information is stored.

## Work tracking capabilities

| Capability | Required outcome | Fallback when native support is unavailable |
| --- | --- | --- |
| Identity | Stable, resolvable work reference | Qualified document identifier or stable path |
| Hierarchy | Traceable parent when applicable | Explicit parent reference |
| Dependencies | Prerequisites and their required outcomes are known | Linked prerequisites with a description of the required outcome |
| Ownership | Current owner is identifiable | Recorded claim, release or transfer |
| Completion | Disposition is documented and discoverable | Record state and acceptance or rejection evidence in the work document |

Use native metadata where it records the same information. A prerequisite is satisfied when the required outcome is usable. Check its disposition and supporting evidence, including when the item is closed. Claims communicate ownership. Coordinate assignments through one assignment owner per workstream. For local tracking, place authoritative records where all participating sessions can use the same shared state.
