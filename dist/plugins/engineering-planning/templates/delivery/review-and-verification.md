# Review and verification

## Review findings

```markdown
## Review
**Subject** <change request or diff, head and examined receiving revision>
**Scope** <work and relevant contracts>
### Standards and design
**Disposition** <blocker, no blocker found, or incomplete>

| Blocking? | Location | Evidence and impact | Requested outcome |
| --- | --- | --- | --- |
| <yes or no> | <path and line or symbol> | <observation with rule or design rationale> | <correction or next check> |

### Intent
**Disposition** <blocker, no blocker found, or incomplete>

<Use the same finding fields, citing the relevant requirement or contract.>

**Limits** <missing inputs, checks or material risks outside the examined scope>
```

Subject, scope and a disposition per pass are essential. Include findings and limits when present. Add severity or focused check results when they help the author act. Keep the findings for each pass separate.

## Verification evidence

```markdown
## Verification
**Subject** <work and examined revision, receiving or candidate revision where relevant>
**Environment** <relevant environment, contract version and prerequisites>

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| <criterion or link> | <pass, fail or unverified> | <observed result and command or check link> |

**Reproduction or limitations** <material failures, stale evidence or checks that could not run. For a required later deployment observation, give its owner, timing and decision.>
```

Subject and criterion verdicts with their evidence or reason for remaining unverified are essential. Include environment and candidate details where they affect applicability. Give reproduction for material failures.
