# Worked workflows

These examples illustrate the handoffs a fresh session should receive.

## Small defect

A checkout denies free shipping at exactly the published minimum. The work item links the inclusive threshold rule and records reproduction at the boundary. An implementer runs a check that fails for the existing comparison, corrects it and reruns the check with values immediately below and above the threshold. One independent session reviews the proposed diff and verifies the outcomes. The receiving owner accepts the change. The clear issue and existing rule suffice for planning. [Sample defect record](../templates/examples/small-defect.md)

## Substantial enhancement

An order service must issue a receipt after a return. A proposal states when the return is complete, the data visible in the receipt and the behaviour when generation fails. The returns and receipts domains agree on the event contract. Each owns a Task and its check. One Task owns any shared test discovery or configuration. The parent verifies that the composition produces one receipt for a completed return, including retry where specified. A failed combined check is tracked against the candidate and corrected before parent acceptance. [Sample cross-domain handoff](../templates/examples/cross-domain.md)

## Staged migration

A reporting service is replacing a timestamp field consumed by export and notification domains. A proposal amends the requirement and records support for old and new representations during the transition. The contract gives a real interaction for each supported version with independently agreed expected results.

The provider expands its interface first. Independent consumer Tasks migrate against that baseline. The receiving owner verifies the combined candidate. The retirement Task requires evidence that supported consumers have left the old field and that persisted data has a recovery path. If a deployed external consumer still uses the field, local reference search cannot satisfy the prerequisite. [Staged changes](../references/work-model.md#staged-changes)

## Uncertain initiative

A team intends to run jobs across tenants but has yet to settle isolation and recovery guarantees. Use Wayfinder to track separate decisions and their dependencies. An isolated prototype helps evaluate recovery. Research establishes the platform limits and a stakeholder questionnaire resolves an access policy question. Link each result to the relevant question. A subsequent session uses the map and evidence to settle the dependent decision. Start the delivery specification when the relevant decisions are usable. [Wayfinder decision records](../skills/wayfinder/SKILL.md#tickets)
