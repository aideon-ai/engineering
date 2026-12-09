# Refunds architecture example

## Domain definition

**Purpose** Refunds determines eligible amounts and records refund outcomes.  
**Boundary** Refunds owns amount calculations and retry decisions. Receipts owns display and formatting.  
**Public interface** Refund result, defined below.  
**Verification** Exercise partial and full refunds at the public refund seam.

## Interface contract

**Owner** Refunds  
**Consumer** Receipts

For an eligible refund, return refunded and remaining amounts as integer cents. Repeating an accepted request with the same idempotency key returns the original amounts. An ineligible order returns an eligibility error and does not record a refund. When introducing the remaining amount, preserve the refunded amount field for existing consumers.

**Example** An eligible order for 1,000 cents refunded by 250 cents returns 250 refunded cents and 750 remaining cents.

## ADR-012 · Refunds owns the remaining amount

**Context** Two receipt consumers derived remaining amounts from order data. Their totals diverged when a refund was retried.  
**Decision** Return the recorded remaining amount from Refunds. The domain already owns the persisted refund outcome and can replay it consistently.  
**Consequences** Consumers display the returned amount. The public contract check covers a repeated request and requires the same result each time.
