# 3D printing workshop

A place to design, adapt and print parts, from a single spacer to a drawer full of tools. Keep the files, decisions and print results together so you or an agent can pick up a project later.

**[Browse the project directory](workspace/README.md)** · [Start a project](docs/getting-started.md) · [Examples](examples/README.md) · [Set up local tools](docs/installation.md)

## What are you making?

| Starting point | Useful next step |
| --- | --- |
| A new part | Capture the dimensions that matter and the intended fit. [Try a spacer from measurements](examples/spacer.md). |
| Existing CAD or print files | Identify the editable source, printable bodies, revisions and quantities. [Check a 3MF project](docs/research/3mf-projects.md). |
| A Gridfinity organizer | [Browse the collection](workspace/README.md#gridfinity) or [plan a divided bin and split drawer](examples/gridfinity.md). |
| A part that needs another try | [Record what happened](templates/print-feedback.md), revise a copy and compare it with the last print. |

## Working with an agent

Open this checkout and describe the result you want. For example, “I have a STEP file and two 3MFs for a bracket. Figure out which parts go together, check the mounting holes and estimate a print without sending it.”

[AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) lead to the same workflow. The [3D printing skill](.agents/skills/3d-printing/SKILL.md) handles ordinary projects. The [Gridfinity skill](.agents/skills/gridfinity/SKILL.md) adds discovery, drawer planning, generators, photo tracing and fitted holders.

## Workshop resources

- [Tool choices](docs/toolchain.md), [offline slicer](tools/README.md) and [troubleshooting](docs/troubleshooting.md)
- [Design checks](docs/design-principles.md), [measured fits](docs/measured-fits.md), [research](docs/research/README.md) and [workshop trials](tests/scenarios/README.md)
- [Tuning prints](docs/guides/tuning-prints.md), [printed gauges](docs/guides/gauge-prints.md) and their [sources](docs/guides/print-sources.md)
- [Project template](templates/project.md), [drawer template](templates/drawer.md) and [local settings template](SETTINGS.example.md)

The workspace is public by default. Keep local preferences in the ignored SETTINGS.local.md, sensitive files under private/ and unreviewed downloads in the [local library](workspace/library/README.md). The local workflow requires no subscription. Slicing stops at review.

[MIT license](LICENSE). External software and downloads retain their own terms.
