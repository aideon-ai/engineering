---
name: plan-features
description: Plan cohesive capability increments and their delivery dependencies across current or proposed domains.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Plan features

1. Trace representative user or operator scenarios from the intended outcome to the domains and interface contracts they use. For each contract, identify its owner, consumers, behaviour, verification point and compatibility constraints. Group behaviour by capability and a common acceptance point. If ownership or a contract is unsettled, hand the question to the `design-domains` skill in Engineering Design (`engineering-design`) with the scenarios, affected domains and the unsettled ownership or contract, and resume when the owner records the boundary. A Feature that depends on any other open decision is blocked by that decision's record, and its Tasks wait for it. If that skill is unavailable, return the handoff for a separate session. If compatibility determines the delivery increments, plan [staged changes](references/staged-changes.md).
2. For substantial work, compare grouping by capability or scenario with another viable split. Check which split keeps related rules together, permits useful independent acceptance and creates fewer cross-Feature dependencies. Split a candidate whose parts have distinct outcomes and can be accepted independently. Use a Feature for a cohesive capability increment that works across its affected domains, even when Features share a domain or a Feature spans domains. Skip the Feature level when it does not add a useful decision or boundary. A parent can hold direct Stories or Tasks.
3. Use the configured work tracker when publishing. Record each useful [Feature](assets/work-item.md#feature) or return a draft with supported behaviour, scope, cross-domain agreements, prerequisites and the inspection or test that proves the capability at its integration point. Record the exact **Branch** and **Receiving branch** of each item as the [work item](assets/work-item.md) sets out. A child's **Receiving branch** is its parent's **Branch**.
