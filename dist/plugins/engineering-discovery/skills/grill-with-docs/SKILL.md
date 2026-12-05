---
name: grill-with-docs
description: Challenge a proposal through a repository-grounded interview and persist agreed decisions and open questions.
disable-model-invocation: true
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Grill with docs

1. Follow the repository’s domain guidance. Locate the applicable glossary, requirements, public contracts and ADRs. Check claims about existing behaviour against callers, implementation and tests. Describe contradictions and ask which behaviour is intended. Use [domain language guidance](../../support/design-domains/DOMAIN-LANGUAGE.md) when a term or relationship is contested.
2. Use [grilling](../grilling/SKILL.md) for the interview. Resolve facts from the sources where possible. Work through concrete examples and failure cases. Ask the user to decide consequential ambiguities with evidence and a recommended answer.
3. Record confirmed decisions, assumptions still to validate, proposed terminology or ADR changes, and the baseline and evidence that support them. Use the existing [decision record](../wayfinder/DECISION-RECORDS.md#tickets) or [proposal](../../templates/requirements/proposed-specification.md), or prepare a `/engineering-improvement:handoff` for the agreed destination. Apply proposed current-state changes through the [documentation model](../../references/documentation-model.md).
4. Hand the record to `/engineering-design:specify` or `/engineering-design:design-domains`. If consequential decisions span sessions and block one another, use [wayfinder](../wayfinder/SKILL.md).
