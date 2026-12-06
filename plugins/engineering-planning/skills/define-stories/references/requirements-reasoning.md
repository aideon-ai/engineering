# Requirements reasoning

1. Start with the role or system obligation, operating context and underlying need. Trace related requirements, existing behaviour and constraints. Distinguish source-backed rules from assumptions and identify a decision owner for consequential gaps.
2. Give each consequential requirement one identifiable obligation. Check that it is necessary, traceable to a source, consistent with related rules and verifiable. Use Example Mapping if the intended result is unclear. Group concrete examples under the rule they illustrate. Work a typical case and a boundary, exception or counterexample with an observable result. Use a plausible conflicting interpretation to uncover questions. Preserve applicable rules on permissions, retries, duplicate effects and recovery.
3. Tie criteria to observable evidence. For quality requirements, name the measure, threshold, operating conditions and check. Leave thresholds open with a decision owner if they lack a source. Compare coverage against the parent outcome and identify decisions that prevent implementation or acceptance. Preserve design freedom unless a constraint is part of the requirement.

## Requirement identity

Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement and leave it unavailable for reuse. Use the repository's identity scheme, or agree stable identifiers for new tracked requirements. The Story records the change, so current documentation can describe the resulting requirement without a change narrative.
