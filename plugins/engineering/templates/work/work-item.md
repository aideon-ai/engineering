# Work item

Use native fields or linked documents for any information the recipient can resolve. For each prerequisite identify the outcome needed, such as an accepted change, usable decision or verified contract. Keep exploratory questions in decision records.

## Common body

```markdown
# <Independently verifiable outcome>

**Level** <Epic, Feature, Story or Task>
**Nature** <defect, enhancement, migration, refactoring, integration or verification>
**Parent** <qualified work reference>

## Outcome
<Desired result and where it will be accepted>

## Scope
<Affected domains or package, work owned here, and relevant exclusions>

## Requirements and constraints
<Applicable requirements, originating proposal section, contracts, decisions and behaviour to preserve>

## Prerequisites
| Work or decision | Required outcome |
| --- | --- |
| <qualified reference> | <observable prerequisite> |

## Acceptance criteria
- [ ] <Observable criterion or an authoritative link>

## Verification
<Check or expected evidence, relevant revision and responsible activity. Include required seam, source of the expected result and setup when unavailable from the links.>

## Documentation
<Canonical records affected>
```

Level, outcome, scope and acceptance criteria are essential. Include parent, work nature, prerequisites, design sources and documentation when applicable. Add examples or implementation suggestions only where useful.

## Epic

Add meaningful delivery increments, required sequencing and transition or recovery criteria where they apply. The definition of done describes the Epic outcome.

## Feature

Name the supported capability, the affected domains and the point where combined behaviour can be verified. Link applicable shared contracts.

## Story

State the requirements being added, amended or retired. Link the requirements or proposed identities and give observable criteria for the change.

## Task

Name the owned domain, technical package or verification scope. Give the requirements and prerequisite outcomes needed to start and the expected check or evidence. For a repository change, make the receiving branch explicit or determinable from recorded parent and Git conventions. For evidence-only work, identify how the examined state is selected. Record shared-resource ownership or sequencing when applicable. For staged migrations, identify the accepted prerequisite, supported overlap or retirement evidence that determines when work can start.

```markdown
**Receiving branch** <declared target, for repository changes>
**Examined state** <revision or rule for selecting it, for evidence-only work>
**Shared resources** <owner or sequencing, when needed>
```

An implementer can start when it can locate the intended outcome, owned scope, criteria, applicable requirements and prerequisites, the receiving branch for a change, and the expected evidence. Existing records that supply these inputs are sufficient.

## Defect

Use this addition at any delivery level.

```markdown
## Reproduction
<Observed state and environment, smallest reliable steps and observed result>

## Expected behaviour
<Expected result and source, or unresolved decision>
```

Observed and expected behaviour are essential. Include the reproducing revision, environment and steps where known. Record missing information explicitly when it blocks action.
