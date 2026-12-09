# Test quality

Apply these checks to material tests in the change.

- Derive expected values from an agreed rule, worked example or known regression. Check for expectations calculated by repeating the production algorithm.
- Check that the assertion observes the promised result or side effect at the relevant interface. A test can exercise the code while asserting something unrelated.
- Check that substitutes preserve the dependency behaviour the scenario relies on, including errors or timing where material. Exercise the real interaction at a broader seam if the substitute cannot establish it.
- Check the relevant boundaries and failure cases. Account for regression coverage weakened or removed by the change.
- For a consequential claim with uncertain sensitivity, use a targeted negative control in a disposable copy if practical. For example, reverse one boundary comparison and confirm the specific test fails for the expected reason. Preserve the candidate and distinguish a useful failure from a broken fixture. Existing tools suffice.
