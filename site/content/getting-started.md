# Get started with Engineering

Install Engineering from GitHub, then use it on one change in your repository.

## 1. Choose your coding agent

[Claude Code](#claude-code) · [Codex](#codex) · [OpenCode](#opencode) · [Other coding agents](#other-coding-agents)

## 2. Install from GitHub

Each agent installs Engineering from the repository. The `main` branch contains the current release. Release tags, such as `v<!-- version -->`, keep an installation on a fixed version.

### Claude Code

Install the complete collection from your shell.

<!-- claude-install -->

The complete collection installs the seven specialist plugins. To install only some of them, see the [plugin catalogue](/plugins/). To stay on a release, add the marketplace as `aideon-ai/engineering@v<!-- version -->`.

### Codex

Add the marketplace and install the specialist plugins you need. Codex has no plugin dependencies, so it installs each specialist separately. [Codex plugin documentation](https://developers.openai.com/codex/plugins)

<!-- codex-install -->

To stay on a release, add the marketplace with `--ref v<!-- version -->`.

### OpenCode

Install individual skills with the [skills installer](https://github.com/vercel-labs/skills). It copies each skill with its supporting files to `.agents/skills`, where OpenCode discovers them. [OpenCode skill documentation](https://opencode.ai/docs/skills/)

<!-- skills-install -->

To install from a release, use `aideon-ai/engineering@v<!-- version -->`. To use a local clone instead, add its `plugins` directory to the `skills` list in `opencode.json`.

### Other coding agents

Each skill is a self-contained [Agent Skills](https://agentskills.io/) directory. Use the skills installer with your agent's name, or copy a skill directory from `plugins/<plugin>/skills/`. A skill does not need the rest of Engineering to run. When it hands work to a skill you have not installed, it returns the handoff for a separate session.

We checked release <!-- version --> locally with Claude Code 2.1.336, Codex 0.173.0, OpenCode 1.19.6 and skills 1.10.1. The checks covered discovery, installation and access to supporting files. They did not run a model session in Codex or OpenCode.

## 3. Configure your repository

Use existing conventions for work tracking, domain documentation, Git review and verification. Run [setup-engineering](/skills/setup-engineering/) if a fresh session cannot determine an important convention. The skill inspects the repository and previews proposed configuration before writing it.

If you keep work records in Markdown, place them where independent Git `worktrees` can read the same current records.

## 4. Run your first change

Pick a small defect with a reproducible failure and a known expected result. Give the session making the change the work item and repository. Have another session review the proposed change and verify the expected result. The receiving owner can then accept the change using the recorded evidence.

[Follow the defect workflow](/workflows/fix-a-defect/) or [read the small defect example](/workflows/examples/#small-defect).
