# Interfaces and contracts

## Seam vocabulary

A **module** has an implementation and an **interface**. The interface includes everything a caller needs to use it correctly. **Depth** is how much behaviour a caller can reach through a small interface.

A **seam** is a place where behaviour can vary without editing at that point. An **adapter** satisfies the interface at a seam. Keep seams used only by the implementation internal. Use the same public interface for a caller and for a test of public behaviour. Prefer a small interface, injected dependencies where behaviour needs to vary, and observable results where the caller needs them.

## Interface contracts

A contract states the owner, consumers, supported operations, semantics, guarantees, errors, relevant data or timing constraints and verification examples. It defines compatibility and migration behaviour where consumers use different revisions. Prefer tests at the public seam.

Agree the contract with affected owners before concurrent implementation depends on it. Where implementation reveals a design issue, return it to the contract owner to revise the contract explicitly. Revisit affected work once the revision is recorded.
