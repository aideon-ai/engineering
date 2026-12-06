# Migrate a system

## When to use it

Use this route when a provider and its consumers must move to a new contract at different times.

## What you need

Identify the current contract, known consumers and deployment constraints. Agree what evidence permits retirement, including evidence from any consumers outside the repository.

## Workflow

<ol class="workflow-map">
<li><strong>Expand.</strong> Add the replacement contract and verify that the existing contract still works.</li>
<li><strong>Migrate.</strong> Move consumers in a safe order. Check that an incompatible provider or consumer revision fails the relevant check.</li>
<li><strong>Verify overlap.</strong> Verify the integrated state while both contracts are available.</li>
<li><strong>Retire.</strong> Check the agreed exit evidence before removing the old contract. Verify the remaining consumers at the resulting revision.</li>
</ol>

An atomic change can omit overlap when the agreed compatibility and deployment constraints permit it.

## Session boundaries

Agree on compatibility and exit criteria before splitting consumer changes into separate sessions. Give independent verification the integrated revision and the evidence required to permit retirement.

## Information produced

Keep the old and new contracts, consumer work items, combined verification results and evidence of readiness to retire the old contract.

## Completion

The receiving owner has evidence for every required consumer before accepting retirement. Passing tests for migrated consumers cover those consumers only.

## Worked example

[Staged migration](/workflows/examples/#staged-migration) follows a replacement timestamp contract through consumer migration and retirement.

## Related skills

[Design domains](/skills/design-domains/) · [Plan tasks](/skills/plan-tasks/) · [Implement](/skills/implement/) · [Verify](/skills/verify/) · [Integrate](/skills/integrate/)
