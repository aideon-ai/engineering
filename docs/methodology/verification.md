# Verification

## What is being assessed

| Activity | Question | Output |
| --- | --- | --- |
| Developer testing | How does the author know the change behaves as intended? | Scoped checks and results supplied with the change. |
| Independent code review | Does the diff implement the intended change and respect repository standards and architectural contracts? | Findings tied to locations, scope and revision. |
| Independent verification | Does the examined state meet the stated requirements, acceptance criteria and definition of done? | Evidence and verdict by criterion. |
| Acceptance | Is the evidence sufficient to accept this outcome into its receiving branch or close the evidence-only issue? | The receiving owner's decision and closure record under the [Git lifecycle](git-lifecycle.md). |

A fresh reviewer or verifier starts with the work item, change request or revision, named receiving branch, relevant parent criteria and affected contracts. Inspect code, existing evidence and applicable project checks. Run targeted checks where needed. Keep findings separate from proposed fixes. Route fixes to the author or into remediation work.

## Verification scope

| Scope | Typical evidence |
| --- | --- |
| Task | Domain-local behavioural and regression checks, unit tests and scoped constraints. |
| Story | Requirement and behavioural checks, contract tests and relevant integration tests. |
| Feature | Capability behaviour, domain composition and interface compatibility. |
| Epic | Combined outcomes across capabilities, end-to-end behaviour and quality requirements. |

Choose checks from the outcome and risks, including negative cases and measurable quality constraints where relevant. Use existing tooling. Prefer observing behaviour at a public interface when that is the behaviour being verified.

## Developer testing loop

Choose one behaviour and its public seam using the issue and contract. Derive the expected result from a requirement, worked example or known regression. Use controlled dependencies at the seam where needed.

Fix broken test setup before relying on a baseline result. If the new check already passes, establish what it demonstrates before editing the code. Make the smallest scoped change that passes, then repeat for the next behaviour. Refactor with checks green and rerun affected checks after structural changes. Keep wider restructuring independently reviewable. If test-first is infeasible, record why and run the closest useful behavioural check.

## Evidence validity

Record the examined commit, relevant receiving revision or candidate merge revision, criteria and contract versions where needed. Also record the environment, the command or check link and the observed result. Be explicit about which criteria pass, fail or remain unverified. Include a repro for material failures. Use the repository’s configured check, review or work record. If there is no native evidence surface, use a durable Markdown record linked to the examined state. Use the [verification evidence structure](../../plugins/engineering-assurance/skills/verify/assets/review-and-verification.md#verification-evidence).

When the head, base, contract, requirement or relevant environment changes, determine what the change invalidates. Record why any retained evidence still applies to the new candidate. Refresh affected checks and evidence before acceptance. If applicability cannot be established, rerun the check or leave the criterion unverified.
