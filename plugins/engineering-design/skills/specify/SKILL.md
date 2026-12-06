---
name: specify
description: Write a persistent proposed specification for an intended product, technical, or architectural change.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Specify

1. Read the request, relevant issues, current requirements and code. Pin the baseline revision. Separate the outcome and its source from suggested solutions and assumptions. Identify whose work changes, in what context, and which system obligations apply.
2. Work through the [requirements reasoning checks](references/requirements-reasoning.md) at the depth the change needs. Try a plausible conflicting interpretation of each consequential rule. Work a normal case and a material boundary or exception against it. When independence, architecture or acceptance depends on test placement, agree the public seam and who verifies combined behaviour using the [test seam guidance](references/requirements-reasoning.md#choose-a-test-seam). Resolve consequential ambiguity from sources or with the decision owner. Record remaining decisions, including unsettled seams, with their owner, affected scope and what must wait. Use the `design-domains` skill in Engineering Design (`engineering-design`) for unsettled boundaries or contracts. Give it the baseline revision, the affected requirements and scenarios, and the open boundary or contract decision. If that skill is unavailable, return the handoff for a separate session. Use [security guidance](references/SECURITY.md) for changes to a trust boundary, permission decision, sensitive-data flow or security control. Use [operational guidance](references/OPERATIONS.md) for material deployment, failure-handling, recovery or service-level effects.
3. Use the repository’s domain discovery and proposal location. Persist the [proposed specification](assets/proposed-specification.md) using the [proposal guidance](references/proposal-records.md). Account for changed and preserved behaviour, scope, constraints and acceptance evidence. Return its location and the next activity a fresh session can start.
