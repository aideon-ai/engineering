# Design records

## Domain documentation

Make purpose, boundaries, terminology, interfaces, requirements, dependencies, significant decisions and verification discoverable starting near the relevant code. Document only the information that needs a durable record. Use the [domain definition and interface contract structures](../assets/domain-and-interface.md) when recording boundaries or public behaviour for other sessions.

## Proposal and current state

Keep the proposed design with the durable proposal until it is accepted. Move accepted content to its canonical current-state home through the applicable change request. It becomes authoritative on the receiving branch when merged.

Follow useful repository conventions. Put domain-specific knowledge with the software it describes where practical. Use a root map for discovery and shared concepts. Link to the canonical contract, requirement, glossary entry or ADR where needed. Avoid parallel trees that mirror code without helping navigation. Keep glossary entries for terms with defined local meanings, including familiar words used in a precise way.

## Architectural decisions

Before recording a decision, ask whether it will be hard to reverse, whether future readers would otherwise find its rationale surprising, and whether realistic alternatives had material trade-offs. Record the decision when the answers show that future work needs the rationale. Routine changes can link the governing records from the work item.

Record a significant agreed decision in a concise [ADR](../assets/glossary-and-adr.md#adr) with context, decision, rationale, important consequences and links. Leave proposals and the detailed deliberation with their source work items or change requests. Keep the ADR where its scope makes it discoverable. Keep superseded ADRs while their rationale still helps explain the current architecture. Before removing one, point the superseding decision or its merge record to an immutable revision and former path. Never reuse ADR identifiers.
