# Proposed specification

Essential sections can use links to durable records. Include conditional sections when they affect planning or acceptance. Add worked examples where they clarify a rule.

```markdown
# Proposed specification · <outcome>

**Baseline** <repository and revision>
**Sources** <request, evidence and agreed decision links, with who agreed each decision>

## Outcome and scope
<Who or what needs a change, why, and the boundary of the proposal>

## Intended behaviour
<Requirements to add, amend or retire, material cases and behaviour to preserve. Identify each delta when several records change.>

## Acceptance
<Observable criteria or links to their authoritative definitions>
**Testing decisions** <Criterion or scenario, agreed public seam, expected result source, check or fixture, and owner or level of combined evidence when another session depends on these decisions>

## Constraints and design changes
<Applicable contracts, compatibility or migration constraints, and agreed design changes. Link affected security controls and operational requirements where applicable.>

## Open decisions
<Question, owner, recommendation, affected work and what must wait. Include each unconfirmed assumption.>
```

The baseline, sources, outcome, intended behaviour and acceptance are essential. Constraints, design changes and open decisions are conditional. Work that an open decision affects is blocked until the owner records an answer. An agent's recommendation is not an answer.
