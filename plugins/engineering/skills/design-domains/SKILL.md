---
name: design-domains
description: Design or reshape persistent domains, deep modules, and public interfaces for new capabilities or architectural improvement.
---

# Design domains

1. Use the repository’s domain guidance to locate the applicable architecture and conventions. Trace a representative operation, failure and ordinary change through callers, contracts, tests and dependencies. Identify which responsibilities and knowledge belong together and where changes or verification currently spread.
2. Apply the [boundary tests](../../references/domain-model.md#boundary-decisions) to those traces. For a substantial change, compare the current boundary with viable alternatives such as splitting, combining or deepening it. Select a boundary using concrete trade-offs and identify what callers and implementers still need to know. Consider which architectural invariants can be checked economically. Use [architectural quality checks](QUALITY-CHECKS.md) when a quality scenario drives the choice or an invariant merits a deterministic check.
3. Draft the [interface contract](../../templates/architecture/domain-and-interface.md#interface-contract) using the [contract guidance](../../references/domain-model.md#interface-contracts). Walk a consumer through the operation and failure using the contract alone. Sketch one independently runnable check per affected domain and a check for the combined behaviour. When consequences or shared contracts make the seam unclear, apply [test design](../tdd/TEST-DESIGN.md#choose-a-seam). Record dependencies and decisions that must settle before parallel implementation. Use [security guidance](SECURITY.md) for changes to a trust boundary, permission decision, sensitive-data flow or security control. Use [operational guidance](OPERATIONS.md) for material deployment, failure-handling, recovery or service-level effects.
4. Record the proposed [domain definition](../../templates/architecture/domain-and-interface.md#domain-definition) and link it to the proposal with the material trade-offs, unresolved decisions and canonical documents to update. Use the [documentation model](../../references/documentation-model.md) for agreed [ADRs](../../templates/architecture/glossary-and-adr.md#adr) and current-state changes.

## Domain language

Read the nearest domain glossary and any map to adjacent contexts. Challenge disagreements between the glossary, user and code as they arise. Use concrete scenarios, including exceptions, to test whether two words are synonyms or denote distinct concepts. Choose a precise term within each context and make translations explicit at the boundary. Record agreed terms and unresolved meanings in the proposal as they arise. Use the [glossary entry structure](../../templates/architecture/glossary-and-adr.md#glossary-entry) for agreed terms. Keep glossary definitions short, tied to related terms, and free of implementation detail.

Use [deepening](DEEPENING.md) to evaluate seams and [design it twice](DESIGN-IT-TWICE.md) when substantial interface alternatives need comparison.
