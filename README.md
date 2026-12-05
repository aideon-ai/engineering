# Engineering

Engineering is a model-independent set of skills for understanding software, designing domain boundaries and delivering changes across independent coding sessions. It uses structured handoffs, recursive Git integration and independent verification. Work tracking and change review use each project's existing tools.

## Install

```sh
claude plugin marketplace add aideon-ai/engineering
claude plugin install engineering@aideon-engineering
```

Run `/engineering-core:engineering-guide` to choose an activity or `/engineering-core:setup-engineering` to establish repository conventions. The complete installation adds all seven specialist plugins. To install review, verification and integration alone, use `claude plugin install engineering-assurance@aideon-engineering`.

For an existing installation, follow the [0.6.0 upgrade and command map](docs/command-migration.md). For another agent environment, open the relevant skill in the canonical source or its specialist package.

## Read and contribute

- [Getting started](plugins/engineering/docs/getting-started.md)
- [Workflow and worked examples](plugins/engineering/docs/examples.md)
- [Product specification and skill map](plugins/engineering/PRODUCT.md)
- [Release history](HISTORY.md) and [source provenance](plugins/engineering/UPSTREAM.md)
- [Regression checks and evaluation](tests/engineering/README.md)

The [MIT licence](LICENSE) covers original Engineering material. Engineering retains the [upstream MIT notice](plugins/engineering/LICENSE-AI-HERO) for material derived from AI Hero.

## Package development

Edit the canonical skills in `plugins/engineering/` and the package assignments in `skills.json`. Regenerate the tracked marketplace, packages and command map after changing their source.

```sh
python3 scripts/package_plugins.py
ENGINEERING_TEST_CLAUDE=1 python3 -B -m unittest discover -s tests/engineering -v
```

The opt-in host checks use temporary Claude Code configurations and a separate product checkout.
