# Test design

## Choose a seam

1. Name the criterion and the failure that matters. Pick the smallest existing public seam that can expose the failure with a practical setup. Use a wider seam if substitutes would hide it.
2. State the independent source of the expected result and give the representative input, preconditions and expected output or error. Name any fixture or real dependency the scenario needs.
3. For a shared contract, work one actual consumer interaction. Identify who checks the provider against it and where the combined behaviour is verified. Record the agreement in the proposal, contract or work item when another session depends on it.

## Assess a test

- Derive expected values from an agreed rule, worked example or known regression. Check for expectations calculated by repeating the production algorithm.
- Check that the assertion observes the promised result or side effect at the relevant interface. A test can exercise the code while asserting something unrelated.
- Check that substitutes preserve the dependency behaviour the scenario relies on, including errors or timing where material. Exercise the real interaction at a broader seam if the substitute cannot establish it.
- Check meaningful boundaries and failure cases. Account for regression coverage weakened or removed by the change.
- For a consequential claim with uncertain sensitivity, use a targeted negative control in a disposable copy if practical. For example, reverse one boundary comparison and confirm the specific test fails for the expected reason. Preserve the candidate and distinguish a useful failure from a broken fixture. Existing tools suffice.
