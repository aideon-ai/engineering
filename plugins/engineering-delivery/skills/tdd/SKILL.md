---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference for tests that stay useful after the loop. It covers good tests, where tests go, the anti-patterns and the rules of the loop. Every section applies on every cycle. Consult them before and during the loop, not after.

When exploring the codebase, find the applicable domain glossary and ADRs: start with the issue's links and the repository's guidance or documentation map, check domain-local records and follow links to neighbouring records where the work crosses a boundary. Where a record is missing, inspect the code and tests for observed behaviour and flag uncertainty about intended behaviour. Use that domain's language in test names and public interfaces.

## Good tests

Tests verify behaviour through public interfaces, not implementation details. The code can change completely without a change to the tests. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [tests.md](references/tests.md) for examples and [mocking.md](references/mocking.md) for mocking guidelines.

## Test seams

A **seam** is the public boundary you test at. At this interface you observe behaviour without reaching inside. Put tests at seams and not against internals.

**Choose the seam before writing the test.** Use the issue, contract and existing public checks to establish it. Resolve an interface decision with the responsible owner before changing the contract.

For each candidate seam, identify what it catches and what it misses. Pick the smallest existing public seam that observes the intended behaviour. Use [test design](references/TEST-DESIGN.md) when a shared contract needs coordinated checks or a consequential assertion needs a negative control.

When the design of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), use the [interface contract guidance](references/interface-contracts.md). Hand an unresolved interface decision to the `design-domains` skill in Engineering Design (`engineering-design`) with the issue, the candidate seams and what each catches and misses. If that skill is unavailable, return the handoff for a separate session.

## Anti-patterns

- **Implementation-coupled**: the test mocks internal collaborators or tests private methods. Or it verifies through a side channel, such as a database query in place of the interface. You can see it when the test breaks after a refactor that did not change behaviour.
- **Tautological**: the assertion recomputes the expected value the way the code does. Examples are `expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, or a constant asserted equal to itself. Such a test passes by construction and can never disagree with the code. Take expected values from an independent source of truth, such as a known-good literal, a worked example or the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behaviour. They test the _structure_ of things rather than user-facing behaviour, and they do not detect real changes. You also commit to a test structure before you understand the implementation. Work in behavioural increments within the issue scope. Run one test, make one implementation change, then use what the cycle taught you to choose the next behaviour.

## Rules of the loop

- **Red before green.** Run the targeted test on the unchanged implementation and observe it fail for the intended behaviour. Fix fixture or setup failures before trusting the baseline. Before changing production code, check whether the fix would choose an unstated observable rule, such as money rounding. If so, hand off the red test and ask for the rule. Leave production code unchanged for that slice until the rule is agreed. Otherwise make the smallest scoped change that passes and rerun the test.
- **One slice at a time.** Each cycle uses a seam, a test and a minimal implementation.
- **Refactor when green.** Keep refactoring scoped and rerun affected checks. Follow the [developer testing loop](references/developer-testing.md) for infeasible baselines and wider refactoring. For a tracked repository change, the `implement` skill owns delivery and handoff.
