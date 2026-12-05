# Fix a defect

Start with a concrete example of the wrong behaviour. Record the expected result and the smallest reliable reproduction.

1. Use [Diagnosing bugs](/skills/diagnosing-bugs/) when the cause is unclear. Record which observation rules out the leading alternatives.
2. Use [Implement](/skills/implement/) to add a focused regression test. Confirm that it fails for the expected reason before changing the implementation.
3. Submit the change with the defect record and test result. Use [Code review](/skills/code-review/) and [Verify](/skills/verify/) to assess the candidate.

Skip extended diagnosis when the cause is already established. The receiving owner can accept the change when the regression test detects the original defect and the relevant checks pass.
