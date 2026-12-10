# Acceptance inputs

## Change request

A change request can be a hosted review or a durable record with a reachable branch or reviewable patch. Expect these fields, or their native review equivalents:

- **Work**: the qualified work item and any applicable parent.
- **Head**: the revision proposed for acceptance.
- **Receiving branch**: the target branch, as recorded in the work item's **Receiving branch** field. A local review record also supplies the examined base and a reachable ref or patch.
- **Change**: what changed and why, with any material scope limits.
- **Developer evidence**: relevant checks and observations.
- **Open checks and merge risks**: outstanding criteria, migration, compatibility, rollback or the impact of a failure.

The work reference, head, receiving branch, change and developer evidence are essential.

## Review findings

A review record identifies its subject (the change request or diff, the head and the examined receiving revision) and its scope. It gives a separate disposition for the standards and design pass and for the intent pass. The disposition is `blocker`, `no blocker found` or `incomplete`. Each finding states whether it blocks. It also gives its location, evidence, impact and the requested outcome. Limits name missing inputs, checks or material risks outside the examined scope.

## Verification evidence

A verification record identifies its subject (the work and examined revision, plus the receiving or candidate revision where relevant) and the environment. It gives a verdict of pass, fail or unverified for each criterion, with the observed result and command or check link, or the reason the criterion remains unverified. It records reproductions for material failures, stale evidence and checks that could not run. The record also gives any required later deployment observation, with its owner, timing and decision.

## Evidence validity

When you record evidence, such as verification of the combined parent state, record the examined commit, the relevant receiving revision or candidate merge revision, the criteria and contract versions where needed, the environment, the observed result and the command or check link. State which criteria pass, fail or remain unverified. Include a reproduction for material failures. Use the repository's configured check, review or work record. If there is no native evidence surface, use a durable Markdown record linked to the examined state.

Review and verification evidence applies only to the revisions it records. When the head, base, contract, requirement or relevant environment has changed since the evidence was recorded, determine what the change invalidates. Retained evidence needs a recorded reason why it still applies to the current candidate. Refresh affected checks and evidence before acceptance. If applicability cannot be established, rerun the check or treat the criterion as unverified.
