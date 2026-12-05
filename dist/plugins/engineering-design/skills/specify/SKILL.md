---
name: specify
description: Write a persistent proposed specification for an intended product, technical, or architectural change.
---

# Specify

1. Read the request, relevant issues, current requirements and code. Pin the baseline revision. Separate the outcome and its source from suggested solutions and assumptions. Identify whose work changes, in what context, and which system obligations apply.
2. Work through the [requirements reasoning checks](../../references/work-model.md#requirements-reasoning) at the depth the change needs. Try a plausible conflicting interpretation of each consequential rule. Work a normal case and a material boundary or exception against it. When independence, architecture or acceptance depends on test placement, agree the public seam and who verifies combined behaviour using [test design](../../support/tdd/TEST-DESIGN.md#choose-a-seam). Resolve consequential ambiguity from sources or with the decision owner. Record remaining decisions, including unsettled seams, with their owner, affected scope and what must wait. Use [design-domains](../design-domains/SKILL.md) for unsettled boundaries or contracts. Use [security guidance](../design-domains/SECURITY.md) for changes to a trust boundary, permission decision, sensitive-data flow or security control. Use [operational guidance](../design-domains/OPERATIONS.md) for material deployment, failure-handling, recovery or service-level effects.
3. Use the repository’s domain discovery and proposal location. Persist the [proposed specification](../../templates/requirements/proposed-specification.md) using the [documentation model](../../references/documentation-model.md#proposed-specification). Account for changed and preserved behaviour, scope, constraints and acceptance evidence. Return its location and the next activity a fresh session can start.
