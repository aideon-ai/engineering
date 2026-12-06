# Recording agreed decisions

## Decision record

A decision record is a tracked question with a stable tracker or document identifier. When it belongs to a decision map, it is a child of that map. The focused question is essential. Record prerequisite outcomes and ownership when applicable. A resolved decision needs an answer, its source or evidence, and its disposition. Link assets created while resolving it rather than pasting them in.

## Proposed specification

Keep the proposed specification in the configured tracker or a durable development artefact discoverable by later sessions. Give subsequent sessions access to the baseline repository and revision, source material or decision records, intended requirements and design changes, constraints, scope, acceptance criteria and open decisions. Include only the depth needed to plan from it. Update the durable proposal when decisions change. Once its content is accepted into the current-state documentation, remove obsolete development artefacts. Use the [proposed specification structure](../assets/proposed-specification.md).

## Proposed current-state changes

Accepted content moves to its canonical current-state home through the applicable change request. It becomes authoritative on the receiving branch when merged. The issue records the change, so current-state documentation describes the resulting requirement without a change narrative.

- Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement and leave it unavailable for reuse. Use the repository's identity scheme, or agree stable identifiers for new tracked requirements.
- Keep glossary entries for terms with defined local meanings, including familiar words used in a precise way. Use the [glossary entry structure](domain-language.md#glossary-entry).
- Before proposing an ADR, ask whether the decision will be hard to reverse, whether future readers would otherwise find its rationale surprising, and whether realistic alternatives had material trade-offs. Propose it when the answers show that future work needs the rationale. An ADR records context, decision, rationale, important consequences and links. Leave the detailed deliberation with its source work item or change request. Keep a superseded ADR while its rationale still helps explain the current architecture; before removing one, point the superseding decision or its merge record to an immutable revision and former path. Never reuse ADR identifiers.

## Handoff

When no existing record fits, prepare a handoff for the agreed destination. Use the relevant issue, decision or proposal as the durable source of progress. Give the next session its goal, next action and the skill relevant to it, the current or next owner, relevant repository and revisions, the agreed decisions and the unresolved questions or blockers. Reference existing artefacts by path or URL rather than duplicating them. Redact sensitive information. The `handoff` skill in Engineering Improvement (`engineering-improvement`) can write it.
