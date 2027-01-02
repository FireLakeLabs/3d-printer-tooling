# Choosing tools

Use the fewest steps that preserve what the next revision will need. [Setup instructions](installation.md) cover the tested applications. No specialty add-on is required for a standalone part.

## General 3D printing

| Job | Starting point | Keep |
| --- | --- | --- |
| Reuse a design | [Project directory](../workspace/README.md), [reference library](../workspace/library/README.md) or creator download | Origin, version, permission to share and chosen variant |
| Change a dimension or inspect an assembly | Native CAD, or open a STEP copy in FreeCAD | Editable source, controlling dimensions, assembly order and hardware |
| Make a new part | FreeCAD GUI or FreeCADCmd, as in the [spacer example](../examples/spacer.md) | Short recipe, chosen bodies and exports |
| Prepare a mesh or multi-color project | Inspect the STL or [3MF contents](research/3mf-projects.md) in a slicer | Orientation, materials, part quantities and plate assignments |
| Find steep undersides | [Underside check](../tools/README.md#underside-check) on the exported STL or 3MF | What was found and how it is supported |
| Estimate a print | [Offline slice helper](../tools/README.md) or the intended slicer | Profile, warnings, time and material for each checked plate |
| Revise a print | [Physical feedback](../templates/print-feedback.md), the [measured fits](measured-fits.md) and a focused test | Actual fit, finish and the change to test next |

## Gridfinity

Use one project directory across modes. A tray found online might need only a drawer check. A generated blank may become the base for a traced pocket or custom supports. Keep the simplest inputs that reproduce the chosen result.

| Need | Start here | Keep with the project |
| --- | --- | --- |
| Existing or generic solution | [Local inventory, catalogs and cases](../.agents/skills/gridfinity/references/discovery.md) | Creator, source, rights, dimensions and reason for choosing it |
| Several parts in a drawer | [Local layout arithmetic](../.agents/skills/gridfinity/references/planning.md) or optional Gridfinity Layout Tool MCP | Locations, splits, clearances and quantities |
| Repeated sizes and dividers | [cqgridfinity](../.agents/skills/gridfinity/references/generation.md) | Command, version, STEP for edits or STL for slicing |
| Features outside the regular generator | Upstream Gridfinity Extended with OpenSCAD | Customizer JSON or command and upstream revision |
| Flat silhouette | [Tracefinity](../.agents/skills/gridfinity/references/capture.md), or a measured sketch | Calibration check, corrected profile, depth and clearance |
| Close match | [FreeCAD STEP cuts or slicer modifiers](../.agents/skills/gridfinity/references/adaptation.md) | Unchanged input or source link, steps and modified file |
| Slopes, unusual contacts or multiple resting states | [FreeCAD and Gridfinity Workbench](../.agents/skills/gridfinity/references/design.md) | Native file, references, selected export, views and rationale |
| Check a result | [Geometry and fit](../.agents/skills/gridfinity/references/validation.md), then [offline slicing](../tools/README.md) | Actual bounds, risk, settings, warnings and print feedback |

The [shared helpers](../tools/README.md) estimate a print offline, list steep undersides and convert Snapmaker presets for OrcaSlicer. Holder builders and renderers live with their individual designs. Use the [research survey](research/gridfinity/README.md) to explore alternatives when a job falls outside this set.
