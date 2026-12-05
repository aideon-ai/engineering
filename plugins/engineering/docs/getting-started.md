# Set up Engineering in an existing repository

## Install the plugin

In Claude Code, use the commands in [Install](../README.md#install). Use the full Engineering package in another agent environment so the selected skill can open its linked files.

## Find repository conventions

Open the project checkout. Find its agent entry point and identify how the team tracks work, reviews changes and runs checks. Find the domain documentation. Use the existing conventions when they cover the work.

Use [setup-engineering](../skills/setup-engineering/SKILL.md) to fill consequential gaps. It inspects the repository, recommends choices and previews the files before applying agreed changes. Check that a fresh session can locate the relevant guidance from the agent entry point. Work tracking and code review can use separate providers. If work records are local, put them where independent worktrees can find one current copy.

For a greenfield project, establish the minimum conventions that let a fresh session carry out the first change. Add domain documentation as its contents become known.

## Run one real change

Pick an existing small defect with a clear expected result. Give a fresh implementation session the work item and repository. Have a separate session review the change and verify the expectation. Check that the receiving owner can locate the result without either conversation. See the [small defect walkthrough](examples.md#small-defect).
