# Issue templates

Seed one template for each level and for a defect, so people and agents start from the same sections. Reuse existing templates and add only missing sections. Keep the classification in labels from the [work labels](work-labels.md), and the parent and prerequisites in native relationships.

| Tracker | Location | Classification |
| --- | --- | --- |
| GitHub | `.github/ISSUE_TEMPLATE/<name>.md` | `labels` in the front matter. Add `type: <issue type>` only when the organisation has that type. |
| GitLab | `.gitlab/issue_templates/<Name>.md` | A `/label ~"level::task"` quick action at the end of the body |
| Local Markdown | The shared record root, beside the records | Front matter fields |

GitHub applies front-matter labels in the web form only. When creating an issue from the CLI or API, pass the labels explicitly, such as `gh issue create --template "Task" --label "level:task,nature:enhancement,area:<domain>"`.

Start each template from the common body, and add the level's own sections after **Scope**. Epics, Features, Stories and Tasks each record their own **Branch** and their parent's **Branch** as their **Receiving branch**.

## Common body

```markdown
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
<Check or expected evidence, relevant revision and responsible activity>

## Documentation
<Canonical records affected>
```

## Templates

| Template | Labels | Added sections |
| --- | --- | --- |
| Epic | `level:epic`, `needs-triage` | `## Increments` with sequencing and any transition or recovery criteria |
| Feature | `level:feature`, `needs-triage` | `## Capability` naming the affected domains, shared contracts and where combined behaviour is verified |
| Story | `level:story`, `needs-triage` | `## Requirement changes` listing each requirement added, amended or retired |
| Task | `level:task`, `needs-triage` | For evidence-only work, `**Examined state** <revision or rule>` in place of the branch fields |
| Defect | `nature:defect`, `needs-triage` | `## Reproduction` and `## Expected behaviour`. Triage adds the level. |
| Decision | `level:decision`, `needs-triage` | Replaces the common body with `## Question`, `## Options`, `## What the answer changes` and `**Owner** <who decides>` |

A GitHub Task template:

```markdown
---
name: Task
about: An independently actionable change or check within one domain or package
title: ""
labels: level:task, needs-triage
---

**Branch** <exact branch name for this item's work, or delete for evidence-only work>
**Receiving branch** <parent's exact Branch, or the default branch for root work>

## Outcome
<Desired result and where it will be accepted>

## Scope
<Owned domain, technical package or verification scope, and relevant exclusions>

## Requirements and constraints
<Applicable requirements, contracts, decisions and behaviour to preserve>

## Prerequisites
| Blocker | Required outcome |
| --- | --- |
| <qualified reference> | <accepted change, usable decision or verified contract> |

## Acceptance criteria
- [ ] <Observable criterion or an authoritative link>

## Verification
<Check or expected evidence, relevant revision and responsible activity>

## Documentation
<Canonical records affected>
```

Add `config.yml` with `blank_issues_enabled: false` when every issue should start from a template.
