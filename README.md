# Gridfinity tooling

Find a part that fits, generate a standard one, or make a holder for a particular object. This repository keeps the instructions, workshop projects and evidence behind those decisions together. You can use it with a coding agent or work through the steps yourself. The local tools require no subscription.

[Get started](docs/getting-started.md) · [Install tools](docs/installation.md) · [Explore examples](examples/README.md) · [See what was tested](tests/scenarios/README.md)

<a href="workspace/projects/fileholder/PROJECT.md"><img src="workspace/projects/fileholder/views/4_iso_front_right.png" alt="Six needle files and a handle on separate ramps" width="31%"></a>
<a href="examples/README.md"><img src="examples/layout.png" alt="A divided bin on a split drawer grid" width="63%"></a>

## Start with an object

> I have six needle files, a detachable handle and about 95 mm of drawer clearance. Find the smallest practical footprint. Show me how I’ll pick them up and tell me which measurement could change the design.

The [shared skill](.agents/skills/gridfinity/SKILL.md) covers discovery, planning, generation, capture, design, adaptation and validation. Use only the steps the job needs. Record a short recipe beside the result so the next revision starts with the actual constraints.

| Workshop project | What to look for |
| --- | --- |
| [Needle files](workspace/projects/fileholder/PROJECT.md) | Balancing tilt, exposed grip and very little headroom |
| [Caliper](workspace/projects/caliperholder/PROJECT.md) | Supporting the beam while protecting the jaw tips |
| [Everyday tools](workspace/projects/toolholders/PROJECT.md) | Comparing orientations and revising a failed cutter print |
| [Book boxes](workspace/projects/Books/README.md) and [fit kit](workspace/projects/Fit-kit/README.md) | Hardware trials, color assignments and assembly |
| [Drawer plates](workspace/drawers/README.md) | Segments, edge rails and the number of copies to print |

## Working here

[AGENTS.md](AGENTS.md) directs agents to the same workflow. Claude Code imports it through [CLAUDE.md](CLAUDE.md). Keep workshop preferences in an ignored copy of [SETTINGS.example.md](SETTINGS.example.md) named SETTINGS.local.md. Projects and measurements in workspace are public by default. Keep sensitive inputs in private/ and third-party downloads in the [local library](workspace/library/README.md).

Read the [tool choices](docs/toolchain.md), [design checks](docs/design-principles.md), [troubleshooting guide](docs/troubleshooting.md) and [research collection](docs/research/README.md) for more detail. Slicing stops at offline review. Physical fit belongs in the project's print record.

[MIT license](LICENSE). External software and downloads retain their own terms.
