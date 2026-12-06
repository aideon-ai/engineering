# Engineering for AI-assisted software development

Turn uncertain ideas into well-defined changes. Give each agent session the context it needs, then verify the result before accepting it.

## Keep engineering decisions available across sessions

- **Lost context.** A new session reconstructs decisions from earlier conversations.
- **Unclear intent.** Agents fill the same gap in a requirement with different assumptions.
- **Overlapping changes.** Separate tasks can still touch the same interface or shared files.
- **Incomplete evidence.** Passing tests for each part can leave the combined behaviour unverified.

## From uncertainty to accepted software

- **Explore and design.** Resolve open questions, define expected behaviour and agree on contracts.
- **Plan and build.** Define work a session can complete and test within its scope.
- **Review and verify.** Assess the change and gather evidence for the agreed outcomes.
- **Integrate and improve.** Accept the change and retain decisions that matter to future work.

Use the activities your change needs. A small defect may need diagnosis, a regression test and a review. A contract migration can warrant separate design, coding and verification sessions.

## Find a workflow

- [Shape an idea](/workflows/shape-an-idea/) when the behaviour or constraints are still uncertain.
- [Build a feature](/workflows/build-a-feature/) when you have a defined capability to deliver.
- [Fix a defect](/workflows/fix-a-defect/) when existing behaviour differs from what you expect.
- [Migrate a system](/workflows/migrate-a-system/) when providers and consumers must change at different times.

[See all workflows](/workflows/)

## See Engineering in practice

This example follows one retry policy across two domains.

<ol class="delivery-example">
<li><strong>Agree on the contract.</strong> Retry a temporary outage. Reject an invalid request. A retry must produce only one receipt.</li>
<li><strong>Divide the work.</strong> One session changes the queue. Another changes receipts. Both work items link to the same policy.</li>
<li><strong>Verify the outcome.</strong> Interrupt processing after the service writes the receipt. Retry the job and check that exactly one receipt exists.</li>
</ol>

[Follow the feature workflow](/workflows/build-a-feature/)

In local trials, independent sessions adapted to a changed contract and a fresh session recovered progress from Git and simulated tracker records. [Review the evidence, cost comparisons and limitations](/evaluation/).

## Start with your existing repository

Keep your coding agent, work tracker and review process. Install the complete collection or choose a specialist plugin. Try a small change first and check whether another session can continue from the work and evidence you record.

[Get started with Engineering](/getting-started/) or [browse the reference](/reference/).
