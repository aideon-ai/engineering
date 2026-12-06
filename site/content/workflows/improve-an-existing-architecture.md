# Improve an existing architecture

## When to use it

Use this route when routine changes require edits across module boundaries, consumers depend on internals or the current boundary makes behaviour hard to test.

## What you need

Bring one recent change that illustrates the friction, the current domain and interface documentation, and the rules a replacement must preserve.

## Workflow

1. Trace callers, data and tests. Identify which responsibilities change together and where consumers rely on hidden details.
2. Compare plausible boundaries against coupling, cognitive load, compatibility and independent verification.
3. Record the chosen boundary and trade-offs. Use an existing deterministic check for a rule the design must preserve when practical.
4. Turn the smallest useful change into bounded work. If callers must move separately, use the [migration workflow](/workflows/migrate-a-system/).

## Session boundaries

Keep investigation and alternatives together while findings change the design. Hand the agreed interface and check to the session making the change. Ask an independent reviewer to trace the affected callers.

## Information produced

Keep the changed domain definition and contract, an architectural decision record when warranted, and checks that protect the agreed boundary.

## Completion

The evidence shows that the examined change preserves the required behaviour and enforces or demonstrates the intended boundary.

## Worked example

In the [domain and interface examples](/templates/examples/domain-contract-adr/), a written contract shows what consumers need from the domain.

## Related skills

[Improve codebase architecture](/skills/improve-codebase-architecture/) · [Design domains](/skills/design-domains/) · [Plan tasks](/skills/plan-tasks/) · [Code review](/skills/code-review/)
