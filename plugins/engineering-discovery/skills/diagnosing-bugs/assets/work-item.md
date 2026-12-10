# Work item

Use native fields or linked documents for any information the recipient can resolve. Keep exploratory questions in decision records.

Record classification as labels from the repository's work labels. Each item has one level label and one category label, with area and lane labels where they apply. The category label is the nature label, or a repository category that takes its place in the triage category mapping. Where the tracker has a native type for the level, set it as well. Record the parent as a native sub-issue or child link, and each prerequisite as a native blocking link. Where the tracker has no such relationship, write `**Parent** <qualified reference>` at the top of the body and list the prerequisite in the table.

Each work item that changes the repository has its own branch for the work that meets it, at every level. Write its exact name in **Branch**. Write the parent's exact **Branch** in **Receiving branch**, or the default branch for root work. Copy the name. Do not describe it, as in "the Feature branch". Agents use these fields as written and do not work out a branch from a naming rule or another issue.

## Common body

```markdown
# <Independently verifiable outcome>

**Branch** <exact branch name for this item's work>
**Receiving branch** <parent's exact Branch, or the default branch for root work>

## Outcome
<Desired result and where it will be accepted>

## Scope
<Affected domains or package, work owned here, and relevant exclusions>

## Requirements and constraints
<Applicable requirements, originating proposal section, contracts, decisions and behaviour to preserve>

## Prerequisites
| Blocker | Required outcome |
| --- | --- |
| <qualified reference> | <accepted change, usable decision or verified contract> |

## Acceptance criteria
- [ ] <Observable criterion or an authoritative link>

## Verification
<Check or expected evidence, relevant revision and responsible activity. Include required seam, source of the expected result and setup when unavailable from the links.>

## Documentation
<Canonical records affected>
```

The level label, outcome, scope and acceptance criteria are essential. For a repository change, **Branch** and **Receiving branch** are essential too. Include the parent, nature label, design sources and documentation when applicable. List a prerequisite only when its required outcome is not clear from the blocker, or when the tracker has no blocking link. Omit an empty section. Add examples or implementation suggestions only where useful.

## Epic

Add useful delivery increments, required sequencing and transition or recovery criteria where they apply. The definition of done describes the Epic outcome.

## Feature

Name the supported capability, the affected domains and the point where combined behaviour can be verified. Link applicable shared contracts.

## Story

State the requirements being added, amended or retired. Link the requirements or proposed identities and give observable criteria for the change.

## Task

Name the owned domain, technical package or verification scope. Give the requirements and prerequisite outcomes needed to start and the expected check or evidence. For evidence-only work, replace **Branch** and **Receiving branch** with the examined state, or the rule for selecting it. Add the lane label for each shared resource the Task changes, and record the lane's claim, release and sequencing once, on the parent or in the domain documentation. For staged migrations, identify the accepted prerequisite, supported overlap or retirement evidence that determines when work can start.

```markdown
**Examined state** <revision or rule for selecting it, for evidence-only work>
```

An implementer can start when it can locate the intended outcome, owned scope, criteria, applicable requirements and prerequisites, the **Branch** and **Receiving branch** for a change, and the expected evidence. Existing records that supply these inputs are sufficient.

## Defect

Use this addition at any delivery level.

```markdown
## Reproduction
<Observed state and environment, smallest reliable steps and observed result>

## Expected behaviour
<Expected result and source, or unresolved decision>
```

Observed and expected behaviour are essential. Include the reproducing revision, environment and steps where known. Record missing information explicitly when it blocks action.
