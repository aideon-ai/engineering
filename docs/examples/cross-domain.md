# Cross-domain delivery · Show remaining refund on receipts

Illustrative records from independent tracking and Git review systems. Identifiers and revisions below serve as examples.

## Feature · BILL-80

Show refunded and remaining amounts on a receipt. Refunds owns the calculation. Receipts owns presentation. The combined check imports an eligible order, applies a partial refund and reads its receipt. The Feature branch `work/bill-80` targets `main`.

## Task · BILL-81

In Refunds, implement contract revision 2. For a 1,000-cent eligible order and a 250-cent refund, the public result must provide 250 refunded cents and 750 remaining cents. Run the Refunds contract check. Target `work/bill-80`.

## Task · BILL-82

In Receipts, display the two fields defined by contract revision 2. Start when that contract is agreed and reachable from `work/bill-80`. Local tests use contract examples and can run before BILL-81 is merged. The shared system-test fixture belongs to the Feature. Target `work/bill-80`.

## Integration outcome

Review requests `shop/billing!27` and `shop/billing!28` were accepted into `work/bill-80`. The owner confirmed both merges before closing BILL-81 and BILL-82. On combined revision `d831aa1`, the receipt showed 250 refunded cents and no remaining amount. The composition adapter had dropped the second field. The Feature was not closed.

## Remediation and upward handoff

BILL-83 targeted `work/bill-80` from `d831aa1` and corrected the adapter. After that Task was reviewed and merged, the system check observed both values on `f81d50e`. The parent change request `shop/billing!32` linked BILL-80, the failed observation and the new combined evidence. The receiving owner evaluated the candidate against `main`, merged it and recorded BILL-80 as accepted.
