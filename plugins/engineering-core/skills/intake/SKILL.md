---
name: intake
description: Classify and route an engineering request, defect, conversation, specification, or issue that needs refinement.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Intake

1. Identify the outcome, affected domains and likely level using the [delivery levels](references/delivery-levels.md). For tracked work, use the repository’s work tracker guidance. Search the tracker by outcome, symptoms and domain terms. Compare plausible matches by expected behaviour, scope and recent decisions. Link equivalent work for reuse and surface overlapping work or conflicting intent with the relevant issue links.
2. Resolve the first uncertainty that blocks progress. Route conflicting intent to clarification with the `grill-with-docs` skill. Route unknown causes to `diagnosing-bugs` and feasibility to `research` or a `prototype`. These skills are in Engineering Discovery (`engineering-discovery`). Route unclear intended behaviour to `specify` and unsettled boundaries or contracts to `design-domains`, in Engineering Design (`engineering-design`).
3. Return the classification, relevant existing work and one next activity with its inputs: the outcome, the work item or request, linked records, recorded dependencies and the unresolved questions or uncertainty to resolve. Record the [issue handoff](references/delivery-levels.md#issue-handoff) in proportion to the work. A small change that is ready for work can go directly to the `implement` skill in Engineering Delivery (`engineering-delivery`) or the `verify` skill in Engineering Assurance (`engineering-assurance`). When several routes fit, choose the smallest set of activities that makes the work understandable, executable and verifiable. Use `triage` when readiness or disposition needs evaluation. If the next skill is unavailable, return the handoff for a separate session.
