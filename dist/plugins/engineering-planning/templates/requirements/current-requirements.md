# Current requirements

Use the relevant structure in the repository's current documentation. Include scenarios, exceptions and dependencies when they affect observable behaviour. Add worked examples when they make a rule easier to apply.

## Functional requirement

```markdown
### <requirement ID> · <behaviour>
<Actor or system obligation, trigger or context, and observable expected behaviour>
<Applicable rules, exceptions and behaviour to preserve>
<Acceptance criteria or link>
```

Identity, expected behaviour and acceptance criteria are essential. Trigger, rules and exceptions are conditional. A worked example pairs a concrete trigger and input with the expected observable result. Link the rule it illustrates.

## User story

```markdown
### <requirement ID> · <user outcome>
As <actor>, I need <capability in its operating context> so that <benefit>.

**Acceptance** <observable criteria or link>
```

Identity, actor, capability, benefit and acceptance are essential. Add behavioural scenarios when a reader would otherwise have to infer the result.

## Quality requirement

```markdown
### <requirement ID> · <quality objective>
**Scenario** <stimulus, affected domain or interface and expected response when they clarify the requirement>
**Measure and threshold** <metric, units and agreed threshold>
**Operating conditions** <load, environment, observation window or population>
**Verification** <measurement method or check link>
```

Measure, threshold, operating conditions and verification are essential for an agreed measurable requirement. Include the workload, sample or window and where measurement starts and ends when they affect interpretation. Keep unsettled thresholds in the proposal with the decision owner.
