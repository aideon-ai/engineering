# Staged changes

## Prefactor

Prefactor when a prerequisite makes later changes safer or independently executable. Isolate a behaviour-preserving change with its own outcome and regression evidence. Examples include moving a rule behind an existing interface and introducing a seam for a dependency. Keep the prerequisite small enough to accept and merge before its consumers start.

## Expand, migrate, contract

Use expand, migrate, contract for incompatible changes with supported consumers.

1. Expand the provider with a compatible replacement. Verify representative old and new interactions. Record the supported overlap, version and recovery conditions.
2. Move owned consumers in independently verifiable batches. Track which accepted changes or deployed versions are required. Verify both the local results and the combined candidate at the receiving level.
3. Remove the old path when the exit evidence accounts for every supported consumer and, where relevant, persisted data and recovery. A repository search can establish the absence of local references. Use appropriate evidence for supported external consumers or deployed versions.

Make phases depend on the required outcome. When the prerequisite is a deployment or compatibility observation, a merge or closed work item alone is insufficient. Use the interface contract's compatibility section and the work items to state owners, evidence and dependencies. The compatibility section records constraints, versioning and supported overlap. Where versions coexist, it identifies the migration owner and the transition and recovery conditions. It also identifies the evidence required before retirement.
