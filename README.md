# Astra Live

[中文说明](README.zh-CN.md) · [Read the project rules in Chinese](kit/AGENTS.md)

> Hold off on the chart. I want to compare shipments by weight instead of
> counting units. Keep checking the inventory IDs.

In this example, the user has paused one part of the job. The unit-count chart is out of date,
the replacement is still undecided, and the ID check can continue. If I come
back tomorrow, I want to know which decision is still open.

Astra Live is my Chinese adaptation of **Lauren Tan’s [pstack](kit/ORIGIN.md)**
for work with a single agent. The project folder contains short rules and
eight Skills. The small Python utility in this repository checks the kit
and exports it to a fresh directory.

## What gets recorded

The [scripted example](examples/change.json) records three fictional decisions.

1. `request-01` asks for a chart in units and a separate inventory ID check.
2. `request-02` puts the chart on hold. Anyone picking up the work should leave the old chart out of the final delivery.
3. The entry for `inventory.csv` records the ID check as complete. The choice of chart units is still open.

To replay this log, run the following from the repository root on macOS or
Linux with Bash and Python 3.11 or later.

```sh
python3 -IB cli.py demo
```

The demo sends the three records through the [Bash log writer](kit/.agents/skills/poteto-mode/references/show-me-your-work/scripts/log.sh)
and reads the temporary TSV back. The output includes `simulation: true` and
`model_called: false`. The ID check is a line in the example log. Testing
whether an agent follows the request would require a separate run with a
model and inventory data.

## Try a project copy

Read the [kit README](kit/README.md) first. Choose a destination that does
not exist yet. Export refuses to overwrite a project.

```sh
python3 -IB cli.py verify
python3 -IB cli.py export live-trial
python3 -IB cli.py verify live-trial
```

The first check covers the bundled kit. The last checks the fresh copy against
the same [manifest](manifest.json). Both check the contents of 59 files,
eight Skill headers, 125 local links and the upstream license. Run the last
check **before** you start working. Adding a project file will make a later
comparison differ from the original distribution.

Open `live-trial` as a separate project in a compatible host, keep the hidden
`.agents/` directory and select the model there. The helper leaves global
settings alone. Session handoff depends on the records you save.

## Where to look in the kit

For the request above, start with [pause-safely](kit/.agents/skills/pause-safely/SKILL.md).
For a later session, see [session-pickup](kit/.agents/skills/session-pickup/SKILL.md).
To check the finished work against its sources, see [prove-it-works](kit/.agents/skills/prove-it-works/SKILL.md).
The [adaptation notes](kit/ORIGIN.md) map all eight Skills to their sources
and explain what I left out.

The version number `2.0 RC4.1` identifies the preserved
Chinese kit. `0.1.0rc1` identifies the verifier and exporter. Install the
helper with `python3 -m pip install .` in a virtual environment and run
`astra-kit verify`. Run its tests with `python3 -IB -m unittest discover -s tests -v`.

Chinese adaptation and helper by **ALivingFridge**. The [distribution record](docs/origin.md)
covers the original archive and AI-assisted packaging. The [upstream MIT notice](kit/LICENSE.pstack)
and [helper license](LICENSE) are both included.

[Handling project logs](SECURITY.md) · [Contributing](CONTRIBUTING.md)
