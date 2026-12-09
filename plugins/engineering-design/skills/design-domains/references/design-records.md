# Design records

## Domain documentation

Make purpose, boundaries, terminology, interfaces, requirements, dependencies, architectural decisions and verification discoverable starting near the relevant code. Document only the information that needs a durable record. Use the [domain definition and interface contract structures](../assets/domain-and-interface.md) when recording boundaries or public behaviour for other sessions.

### Discover domain documentation

Start with the issue's links and the repository's guidance or documentation map. Find the glossary, requirements, public contracts and ADRs applicable to the affected domain at the relevant revision. Check domain-local records and follow links to shared or neighbouring records where the work crosses a boundary. Where a record is missing, inspect the code and tests for observed behaviour and flag any uncertainty about the intended behaviour.

## Proposal and current state

Keep the proposed design with the durable proposal until it is accepted. Move accepted content to its canonical current-state home through the applicable change request. It becomes authoritative on the receiving branch when merged.

Follow useful repository conventions. Put domain-specific knowledge with the software it describes where practical. Use a root map for discovery and shared concepts. Link to the canonical contract, requirement, glossary entry or ADR where needed. Avoid parallel trees that mirror code without helping navigation.

Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement and leave it unavailable for reuse. Use the repository's identity scheme, or agree stable identifiers for new tracked requirements. An issue records the change, so current docs can describe the resulting requirement without a change narrative. Keep glossary entries for terms with defined local meanings, including familiar words used in a precise way.

### Engineering obligations

| Obligation | Authoritative home | Typical evidence |
| --- | --- | --- |
| Functional requirement | Behaviour or product requirements | A behavioural check demonstrates access revocation. |
| Quality requirement | Quality requirements or service objectives | Measurement shows when revocation takes effect under stated conditions. |
| Architectural constraint | Domain or system design, contract or ADR | A dependency check establishes that access decisions remain in the domain responsible for them. |
| Implementation standard | Scoped coding standards or repository guidance | Lint or review checks the use of documented public error types. |
| Operational requirement | Operational requirements or the service contract | An operational check observes an alert that an operator can act on after a failed revocation. |

Link the governing record from delivery work. Use the existing location when it already holds the obligation.

## Architectural decisions

Before recording a decision, ask these questions. Will it be hard to reverse? Would future readers find its rationale surprising without a record? Did realistic alternatives have material trade-offs? Record the decision when the answers show that future work needs the rationale. Routine changes can link the governing records from the work item.

Record an agreed decision that needs its rationale in a concise [ADR](../assets/glossary-and-adr.md#adr) with context, decision, rationale, important consequences and links. Leave proposals and the detailed deliberation with their source work items or change requests. Keep the ADR where its scope makes it discoverable. Keep superseded ADRs while their rationale still helps explain the current architecture. Before removing one, point the superseding decision or its merge record to an immutable revision and former path. Never reuse ADR identifiers.

### Retrieve a retired record

Choose the last revision containing the file that is reachable from retained history. Retrieve it with `git show <revision>:<path>` or a permanent commit-and-path link on the configured host. If a squash or rebase would leave the old revision outside retained history, preserve the exact revision in an agreed durable ref before removing the temporary branch. Verify reachability and file retrieval from a fresh fetch after integration and cleanup.
