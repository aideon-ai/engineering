# Review inputs

## Change request

A change request can be a hosted review or a durable record with a reachable branch or reviewable patch. Expect these fields, or their native review equivalents:

- **Work**: the qualified work item and any applicable parent.
- **Head**: the revision under review.
- **Receiving branch**: the target branch, as recorded in the work item's **Receiving branch** field. A local review record also supplies the examined base and a reachable ref or patch.
- **Change**: what changed and why, with any material scope limits.
- **Developer evidence**: relevant checks and observations, including before and after where useful.
- **Open checks and merge risks**: outstanding criteria, migration, compatibility, rollback or the impact of a failure, when they apply.

The work reference, head, receiving branch, change and developer evidence are essential. Record any that are missing as a limit on the review.

## Work item

Take the intent from the work item and its linked records:

- **Outcome**: the desired result and where it will be accepted.
- **Scope**: the affected domains or package and the work owned here, with relevant exclusions. Behaviour outside this scope is an out-of-scope finding.
- **Requirements and constraints**: applicable requirements, the originating proposal section, contracts, decisions and behaviour to preserve.
- **Acceptance criteria**: observable criteria or an authoritative link.
- **Verification**: the expected check or evidence, including the required seam and the source of the expected result.
- **Defect additions**: the observed state, reproduction and the expected behaviour with its source, or an unresolved decision.

Accept equivalent native tracker fields and linked documents.
