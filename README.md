# Astra Live

**Author and maintainer · ALivingFridge**

I adapted Lauren Tan’s pstack for a Chinese-language, single-agent workflow and developed the verification and export tools.

[简体中文](README.zh-CN.md) · [Original instructions](kit/AGENTS.md) · [Eight Skills](kit/ORIGIN.md) · [Attribution](docs/origin.md)

A project-scoped, Chinese-language workflow for one agent handling changing
requirements. This repository preserves the **2.0 RC4.1** kit. The separate
**0.1.0rc1** command-line utility verifies and exports it without changing a
global Skill directory.

## What happens when one requirement changes?

Suppose a project has two outputs, a chart of shipped units and an inventory
ID check. The user pauses the chart to reconsider its unit. The chart is
pending, its old result no longer represents a final decision, and the ID
check can continue. The [scripted example](examples/change.json) appends three
fictional decisions to a temporary TSV using the included upstream script.
It reads the rows back and makes no model calls.

```sh
python3 -IB cli.py verify
python3 -IB cli.py demo
```

Use Python 3.11+ on macOS or Linux with Bash for the demo. Verification
checks 59 original files, eight Skill headers, internal links and the
upstream license. It does not test host discovery or measure model behavior.

## Try a separate project

Review [the original project boundaries](kit/AGENTS.md) first. Export to a
new folder. The command refuses existing destinations.

```sh
python3 -IB cli.py export live-trial
python3 -IB cli.py verify live-trial
```

Open **live-trial** as its own project in a compatible host, preserving
`.agents/`. Use the selected Astra configuration. Keep your existing
workspace separate. Verification compares an untouched distribution exactly.
Once work begins, additional files will cause that strict check to fail.

| Need | Skill |
| --- | --- |
| Choose a method for a complex task | poteto-mode |
| Find a verifiable approach | figure-it-out |
| Compare options with a prototype | prototype |
| Follow an authorized task to an observable endpoint | autonomous-run |
| Pause a specified part of ongoing work | pause-safely |
| Reconstruct context from saved evidence | session-pickup |
| Check the delivered result via the user's entry point | prove-it-works |
| Assess evaluation design and inference limits | research-eval |

## Distribution

For an installed local helper run `python3 -m pip install .`, then
`astra-kit verify`. This installs the helper into the chosen Python
environment. It does not register Skills with a host. Run
`python3 -IB -m unittest discover -s tests -v` from source.

Adapted from Lauren Tan's pstack. See [the retained MIT notice](kit/LICENSE.pstack)
and [original mapping](kit/ORIGIN.md). The kit provides no background
scheduler, model switching or automated publication.

[Contribute](CONTRIBUTING.md) · [Privacy](SECURITY.md) · [Wrapper license](LICENSE)
