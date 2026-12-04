---
name: design-domains
description: Design or reshape persistent domains, deep modules, and public interfaces for new capabilities or architectural improvement.
---

# Design domains

1. Read the intended change and trace current responsibilities through code, tests, callers and documentation. Identify where ownership, dependency direction or cognitive load justifies a change using the [domain model](../../references/domain-model.md).
2. Propose the boundary and contracts. Name each responsibility and its owner, the public semantics and errors, the affected consumers, dependency direction, and compatibility and verification expectations. Check the design against representative operations and failure cases. Identify contracts that must be settled before dependent implementation.
3. Record the proposed design in the work record and identify the canonical documents that would change. Use the [documentation model](../../references/documentation-model.md) when updating glossary terms, recording an agreed ADR or proposing a current-state change. Finish when planning sessions can locate the contract and distinguish agreed decisions from open questions.
