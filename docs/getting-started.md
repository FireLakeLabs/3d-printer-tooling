# First project

Open the checkout as the working directory and browse the [project directory](../workspace/README.md). [AGENTS.md](../AGENTS.md) links the [3D printing skill](../.agents/skills/3d-printing/SKILL.md) and the [Gridfinity specialty](../.agents/skills/gridfinity/SKILL.md). Claude Code uses its [Markdown import convention](https://code.claude.com/docs/en/memory). You can also follow the steps directly.

1. [Choose tools](toolchain.md) for this job. Start with the applications already installed. The [setup notes](installation.md) cover the tested workstation.
2. If SETTINGS.local.md is absent, copy [SETTINGS.example.md](../SETTINGS.example.md) to that name at the root. Add machine defaults and private preferences. Leave part dimensions with the project.
3. Describe the purpose, known dimensions, visible faces and parts that mate or move. For a revision include the last problem and what should stay the same.

> I have a pair of printed halves and a hinge pin. The pin binds halfway through. Compare the CAD and exported mesh, then propose a small test before reprinting the assembly.

> I need a spacer 12 mm across and 3 mm thick with a 4.5 mm through-hole. Save a STEP and an STL and check the mesh.

[Try the spacer](../examples/spacer.md) or explore [a Gridfinity bin and drawer](../examples/gridfinity.md).

## Save enough to repeat the job

Start with a folder under workspace/projects and a [project note](../templates/project.md). Use a distinct name for a standalone part or place it in an existing collection. Keep the useful sources, measurements, selected exports, quantities and a short recipe together. Update the [directory](../workspace/README.md) and record [print feedback](../templates/print-feedback.md) against the actual revision.

For a Gridfinity job, work in workspace/projects/gridfinity. Use the [drawer record](../templates/drawer.md) for a layout. Keep temporary exports in workspace/scratch.

Before sharing, inspect the staged paths, photos, embedded author fields and printer settings. Keep sensitive files in a private/ subdirectory. Store downloads in workspace/library/downloads until their terms are known. A Git ignore rule will not hide a previously tracked file.

## Rebuilding a holder

Use a fresh scratch directory. The historical builders save beside themselves and can replace files there. Run from the checkout root with the FreeCAD Flatpak.

```sh
mkdir -p workspace/scratch
job=$(mktemp -d "$PWD/workspace/scratch/holder-XXXXXX")
cp workspace/projects/gridfinity/fileholder/*.py "$job/"
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$job/build_fileholder.py"
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$job/render_views.py"
```

For caliperholder use build_caliperholder.py. For toolholders use build_holders.py. Before rendering check the log for exceptions and verify the expected FCStd and 3MF exist. Inspect the new views, bounds and tool clearances before replacing any earlier result. Each holder has its own assumptions, so adjust its specific builder or edit a copy in CAD.
