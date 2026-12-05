# Engineering for independent agent sessions

Use shared requirements to plan changes for independent sessions. Verify the combined result before merging.

## From a work item to an accepted change

To change a retry policy across two domains, give each session the same contract.

<ol class="delivery-example">
<li><strong>Specify the contract.</strong> Retry transient failures only.</li>
<li><strong>Make changes by domain.</strong> Give each session a work item and a branch.</li>
<li><strong>Verify the combined change.</strong> Check that both domains honour the contract before accepting the result.</li>
</ol>

[See the feature workflow](/workflows/build-a-feature/)

## Start with the work

[Fix a defect](/workflows/fix-a-defect/) with a reproducible failure and a regression test. [Shape an idea](/workflows/shape-an-idea/) when key decisions are open. [Migrate a system](/workflows/migrate-a-system/) when producers and consumers change independently.

[Configure your repository](/getting-started/) or [browse the skill catalogue](/skills/).
