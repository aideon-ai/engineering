# Coordination rules

## Assignment readiness

An implementer can start when it can locate the intended outcome, owned scope, acceptance criteria, applicable requirements and prerequisites, the **Branch** and **Receiving branch** for a repository change, and the expected evidence. For evidence-only work, it also needs the examined state or the rule for selecting it. Existing records that supply these inputs are sufficient. Use native fields where they contain the same information.

A prerequisite is satisfied when its required outcome is usable, such as an accepted change, usable decision or verified contract. Check its disposition and supporting evidence, including when the item is closed. When the prerequisite is a deployment or compatibility observation, a merge or closed work item alone is insufficient.

## Overlaps and shared prerequisites

Keep an ordinary implementation Task within one domain or defined technical package. Compare likely edits and generated writes across concurrent Tasks and active work. Check configuration, manifests and lockfiles, schemas, migration numbering and order, test infrastructure, generated artefacts, application composition and shared docs. For each overlap, assign one Task or the parent as owner, or sequence the competing changes. Settle shared contracts before concurrent work depends on them, and specify where the combined result will be verified. Record who can start immediately, what each blocker supplies and the safe merge order.

Resolve conflicting versions of a requirement or contract. For missing work or evidence, assign an owner or record a justified exclusion. Otherwise, leave dependent work blocked.

## Tracking and ownership

| Capability | Required outcome | Fallback when native support is unavailable |
| --- | --- | --- |
| Identity | Stable, resolvable work reference | Qualified document identifier or stable path |
| Hierarchy | Traceable parent when applicable | Explicit parent reference |
| Dependencies | Prerequisites and their required outcomes are known | Linked prerequisites with a description of the required outcome |
| Ownership | Current owner is identifiable | Recorded claim, release or transfer |
| Completion | Disposition is documented and discoverable | Record state and acceptance or rejection evidence in the work document |

Claims communicate ownership. Coordinate assignments through one assignment owner per workstream. For local tracking, place authoritative records where all participating sessions can use the same shared state.

## Evidence validity

Evidence identifies the examined commit, the relevant receiving or candidate merge revision, criteria and contract versions where needed, environment, check and observed result.

When the head, base, contract, requirement or relevant environment changes, determine what the change invalidates. Retained evidence needs a recorded reason why it still applies to the new candidate. Refresh affected checks and evidence before acceptance. If applicability cannot be established, have the check rerun or leave the criterion unverified.
