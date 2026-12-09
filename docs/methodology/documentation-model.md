# Documentation model

## Authoritative records

| Record | Holds |
| --- | --- |
| Repository at a named revision | Current requirements, architecture, contracts, code and tests for that revision. Accepted changes become authoritative on the receiving branch when merged. |
| Proposed specification | A structured description of an intended change against a named baseline. |
| Decision issue | A question, the evidence used to answer it and its resolution. A [decision map](../../plugins/engineering-discovery/skills/wayfinder/references/DECISION-RECORDS.md#the-map) indexes related questions and decisions. |
| Delivery issue | The work, dependencies and conditions for accepting the change. |
| Change request | A reviewable proposed Git change, with findings, evidence and merge trace in the configured review record. |
| Git history | Earlier repository states and the path to historical documents. |

## Proposed specification

Keep the proposed specification in the configured tracker or a durable development artefact discoverable by later sessions. Give subsequent sessions access to the baseline repository and revision, source material or decision records, intended requirements and design changes, constraints, scope, acceptance criteria and open decisions. Include only the depth needed to plan from it. Update the durable proposal when decisions change. Move accepted content to its canonical current-state home through the applicable change request and remove obsolete development artefacts.

## Current-state documentation

Follow useful repository conventions. Put domain-specific knowledge with the software it describes where practical. Use a root map for discovery and shared concepts. Link to the canonical contract, requirement, glossary entry or ADR where needed. Avoid parallel trees that mirror code without helping navigation.

Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement and leave it unavailable for reuse. Use the repository's identity scheme, or agree stable identifiers for new tracked requirements. An issue records the change, so current docs can describe the resulting requirement without a change narrative. Keep glossary entries for terms with defined local meanings, including familiar words used in a precise way. Comments explain relevant constraints or intent in the current implementation.

### Engineering obligations

| Obligation | Authoritative home | Typical evidence |
| --- | --- | --- |
| Functional requirement | Behaviour or product requirements | A behavioural check demonstrates access revocation. |
| Quality requirement | Quality requirements or service objectives | Measurement shows when revocation takes effect under stated conditions. |
| Architectural constraint | Domain or system design, contract or ADR | A dependency check establishes that access decisions stay in the owning domain. |
| Implementation standard | Scoped coding standards or repository guidance | Lint or review checks the use of documented public error types. |
| Operational requirement | Operational requirements or the service contract | An operational check observes an alert that an operator can act on after a failed revocation. |

Link the governing record from delivery work. Use the existing location when it already holds the obligation.

### Discover domain documentation

Start with the issue's links and the repository's guidance or documentation map. Find the glossary, requirements, public contracts and ADRs applicable to the affected domain at the relevant revision. Check domain-local records and follow links to shared or neighbouring records where the work crosses a boundary. Where a record is missing, inspect the code and tests for observed behaviour and flag any uncertainty about the intended behaviour.

### Choose the document’s purpose

Identify what the reader needs next. Use a tutorial for a guided first experience, a how-to for a known task, reference for authoritative facts and explanation for reasoning or trade-offs. Split conflicting purposes where that helps discovery. Link existing canonical records when a guide or example needs their facts.

## Architectural decisions and history

Assess [ADR significance](#when-an-adr-helps) before recording a decision.

Record an agreed decision that passes this assessment in a concise ADR with context, decision, rationale, important consequences and links. Leave proposals and the detailed deliberation with their source work items or change requests. Keep the ADR where its scope makes it discoverable. Keep superseded ADRs while their rationale still helps explain the current architecture. Before removing one, point the superseding decision or its merge record to an immutable revision and former path. Never reuse ADR identifiers.

### Retrieve a retired record

Choose the last revision containing the file that is reachable from retained history. Retrieve it with `git show <revision>:<path>` or a permanent commit-and-path link on the configured host. If a squash or rebase would leave the old revision outside retained history, preserve the exact revision in an agreed durable ref before removing the temporary branch. Verify reachability and file retrieval from a fresh fetch after integration and cleanup.

### When an ADR helps

Ask these questions about the decision:

- Will it be hard to reverse?
- Would future readers otherwise find its rationale surprising?
- Did realistic alternatives have material trade-offs?

Record the decision when the answers show that future work needs the rationale. Routine changes can link the governing records from the work item.
