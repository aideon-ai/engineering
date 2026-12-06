# Engineering 0.6.0 command migration

Release 0.7.0 keeps the 0.6.0 plugin names and commands. Update an existing 0.6.0 installation with the same commands. The table applies only to an upgrade from 0.5.0.

Update the marketplace, then update the bundle and each specialist plugin. Updating the bundle alone leaves the specialists at their installed version.

```bash
claude plugin marketplace update aideon-engineering
for plugin in engineering engineering-core engineering-discovery engineering-design engineering-planning engineering-delivery engineering-assurance engineering-improvement; do
  claude plugin update "$plugin@aideon-engineering"
done
```

Run `/reload-plugins` in Claude Code. The bundle installs all seven specialist plugins.
Use the destination command from the table.

| 0.5.0 command | 0.6.0 command |
| --- | --- |
| `/engineering:code-review` | `/engineering-assurance:code-review` |
| `/engineering:define-stories` | `/engineering-planning:define-stories` |
| `/engineering:design-domains` | `/engineering-design:design-domains` |
| `/engineering:diagnosing-bugs` | `/engineering-discovery:diagnosing-bugs` |
| `/engineering:engineering-guide` | `/engineering-core:engineering-guide` |
| `/engineering:grill-me` | `/engineering-discovery:grill-me` |
| `/engineering:grill-with-docs` | `/engineering-discovery:grill-with-docs` |
| `/engineering:grilling` | `/engineering-discovery:grilling` |
| `/engineering:handoff` | `/engineering-improvement:handoff` |
| `/engineering:implement` | `/engineering-delivery:implement` |
| `/engineering:improve-codebase-architecture` | `/engineering-design:improve-codebase-architecture` |
| `/engineering:intake` | `/engineering-core:intake` |
| `/engineering:integrate` | `/engineering-assurance:integrate` |
| `/engineering:manage-workstream` | `/engineering-delivery:manage-workstream` |
| `/engineering:plan-epics` | `/engineering-planning:plan-epics` |
| `/engineering:plan-features` | `/engineering-planning:plan-features` |
| `/engineering:plan-tasks` | `/engineering-planning:plan-tasks` |
| `/engineering:prototype` | `/engineering-discovery:prototype` |
| `/engineering:research` | `/engineering-discovery:research` |
| `/engineering:retro` | `/engineering-improvement:retro` |
| `/engineering:setup-engineering` | `/engineering-core:setup-engineering` |
| `/engineering:specify` | `/engineering-design:specify` |
| `/engineering:tdd` | `/engineering-delivery:tdd` |
| `/engineering:to-questionnaire` | `/engineering-discovery:to-questionnaire` |
| `/engineering:triage` | `/engineering-core:triage` |
| `/engineering:verify` | `/engineering-assurance:verify` |
| `/engineering:wayfinder` | `/engineering-discovery:wayfinder` |
| `/engineering:writing-for-agents` | `/engineering-improvement:writing-for-agents` |
