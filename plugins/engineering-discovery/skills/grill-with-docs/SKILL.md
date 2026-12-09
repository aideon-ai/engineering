---
name: grill-with-docs
description: Challenge a proposal through a repository-grounded interview and persist agreed decisions and open questions.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Grill with docs

1. Follow the repository’s domain guidance. Locate the applicable glossary, requirements, public contracts and ADRs. Check claims about existing behaviour against callers, implementation and tests. Describe contradictions and ask which behaviour is intended. Use the [domain language guidance](references/domain-language.md) when a term or relationship is contested.
2. Use the [grilling technique](references/grilling.md) for the interview. Resolve facts from the sources where possible. Work through concrete examples and failure cases. Ask the user to decide consequential ambiguities with evidence and a recommended answer.
3. Record confirmed decisions and who confirmed each one. Close or update each decision record the owner answered, and list the blocked work it releases. Record assumptions still to validate and proposed terminology or ADR changes. Record the baseline and evidence that support them. Use the existing [decision record](references/records.md#decision-record) or [proposal](references/records.md#proposed-specification), or prepare a [handoff](references/records.md#handoff) for the agreed destination. Apply the [rules for proposed current-state changes](references/records.md#proposed-current-state-changes).
4. Hand the record to the `specify` or `design-domains` skill in Engineering Design (`engineering-design`). Give it the record, the baseline revision, the agreed decisions and the open questions. If that skill is unavailable, return the handoff for a separate session. If consequential decisions span sessions and block one another, use the `wayfinder` skill.
