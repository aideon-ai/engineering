# How requirements and architecture fit together

A proposed specification records the intended change against a known revision. The repository at that revision describes the current software. A delivery item links both so an implementer can see what to change and which behaviour to preserve. Link each applicable obligation to its [authoritative record](../references/documentation-model.md#engineering-obligations).

A domain owns a coherent responsibility behind a public contract. A Feature describes a delivery outcome and may span several domains. A bounded context describes where the model and its language have consistent meanings. Several packages can speak the same language. Translate terms and preserve ownership at a boundary where those meanings differ.

For a consequential rule, work a normal example and a boundary or failure case, then try a conflicting interpretation. If two plausible rules give different results, settle who can decide before asking someone to implement. Prefer observable results that leave room for implementation decisions.

To evaluate a boundary, follow a caller through an operation and a failure. Compare alternatives by what callers must know, how far ordinary changes spread and how each option affects a measurable quality scenario. Put inexpensive checks behind important architectural constraints, such as rules on package imports. Record significant agreed decisions in concise ADRs and retain a Git revision for historical decisions still referenced. See the [worked domain, public contract and ADR](../templates/examples/domain-contract-adr.md).
