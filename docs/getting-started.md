# First project

Open the checkout as the working directory in your agent. [AGENTS.md](../AGENTS.md) points to the [Gridfinity skill](../.agents/skills/gridfinity/SKILL.md). Claude Code uses its [Markdown import convention](https://code.claude.com/docs/en/memory). An agent without automatic discovery can read those two files directly.

1. [Install](installation.md) the tools you need. A search or a drawer sketch needs no CAD installation.
2. If SETTINGS.local.md is absent, copy [SETTINGS.example.md](../SETTINGS.example.md) to that name at the root. Record working commands, printer details and general preferences. Keep credentials out. A project-specific measurement goes with the project.
3. Describe the contents, known dimensions, drawer opening, which way is front, and what you want back. Ask for a comparison first if the tradeoff matters.

> Find a Gridfinity holder for a 6-inch Clockwise caliper. It measures 239 mm closed. I have a single free row six cells wide. Keep weight off the measuring faces. Compare candidates and show any fit risks before modeling.

> Generate a divided 2 × 3 bin, 4U high, with front and rear compartments. Save STEP and STL, inspect the mesh and estimate an offline slice. Do not send a print.

[Work through that bin and a drawer layout](../examples/README.md) or inspect the [caliper project](../workspace/projects/caliperholder/PROJECT.md).

## Save enough to repeat the job

Use workspace/projects/name for an object, workspace/drawers/name for a layout and workspace/scratch for disposable work. Create a [project note](../templates/project.md) or [drawer record](../templates/drawer.md). Keep the original source, measurements, how to recreate the part, useful views and evidence with it. Add [print feedback](../templates/print-feedback.md) when available. Only claim a physical check for a revision that someone actually tried.

Before sharing, inspect the staged paths, photos, embedded author fields and printer settings. Keep sensitive files in a private/ subdirectory. Store downloads in workspace/library/downloads until their terms are known. A Git ignore rule will not hide a previously tracked file.

## Rebuilding a holder

Use a fresh scratch directory. The historical builders save beside themselves and can replace files there. Run from the checkout root with the FreeCAD Flatpak.

```sh
mkdir -p workspace/scratch
job=$(mktemp -d "$PWD/workspace/scratch/holder-XXXXXX")
cp workspace/projects/fileholder/*.py "$job/"
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$job/build_fileholder.py"
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$job/render_views.py"
```

For caliperholder use build_caliperholder.py. For toolholders use build_holders.py. Before rendering check the log for exceptions and verify the expected FCStd and 3MF exist. Inspect the new views, bounds and tool clearances before replacing any earlier result. Each holder has its own assumptions, so adjust its specific builder or edit a copy in CAD.
