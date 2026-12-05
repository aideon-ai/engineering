# Deliver one change across independent AI sessions

For engineers and technical leads, the difficult part of parallel work is keeping separate changes compatible. Aideon Engineering gives each session a bounded task, a shared contract and a way to check the combined result.

## Recovering a decision across sessions

A second session picks up a half-finished feature. Its tests pass, but it assumes a different retry policy from the first session. Someone must now recover the decision and reconcile the code.

Keep the agreed behaviour and interface in the repository. Assign each session a domain and identify who owns shared files. The next engineer can see what has been decided, which changes can proceed together and what evidence the reviewer needs. [How Engineering organises work](/methodology/)

## One retry policy across two domains

<ol class="delivery-example">
<li><strong>Agree on the contract.</strong> Retry a temporary outage. Reject an invalid request. A retry must produce only one receipt.</li>
<li><strong>Divide the work.</strong> One session changes the queue. Another changes receipts. Both work items link to the same policy.</li>
<li><strong>Verify the outcome.</strong> Interrupt processing after the service writes the receipt. Retry the job and check that exactly one receipt exists.</li>
</ol>

The receiving engineer checks the receipt count before merging. Passing the queue and receipt tests separately would leave the retry case open. [Follow the feature workflow](/workflows/build-a-feature/)

## Evidence from delivery trials

In a concurrent development trial, two sessions adapted to a changed contract within their packages. A fresh session recovered their progress from Git and simulated tracker records. A separate migration exercise withheld approval to retire a contract until a simulated external consumer could use its replacement. [Read the evaluation evidence](/evaluation/)

Planning once may spare later sessions from repeating the investigation. A lead can use a stronger model to settle the contract and a lower-cost model for bounded coding work. In one paired trial, Engineering used fewer model tokens during coding but cost more overall. Neither workflow completed feature acceptance in that comparison. Count planning, coding, coordination, review and rework when assessing cost per accepted change.

## Try it on an existing change

[Fix a defect](/workflows/fix-a-defect/) when you can reproduce the failure. [Shape an idea](/workflows/shape-an-idea/) while the team considers alternative behaviours. [Migrate a system](/workflows/migrate-a-system/) when callers and providers must change at different times.

Use your existing repository, tracker and review process. Start with one change and give a fresh session the work item. Check whether it can find the decisions, make its change and return evidence another engineer can use. [Configure your repository](/getting-started/) or [browse the skills](/skills/).
