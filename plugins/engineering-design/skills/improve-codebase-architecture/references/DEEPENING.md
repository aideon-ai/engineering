# Deepening

How to deepen a cluster of shallow modules safely, given its dependencies. Uses the [module design vocabulary](domain-boundaries.md#module-design-vocabulary).

## Deletion test

Trace where a module’s obligations would go if you removed it. If the complexity disappears and callers do not change, it was a pass-through. If the implementation knowledge spreads across callers, the module is useful.

## Dependency categories

When assessing a candidate for deepening, classify its dependencies. The category determines how the deepened module is tested across its seam.

### 1. In-process

Pure computation and in-memory state, without I/O. Always deepenable. Merge the modules and test through the new interface directly. You do not need an adapter.

### 2. Local-substitutable

Dependencies that have local test stand-ins (PGLite for Postgres, in-memory filesystem). Deepenable if the stand-in exists. The deepened module is tested with the stand-in running in the test suite. The seam is internal. Do not add a port at the module's external interface.

### 3. Remote but owned (Ports & Adapters)

Your own services across a network boundary (microservices, internal APIs). Define a **port** (interface) at the seam. The deep module contains the logic. The transport is injected as an **adapter**. Tests use an in-memory adapter. Production uses an HTTP/gRPC/queue adapter.

Recommendation shape: *"Define a port at the seam, implement an HTTP adapter for production and an in-memory adapter for testing. Then the logic is in one deep module even though it's deployed across a network."*

### 4. True external (Mock)

Third-party services (Stripe, Twilio, etc.) you don't control. The deepened module takes the external dependency as an injected port. Tests provide a mock adapter.

## Seam discipline

- **A seam with one adapter is hypothetical. A seam with two adapters is real.** Don't introduce a port unless at least two adapters are justified (typically production + test). A single-adapter seam is just indirection.
- **Internal seams vs external seams.** A deep module can have internal seams (private to its implementation, used by its own tests) as well as the external seam at its interface. Don't expose internal seams through the interface just because tests use them.

## Replace old tests instead of adding layers

- Replace old tests when the new interface checks cover the same behaviour. Preserve checks for unique regressions and composition until those behaviours are covered.
- Write new tests at the deepened module's interface. Tests call the module only through **the interface**.
- Tests assert on observable outcomes through the interface, not internal state.
- Tests describe behaviour, so internal refactors should not break them. If a test has to change when the implementation changes, it's testing past the interface.
