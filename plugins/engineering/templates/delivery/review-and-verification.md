# Review and verification

## Review findings

```markdown
## Review
**Subject** <change request or diff, head and examined receiving revision>
**Scope** <work and relevant contracts>
**Disposition** <blocker, no blocker found, or incomplete>

| Severity | Location | Observation and impact |
| --- | --- | --- |
| <severity> | <path and line or symbol> | <finding and supporting observation> |

**Limits** <missing inputs or unchecked material risks>
```

Subject, scope and disposition are essential. Include material findings and limits when present. Add focused checks where they explain a judgement.

## Verification evidence

```markdown
## Verification
**Subject** <work and examined revision, receiving or candidate revision where relevant>
**Environment** <relevant environment, contract version and prerequisites>

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| <criterion or link> | <pass, fail or unverified> | <observed result and command or check link> |

**Reproduction or limitations** <material failures, stale evidence or checks that could not run>
```

Subject and criterion verdicts with their evidence or reason for remaining unverified are essential. Include environment and candidate details where they affect applicability. Give reproduction for material failures.
