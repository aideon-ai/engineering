# Review techniques

## Standards and design

Apply documented rules at the changed paths. Cite the rule and consequence of a violation. Focus on correctness, compatibility, complexity, naming, documentation and maintenance of the public contract. Refer to existing check results for mechanically enforced rules.

Use these design heuristics to investigate a concrete cost in the diff. Documented repository standards take precedence. Label a possible smell as a judgement and tie it to a consequence.

| Heuristic | Evidence to investigate | Possible correction |
| --- | --- | --- |
| Mysterious Name | The name hides what a value represents or an operation does. | Rename it. Examine the responsibility if no precise name fits. |
| Duplicated Code | Several places independently express the same policy. | Give the shared policy one implementation. |
| Feature Envy | An operation mainly inspects another object’s state. | Move the operation to the owner of the state. |
| Data Clumps | The same group of values travels together repeatedly. | Model the group as a named type where it has a coherent meaning. |
| Primitive Obsession | Raw values repeat a domain concept’s rules or validation. | Use a type that can preserve those rules. |
| Repeated Switches | Several callers make the same case distinction. | Put the decision in one place, using a dispatch table or polymorphism where useful. |
| Shotgun Surgery | One policy change requires scattered edits. | Bring the related decisions under one responsibility. |
| Divergent Change | One module changes for several unrelated reasons. | Split it along those responsibilities. |
| Speculative Generality | An extension point has no current consumer or requirement. | Remove the unused indirection. |
| Message Chains | A caller navigates several objects to reach an outcome. | Give the caller an operation that hides the traversal. |
| Middle Man | A layer passes calls through with little responsibility of its own. | Remove the layer if it provides no useful boundary. |
| Refused Bequest | A subtype ignores or overrides most of the inherited contract. | Consider composition or a narrower interface. |

For material tests, apply the [test quality checks](../../support/tdd/TEST-DESIGN.md#assess-a-test).

## Intent

Walk the changed behaviour against the governing source. Look for partial or missing requirements, results or error paths inconsistent with the requirement, and behaviour outside the agreed scope. Cite the rule or criterion and the input, state or caller for which the implementation differs. For an inferred concern, state what is inferred and what check would settle it. Where the intent is unavailable, record which aspects of this pass remain incomplete.
