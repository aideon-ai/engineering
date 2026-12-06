# Fix a defect

## When to use it

Use this route when observed behaviour differs from the expected result.

## What you need

Record a concrete example, the expected result and the smallest reliable reproduction you have. If the expected result is disputed, resolve it with the requirement owner.

## Workflow

1. Reproduce the failure and investigate its cause. Skip extended diagnosis when the cause is established.
2. Add a focused regression test and record its failure before changing the code.
3. Make the scoped change, rerun the regression test and run the relevant repository checks.
4. Submit the change for independent review and verification. Give the receiving owner the findings and evidence for acceptance.

## Session boundaries

Diagnose and fix the defect in one session when the investigation is small. If they are separate, hand off the reproduction and the evidence that identified the cause. A separate session can review the change and verify the result.

## Information produced

Retain the defect record, the regression test, the initial failure and the results for the candidate revision.

## Completion

The test detects the original defect, the relevant checks pass on the examined change and the receiving owner records acceptance.

## Worked example

[Small defect](/workflows/examples/#small-defect) shows the change from reproduction to independent review.

## Related skills

[Diagnosing bugs](/skills/diagnosing-bugs/) · [Test-driven development](/skills/tdd/) · [Implement](/skills/implement/) · [Code review](/skills/code-review/) · [Verify](/skills/verify/) · [Integrate](/skills/integrate/)
