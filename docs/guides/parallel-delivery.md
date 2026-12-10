# Plan work for independent sessions

1. Define the parent outcome and where the combined result will be verified. Add intermediate levels where they make an independently verifiable outcome clearer.
2. Give each ordinary implementation Task one domain or technical package. Record its outcome, owned scope, links, prerequisites and expected evidence, with its exact **Branch** and **Receiving branch**. Settle any shared contract before the work depending on it.
3. Check likely shared writes, including build files, schemas, generated artefacts, lock files and integration tests. Assign one owner or sequence the edits. If a prerequisite is already accepted, check that it supplies the required outcome at the relevant revision.
4. Start each independent session with its work item. Use the configured tracker to coordinate assignments. Link shared investigations and record their limitations for the sessions using the findings.
5. Accept each child change into the parent's branch. Verify the combined state once every required child is accepted. Until then, record an unmet parent criterion as incomplete. Record combined failures against the examined state and dispatch corrections. Submit the parent change only when its outcome is ready for review.

Repeat the candidate checks affected by a new receiving revision or contract. An automatic rebase can be unnecessary if the prospective merge can be examined. See the [Git lifecycle](../methodology/git-lifecycle.md#when-work-changes) for changes, remediation and evidence validity.

A contract migration benefits from independently verifiable stages. See the [worked migration](examples.md#staged-migration).
