# Worked workflows

These examples illustrate the handoffs a fresh session should receive.

## Small defect

An imported key with a trailing space cannot be found by its printed name. The work item links the import rule and gives a reproduction. An implementer observes the lookup fail, corrects the import and verifies that the normalised key is found and internal spaces still matter. One independent session reviews the proposed diff and verifies both outcomes. The receiving owner accepts the change. The clear issue and existing rule suffice for planning. [Sample defect record](../examples/small-defect.md)

## Substantial enhancement

An order service must show the refunded and remaining amounts on a receipt. Refunds owns the calculation and Receipts owns presentation. Each domain owns a Task and tests against the agreed contract. The Feature owns the shared system-test fixture. The first combined check shows the refund, but the composition adapter drops the remaining amount. A remediation Task fixes the adapter and the parent verifies both amounts before acceptance. [Sample cross-domain handoff](../examples/cross-domain.md)

## Staged migration

A reporting service is replacing a timestamp field consumed by export and notification domains. A proposal amends the requirement and records support for old and new representations during the transition. The contract gives a real interaction for each supported version with independently agreed expected results.

The provider expands its interface first. Independent consumer Tasks migrate against that baseline. The receiving owner verifies the combined candidate. The retirement Task requires evidence that supported consumers have left the old field and that persisted data has a recovery path. If a deployed external consumer still uses the field, local reference search cannot satisfy the prerequisite. [Staged changes](../methodology/work-model.md#staged-changes)

## Uncertain initiative

A team intends to run jobs across tenants but has yet to settle isolation and recovery guarantees. Use Wayfinder to track separate decisions and their dependencies. An isolated prototype helps evaluate recovery. Research establishes the platform limits and a stakeholder questionnaire resolves an access policy question. Link each result to the relevant question. A subsequent session uses the map and evidence to settle the dependent decision. Start the delivery specification when the relevant decisions are usable. [Wayfinder decision records](../../plugins/engineering-discovery/skills/wayfinder/references/DECISION-RECORDS.md#tickets)
