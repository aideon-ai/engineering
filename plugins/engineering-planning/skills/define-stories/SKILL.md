---
name: define-stories
description: Define a coherent addition, amendment, or retirement of functional, technical, or quality requirements.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Define stories

1. Use repository domain guidance to find current requirements. Read the parent outcome, proposed change and current requirements. Find affected requirement identities and their owners. List the open decisions on the parent records and the proposal. Identify the actor or system obligation, underlying need and context. Use user-story form where the actor and benefit explain the behaviour.
2. Apply the [requirements reasoning checks](references/requirements-reasoning.md) to derive expected behaviour and criteria. Group requirements that can be evaluated together. Link related rules, dependencies and constraints. Work a normal example and a material boundary or exception for each consequential rule. Try a plausible conflicting interpretation. Resolve it from the sources or record the decision owner and affected work. Where a requirement depends on an open decision, link the decision record and do not copy its proposed value until the owner records the decision.
3. Record the change in a [Story](assets/work-item.md#story) or draft. Record the exact **Branch** and **Receiving branch** of each item as the [work item](assets/work-item.md) sets out. A child's **Receiving branch** is its parent's **Branch**. A Story is complete when the affected requirements hold. Use the [requirements structures](assets/current-requirements.md) for proposed functional or quality requirements. Use the configured tracker when publishing. Link the sources, state additions, amendments and retirements using the [identity rules](references/requirements-reasoning.md#requirement-identity), and show how another session can demonstrate the changed requirements. Before publishing, check what the Story says about the code. Every path, symbol, identifier and field it names exists at the baseline or is marked as new, and each state rule agrees with the parent's rules. Record the command that found each one.
