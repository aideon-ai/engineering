---
name: plan-features
description: Plan cohesive capability increments and their delivery dependencies across current or proposed domains.
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Plan features

1. Trace representative user or operator scenarios from the intended outcome to the domains and [contracts](../../templates/architecture/domain-and-interface.md#interface-contract) they use. Group behaviour by capability and a common acceptance point. Use `/engineering-design:design-domains` if ownership or a contract is unsettled. If compatibility determines the delivery increments, plan [staged changes](../../references/work-model.md#staged-changes).
2. For substantial work, compare grouping by capability or scenario with another viable split. Check which split keeps related rules together, permits useful independent acceptance and creates fewer cross-Feature dependencies. Split a candidate whose parts have distinct outcomes and can be accepted independently. Use the [work model](../../references/work-model.md) to assess whether direct Stories or Tasks suffice.
3. Use the configured work tracker when publishing. Record each useful [Feature](../../templates/work/work-item.md#feature) or return a draft with supported behaviour, scope, cross-domain agreements, prerequisites and the inspection or test that proves the capability at its integration point.
