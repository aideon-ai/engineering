---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, rank them using concrete evidence, then grill through whichever one you pick.
disable-model-invocation: true
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

Use the [domain model](../../references/domain-model.md#boundary-decisions) and the [deepening techniques](../design-domains/DEEPENING.md).

## Process

### 1. Explore

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so put extra weight on the parts of the codebase that have recently changed. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

[Find the applicable domain glossary and ADRs](../../references/documentation-model.md#discover-domain-documentation). Use established domain terms in examples.

Trace a few ordinary changes and failures through the codebase. A fresh reviewer can explore a bounded area if delegation is authorised. Record where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the [deletion test](../design-domains/DEEPENING.md#deletion-test) to suspected shallow modules. Identify specific callers that would absorb the implementation knowledge.

### 2. Rank candidates

For each candidate, show the paths and change history that support the finding, where callers or tests currently absorb complexity, and what could move behind a deeper interface. Compare the proposed improvement with keeping the current design. Describe the effect on change isolation, testability and an implementer's cognitive load. For the chosen improvement, consider whether existing tools can enforce an intended invariant. Apply [architectural quality checks](../design-domains/QUALITY-CHECKS.md) where a scenario or invariant affects the recommendation. Use a before-and-after diagram where relationships are hard to see. Mark candidates as strong, worth exploring or speculative. Recommend the first candidate and give the reason.

Flag a conflict with a current ADR when the observed friction warrants revisiting it. Link the ADR and describe what has changed.

For an optional visual handoff, use [HTML-REPORT.md](HTML-REPORT.md) and put the report outside the product checkout. Choose a candidate before designing its interfaces.

### 3. Explore the chosen design

Use `/engineering-discovery:grill-with-docs` to work through constraints, dependencies, knowledge to hide and tests to preserve. Use [design-domains](../design-domains/SKILL.md) to compare viable seams and define a selected contract.

Capture a [proposal](../../templates/requirements/proposed-specification.md) with scope, evidence and linked decisions. Suggest an ADR for a significant durable decision that would help future design work. Track implementation separately through the [work model](../../references/work-model.md).
