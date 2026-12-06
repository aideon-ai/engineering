# Build a feature

## When to use it

Use this route to deliver a defined capability in an existing application. If the expected behaviour is still disputed, [shape the idea](/workflows/shape-an-idea/) first.

## What you need

Bring a user or operator scenario, the behaviour you must preserve and the repository's review and verification conventions.

## Workflow

The cross-domain route has two levels of acceptance.

<ol class="workflow-map">
<li><strong>Define the feature.</strong> Establish the expected behaviour and parent acceptance criteria.</li>
<li><strong>Design the shared contract.</strong> Define the interface, ownership and how consumers can test it.</li>
<li><strong>Plan and build the child changes.</strong> Run provider and consumer work in parallel once the contract is agreed and both can proceed independently.
<ul class="workflow-branches">
<li><strong>Provider</strong> Expose the agreed behaviour and test its supported outcomes.</li>
<li><strong>Consumer</strong> Adopt the interface and check behaviour at its public boundary.</li>
</ul>
Sequence work that shares resources or depends on an unfinished contract.</li>
<li><strong>Review, verify and accept each child.</strong> Check each candidate and integrate accepted changes into the receiving branch.</li>
<li><strong>Verify and accept the feature.</strong> Test the combined behaviour at the parent revision before the receiving owner accepts it.</li>
</ol>

For a single-domain change with agreed scope and criteria, make the change directly. Write a proposal or revisit the design when the change raises consequential questions about intent or boundaries.

## Session boundaries

Keep requirements and design together while they inform each other. Give each implementer the task, receiving branch and relevant contract. Use an independent session for review and verification. The same independent session can do both for a small change.

## Information produced

Record the criteria, contract and work items. Link each change request to its evidence. For child changes, retain both child evidence and the checks on the integrated state.

## Completion

The receiving owner can accept the feature when the combined state satisfies the feature criteria and any required documentation is current.

## Worked example

[Substantial enhancement](/workflows/examples/#substantial-enhancement) follows a refund calculation through separate domain changes and a fix found during combined verification.

## Related skills

[Specify](/skills/specify/) · [Design domains](/skills/design-domains/) · [Plan tasks](/skills/plan-tasks/) · [Implement](/skills/implement/) · [Code review](/skills/code-review/) · [Verify](/skills/verify/) · [Integrate](/skills/integrate/)
