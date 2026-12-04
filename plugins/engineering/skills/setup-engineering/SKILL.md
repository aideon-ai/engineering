---
name: setup-engineering
description: Discover and establish Engineering conventions for a greenfield repository or existing application.
disable-model-invocation: true
---

# Setup Engineering

1. **Inspect the repository.** Locate the GitHub remote and tracker conventions, triage labels and PR request policy. Find existing agent guidance, domain or package boundaries, documentation maps, glossaries and ADRs. Identify project checks, the default branch, receiving branch and merge conventions. Distinguish observations from assumptions and gaps.
2. **Propose a minimal setup.** For an existing application, keep useful naming, documentation layout and tracker conventions. Where routing or discoverability is unclear, add short pointers to existing sources. For a greenfield application, establish where to find tracker conventions, requirements, domain documentation and significant decisions as they arise. Use the [work model](../../references/work-model.md), [documentation model](../../references/documentation-model.md) and [Git lifecycle](../../references/git-lifecycle.md) for shared rules.
3. **Apply the authorised additions.** Update the existing agent entry point and the local convention documents it points to. Resolve the intended repository before any authorised tracker changes. Keep existing labels and configure role mappings where needed. Track any proposed architecture, documentation migration or backlog changes separately. A setup invocation alone authorises no remote changes.
4. **Check discoverability.** From the repository root, follow the entry point to the tracker, readiness conventions, domain docs or map, project checks and branch guidance. Report unresolved adoption blockers. Re-running setup on a configured repository should reuse the existing guidance and make only necessary changes.
