---
name: design-domains
description: Design or reshape persistent domains, deep modules, and public interfaces for new capabilities or architectural improvement.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Design domains

1. Use the repository’s domain guidance to locate the applicable architecture and conventions. Trace a representative operation, failure and ordinary change through callers, contracts, tests and dependencies. Identify which responsibilities and knowledge belong together and where changes or verification currently spread.
2. Apply the [boundary tests](references/domain-design.md#boundary-decisions) to those traces. For a substantial change, compare the current boundary with viable alternatives such as splitting, combining or deepening it. Recommend a boundary using concrete trade-offs and identify what callers and implementers still need to know. The design owner selects the boundary. Until the owner answers, record the choice as an open decision. Consider which architectural invariants can be checked economically. Use [architectural quality checks](references/QUALITY-CHECKS.md) when the choice depends on a quality scenario or an invariant merits a deterministic check.
3. Draft the [interface contract](assets/domain-and-interface.md#interface-contract) using the [contract guidance](references/domain-design.md#interface-contracts). Walk a consumer through the operation and failure using the contract alone. Sketch one independently runnable check per affected domain and a check for the combined behaviour. When consequences or shared contracts make the seam unclear, apply [test seam guidance](references/domain-design.md#choose-a-test-seam). Record dependencies and decisions that must settle before implementation, and the work that each one blocks. Use [security guidance](references/SECURITY.md) for changes to a trust boundary, permission decision, sensitive-data flow or security control. Use [operational guidance](references/OPERATIONS.md) for material deployment, failure-handling, recovery or service-level effects.
4. Record the proposed [domain definition](assets/domain-and-interface.md#domain-definition) and link it to the proposal with the material trade-offs, unresolved decisions and canonical documents to update. Use the [design records guidance](references/design-records.md) for agreed [ADRs](assets/glossary-and-adr.md#adr) and current-state changes. Record an ADR only after the owner agrees the decision. Hand open decisions to the `grill-with-docs` skill in Engineering Discovery (`engineering-discovery`) before planning or coding depends on them. If that skill is unavailable, return the handoff for a separate session.

Use the [guidance on domain language](references/DOMAIN-LANGUAGE.md) when terms or relationships need clarification.

Use [deepening](references/DEEPENING.md) to evaluate seams and [design it twice](references/DESIGN-IT-TWICE.md) when substantial interface alternatives need comparison.
