---
name: design-domains
description: Design or reshape persistent domains, deep modules, and public interfaces for new capabilities or architectural improvement.
---

# Design domains

1. Trace a representative operation, failure and ordinary change through callers, contracts, tests and dependencies. Identify which responsibilities and knowledge belong together and where changes or verification currently spread.
2. Apply the [boundary tests](../../references/domain-model.md#boundary-decisions) to those traces. For a substantial change, compare the current boundary with viable alternatives such as splitting, combining or deepening it. Select a boundary using concrete trade-offs and identify what callers and implementers still need to know.
3. Define the [interface contracts](../../references/domain-model.md#interface-contracts). Walk a consumer through the operation and failure using the contract alone. Sketch one independently runnable check per affected domain and a check for the combined behaviour. Record dependencies and decisions that must settle before parallel implementation.
4. Record the proposal with the material trade-offs, unresolved decisions and canonical documents to update. Use the [documentation model](../../references/documentation-model.md) for agreed ADRs and current-state changes.
