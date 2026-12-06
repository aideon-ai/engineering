# Get started with Engineering

Install Engineering from GitHub, then use it on one change in your repository.

## 1. Choose your coding agent

[Claude Code](#claude-code) · [Codex](#codex) · [OpenCode](#opencode) · [Other coding agents](#other-coding-agents)

## 2. Install from GitHub

### Claude Code

Install the complete collection from your shell.

<!-- claude-install -->

For selective installation, see the [plugin catalogue](/plugins/).

### Codex

Clone and link the skill as shown below. Start Codex in your project and use `$verify` to select the linked skill. [Codex skill documentation](https://developers.openai.com/codex/skills)

### OpenCode

Clone and link the skill as shown below. Start OpenCode in your project and ask the agent to load the `verify` skill. [OpenCode skill documentation](https://opencode.ai/docs/skills/)

### Link a skill for Codex or OpenCode

From a directory beside your project, clone Engineering. Run the remaining commands from your project root. The link keeps the skill and its supporting files together in the Engineering checkout.

<!-- linked-install -->

To add another skill, open its page in the [skill catalogue](/skills/) and follow the packaged instructions link to find its directory. Use the canonical instructions link if the catalogue lists only the complete package. Link the directory from your clone in the same way.

Restart the agent after linking. To update the source, run `git pull --ff-only` in the Engineering checkout.

### Other coding agents

Use your agent’s Agent Skills discovery mechanism. A directory link preserves relative references to supporting files. Retain the surrounding package if the agent requires a copy. Check that the agent discovers the skill and can open its linked files before attempting a change.

<!-- compatibility -->

## 3. Configure your repository

Use existing conventions for work tracking, domain documentation, Git review and verification. Run [setup-engineering](/skills/setup-engineering/) if a fresh session cannot determine an important convention. The skill inspects the repository and previews proposed configuration before writing it.

If you keep work records in Markdown, place them where independent Git `worktrees` can read the same current records.

## 4. Run your first change

Pick a small defect with a reproducible failure and a known expected result. Give the session making the change the work item and repository. Have another session review the proposed change and verify the expected result. The receiving owner can then accept the change using the recorded evidence.

[Follow the defect workflow](/workflows/fix-a-defect/) or [read the small defect example](/workflows/examples/#small-defect).
