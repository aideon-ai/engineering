---
name: intake
description: Classify and route an engineering request, defect, conversation, specification, or issue that needs refinement.
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Intake

1. Identify the outcome, affected domains and likely level using the [work model](../../references/work-model.md). For tracked work, use the repository’s work tracker guidance. Search the tracker by outcome, symptoms and domain terms. Compare plausible matches by expected behaviour, scope and recent decisions. Link equivalent work for reuse and surface overlapping work or conflicting intent with the relevant issue links.
2. Resolve the first uncertainty that blocks progress. Use `/engineering-discovery:grill-with-docs` for conflicting intent, `/engineering-discovery:diagnosing-bugs` for unknown causes, `/engineering-discovery:research` or a `/engineering-discovery:prototype` for feasibility, `/engineering-design:specify` for unclear intended behaviour and `/engineering-design:design-domains` for unsettled boundaries or contracts.
3. Return the classification, relevant existing work and one next activity with its inputs. An actionable small change can go directly to `/engineering-delivery:implement` or `/engineering-assurance:verify`. Use the [proportionality principles](../../references/principles.md#match-the-process-to-the-change) when several routes fit and [triage](../triage/SKILL.md) when readiness or disposition needs evaluation.
