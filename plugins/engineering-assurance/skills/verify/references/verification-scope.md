# Verification scope and evidence

## What verification assesses

Independent verification decides whether the examined state meets the stated requirements, acceptance criteria and definition of done. The output is evidence and a verdict for each criterion. Review of the diff and the receiving owner's acceptance are separate activities. Keep findings separate from proposed fixes, and route fixes to the author or into remediation work.

Start from the work item, change request or revision, the named receiving branch, relevant parent criteria and affected contracts. Inspect code, existing evidence and applicable project checks. Run targeted checks where needed.

## Choose scope

| Scope | Typical evidence |
| --- | --- |
| Task | Domain-local behavioural and regression checks, unit tests and scoped constraints. |
| Story | Requirement and behavioural checks, contract tests and relevant integration tests. |
| Feature | Capability behaviour, domain composition and interface compatibility. |
| Epic | Combined outcomes across capabilities, end-to-end behaviour and quality requirements. |

Choose checks from the outcome and risks, including negative cases and measurable quality constraints where relevant. Use existing tooling. Prefer observing behaviour at a public interface when that is the behaviour being verified.

## Evidence validity

Record the examined commit, the relevant receiving revision or candidate merge revision, the criteria and contract versions where needed, the environment, the command or check link, and the observed result. State which criteria pass, fail or remain unverified. Include a reproduction for material failures. Use the repository's configured check, review or work record. If there is no native evidence surface, use a durable Markdown record linked to the examined state.

When the head, base, contract, requirement or relevant environment changes, determine what the change invalidates. Record why any retained evidence still applies to the new candidate. Refresh affected checks and evidence before acceptance. If applicability cannot be established, rerun the check or leave the criterion unverified.

## Evidence-only work

Evidence-only work is tracked verification that produces findings without changing the repository. Attach the evidence to the issue, or link an existing review or check, and identify the examined revision. A detached or disposable checkout can isolate test execution. Hand the evidence to the responsible owner, who accepts it against the issue criteria and records closure. If the work produces repository changes, they need a change request instead.
