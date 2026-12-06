# Domain design

A domain is a persistent unit of software with a coherent purpose, bounded responsibilities and public contracts. A module, package, library, subsystem or technical capability can be a domain. Domains may be vertical or horizontal and may contain smaller domains. Prefer deep modules that hide substantial complexity behind a small interface. A session should be able to understand and verify a domain without loading most of the application.

## Module design vocabulary

A **module** has an implementation and an **interface**. The interface includes everything a caller needs to use it correctly. **Depth** is how much behaviour a caller can reach through a small interface. Depth gives callers **leverage** and gives maintainers **locality**, with knowledge and ordinary changes concentrated in one place.

A **seam** is a place where behaviour can vary without editing at that point. An **adapter** satisfies the interface at a seam. Keep seams used only by the implementation internal. Use the same public interface for a caller and for a test of public behaviour. Prefer a small interface, injected dependencies where behaviour needs to vary, and observable results where the caller needs them.

A **bounded context** is the scope in which a model and its terms have consistent meanings. Several domains or packages can share one context. When meanings diverge, link the applicable glossaries and state the translation at the interface.

## Boundary decisions

Inspect existing code, tests, callers and terminology. Identify responsibility ownership, what is excluded, dependencies and where changes currently spread. Choose boundaries that localise change and expose as few coordination points as practical. Keep an application-sized outcome decomposable into smaller domains.

Assess cognitive load from the number and diversity of user stories, breadth of responsibility, interface complexity, dependency fan-out, and the amount of code and tests needed for ordinary work. Use project-configured thresholds as prompts for assessment. Establish the reason for retaining, splitting or deepening a domain using these signals.

Apply these tests to the current boundary and viable alternatives using the same representative operation, failure and likely change.

| Test | What to examine |
| --- | --- |
| Responsibility | State the purpose in one sentence. Trace who owns each rule and decision. Unrelated reasons to change suggest a split. |
| Information hiding and depth | Walk through what callers must know, set up and coordinate. Identify decisions the interface can own and how much behaviour each exposed operation provides. |
| Coupling and change isolation | Trace the likely change through interfaces, data and tests. Name the callers, packages and contracts that would need edits. |
| Cognitive load | List the code, concepts and rules needed for an ordinary change. Check which knowledge stays inside the boundary. |
| Verification and concurrency | Sketch a contract test with controlled dependencies and a parallel change in a neighbouring domain. Identify contracts, data, tools and files that require coordination. |

Compare splitting responsibilities, combining coupled responsibilities or deepening an existing interface. Include migration and compatibility costs when they could change the choice. Record decisive examples and trade-offs. Prefer economical, deterministic checks for important architectural invariants. Use judgement for properties the checks cannot establish.

## Interface contracts

Document the owner, consumers, supported operations, semantics, guarantees, errors, relevant data or timing constraints and verification examples. Define compatibility and migration behaviour where consumers use different revisions. Prefer tests at the public seam. Agree the contract with affected owners before concurrent implementation depends on it.

Where implementation reveals a design issue, revise the contract explicitly. Record the contract change and its compatibility or migration plan, and notify affected work through the tracker. Affected owners then resolve blockers, update their branches and rerun contract and integration checks.

## Choose a test seam

Use this when consequences or shared contracts make the seam unclear.

1. Name the criterion and the failure that matters. Pick the smallest existing public seam that can expose the failure with a practical setup. Use a wider seam if substitutes would hide it.
2. State the independent source of the expected result and give the representative input, preconditions and expected output or error. Name any fixture or real dependency the scenario needs.
3. For a shared contract, work one actual consumer interaction. Identify who checks the provider against it and where the combined behaviour is verified. Record the agreement in the proposal, contract or work item when another session depends on it.
