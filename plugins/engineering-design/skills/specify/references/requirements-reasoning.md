# Requirements reasoning

1. Start with the role or system obligation, operating context and underlying need. Trace related requirements, existing behaviour and constraints. Distinguish source-backed rules from assumptions and identify a decision owner for consequential gaps.
2. Give each consequential requirement one identifiable obligation. Check that it is necessary, traceable to a source, consistent with related rules and verifiable. Use Example Mapping if the intended result is unclear. Group concrete examples under the rule they illustrate. Work a typical case and a boundary, exception or counterexample with an observable result. Use a plausible conflicting interpretation to uncover questions. Preserve applicable rules on permissions, retries, duplicate effects and recovery.
3. Tie criteria to observable evidence. For quality requirements, name the measure, threshold, operating conditions and check. Leave thresholds open with a decision owner if they lack a source. Compare coverage against the parent outcome and identify decisions that prevent implementation or acceptance. Preserve design freedom unless a constraint is part of the requirement.

## Choose a test seam

Use this when independence, architecture or acceptance depends on test placement.

1. Name the criterion and the failure that matters. Pick the smallest existing public seam that can expose the failure with a practical setup. Use a wider seam if substitutes would hide it.
2. State the independent source of the expected result and give the representative input, preconditions and expected output or error. Name any fixture or real dependency the scenario needs.
3. For a shared contract, work one actual consumer interaction. Identify who checks the provider against it and where the combined behaviour is verified. Record the agreement in the proposal, contract or work item when another session depends on it.
