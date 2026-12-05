# Domains and interfaces

## Domain definition

```markdown
# <Domain>
**Purpose** <cohesive responsibility>
**Boundary** <rules and responsibilities owned here, and adjacent ownership>
**Public interfaces** <contract links, or state that the domain has no public interface>

## Discovery
<Relevant requirements, terminology, dependencies, ADRs and local checks. Link important architectural invariants to their check and owner where applicable.>
```

Purpose, boundary and public interfaces are essential. Link other material when it applies. Add a representative operation where the boundary needs explanation.

## Interface contract

```markdown
# <Interface contract>
**Owner** <providing domain>
**Consumers** <known consumers or supported audience>

## Behaviour
<Operations, inputs, observable results, guarantees and error conditions>

## Verification
<Representative public-seam example or contract check. Include the contract revision, precondition, action, expected result or error, and provider and combined checks when applicable.>

## Compatibility
<Constraints, versioning and supported overlap. If versions coexist, identify the migration owner, transition and recovery conditions, and evidence required before retirement.>
```

Ownership, consumers, semantics and a verification point are essential. Include applicable failures, timing or data constraints and compatibility requirements. Add examples where they clarify observable semantics.
