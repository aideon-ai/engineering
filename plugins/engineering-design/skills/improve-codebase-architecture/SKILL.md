---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, rank them using concrete evidence, then grill through whichever one you pick.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

Use the [boundary decisions](references/domain-boundaries.md#boundary-decisions) and the [deepening techniques](references/DEEPENING.md).

## Process

### 1. Explore

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so put extra weight on the parts of the codebase that have recently changed. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

[Find the applicable domain glossary and ADRs](references/domain-boundaries.md#domain-documentation). Use established domain terms in examples.

Trace a few ordinary changes and failures through the codebase. A fresh reviewer can explore a bounded area if delegation is authorised. Record where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the [deletion test](references/DEEPENING.md#deletion-test) to suspected shallow modules. Identify specific callers that would absorb the implementation knowledge.

### 2. Rank candidates

For each candidate, show the paths and change history that support the finding, where callers or tests currently absorb complexity, and what could move behind a deeper interface. Compare the proposed improvement with keeping the current design. Describe the effect on change isolation, testability and an implementer's cognitive load. For the chosen improvement, consider whether existing tools can enforce an intended invariant. Apply [architectural quality checks](references/QUALITY-CHECKS.md) where a scenario or invariant affects the recommendation. Use a before-and-after diagram where relationships are hard to see. Mark candidates as strong, worth exploring or speculative. Recommend the first candidate and give the reason.

Flag a conflict with a current ADR when the observed friction warrants revisiting it. Link the ADR and describe what has changed.

For an optional visual handoff, use [HTML-REPORT.md](references/HTML-REPORT.md) and put the report outside the product checkout. Choose a candidate before designing its interfaces.

### 3. Explore the chosen design

Use the `grill-with-docs` skill in Engineering Discovery (`engineering-discovery`) to work through constraints, dependencies, knowledge to hide and tests to preserve. Give it the chosen candidate, its supporting paths and change history, the applicable glossary and ADRs, and the improvement you recommend. If that skill is unavailable, return the handoff for a separate session. Use the `design-domains` skill in Engineering Design (`engineering-design`) to compare viable seams and define a selected contract. Give it the chosen candidate, its supporting paths and the agreed constraints and dependencies. If that skill is unavailable, return the handoff for a separate session.

Capture a [proposal](assets/proposed-specification.md) with scope, evidence and linked decisions. Suggest an ADR for a significant durable decision that would help future design work. Track implementation separately as delivery work items in the configured tracker, linked to the proposal.
