# Workshop trials

Run on 20 December 2026 on one Fedora workstation. These are repeatable task descriptions and observed results. No physical prints or cross-machine compatibility tests were part of this run. See [versions and setup](../../docs/installation.md).

## General printing

Run the [spacer example](../../examples/spacer.md) in a fresh directory. The reopened STEP had one valid solid and a volume of 291.58 mm³. The exported mesh passed solid, manifold and self-intersection checks. The shared helper estimated 0.33 g and 2m 25s. It flagged the Cool Plate selection. The moved helper also processed both the knife geometry and the prearranged Wago bin, with the same material estimates as below.

## Gridfinity discovery and planning

- Fetch [ostat's small metric socket holder](https://github.com/ostat/gridfinity_extended_openscad/blob/94d5a3e2d39e0b90894c042a255fc487cfcc9197/Renders/socket_holder_metric_small.stl) with the Extended checkout. Snapmaker Orca --info reported one manifold part, 5,976 facets, 83.5 × 41.5 × 24.75 mm. The upstream mesh stays local.
- Inspect an existing download. The [library](../../workspace/library/README.md) Clockwise 8-inch STL had 80,412 facets, one manifold part and bounds of 335.5 × 125.5 × 31.8 mm according to Snapmaker Orca. Reject it for the six-cell caliper row. This used an existing download. The earlier [browser survey](../../docs/research/gridfinity/notes/web-tools.md) separately tested acquisition.
- Use a fresh agent with the workshop instructions. Ask it to fit a two-compartment 2 × 3 × 4U bin into a 275 × 142 mm drawer with 65 mm above the grid and a 200 mm bed. It produced the [example](../../examples/gridfinity.md) and review views. Two 126 mm panels form a 252 × 126 mm grid. Margins are 11.5 mm left and right, 8 mm front and rear. The panels have a butt joint and may need spacers.
- Public planning endpoint probes used generic drawer_fit and design_bin requests. Local planning and generation remain usable without that service.

## Generate and adapt

1. Follow the [example commands](../../examples/gridfinity.md). Reopen the two STEP files in CadQuery. Each held one valid solid. VTK found no boundary or nonmanifold edges in either STL. The bin measured 83.5 × 125.5 × 31.8 mm. Centred at X = −21 mm relative to the left panel, the bin showed zero common volume with the panel at lifts of 0, 1, 3 and 5 mm. These samples leave continuous motion and actual contents unverified.
2. Run gridfinitybox for widths 1, 2 and 3 with depth 1, height 3 and -n in a shell loop. All three STLs exported. The separate OpenSCAD Extended default cup rendered through Manifold with 3,576 facets and status NoError.
3. Read the divided STEP with FreeCAD Part.read. Cut a radius 10 mm cylinder into the front rim, axis +Y, length 13 mm, centred in X and starting 4 mm before the front and 1 mm below the top. Re-export and reopen. One valid solid remained with about 291.5 mm³ removed. This tests exchange and editing. Check stacking separately after a rim cut.
4. Save a SimpleStorageBin through [Gridfinity Workbench](../../.agents/skills/gridfinity/references/design.md), close and reopen. Change the default 2 × 2 to 3 × 2 and height to 4U, then recompute. One valid solid measured 125.5 × 83.5 × 32 mm.

## Capture and fitted parts

- Send Tracefinity's shadowed-pliers.jpg fixture through the [local API](../../.agents/skills/gridfinity/references/capture.md). Four detected corners, assumed A4 paper and ISNet yielded one polygon and a 10,996-facet single manifold STL measuring 83.5 × 83.5 × 32.4 mm. This exercises the pipeline. An independent length check is still needed for dimensionally accurate tracing.
- [Rebuild](../../docs/getting-started.md#rebuilding-a-holder) the file, caliper and everyday tool projects in scratch. Seven holder meshes passed the builders' solid checks with no reported self-intersection. All reported zero interference at rest with the modeled references. Sixteen review images were rendered. See [the height exception and cutter revision](../../workspace/projects/gridfinity/toolholders/PROJECT.md).
- Change FILE_ANGLE from 35.5° to 35.45° on a scratch copy. A 3 mm end reached 94.74 mm, tip Y 125.42 mm. At 35.2° the footprint assertion correctly stopped export at Y 125.79 mm, past the 125.5 mm limit. Check logs even on exit code zero.

## Offline slices

[Slice helper](../../tools/README.md), Snapmaker Orca 2.4.2, U1 0.4 mm, 0.20 mm Standard, Generic PLA. Plate 1 only. Figures are from the G-code. The 200 mm bed in the layout exercise was a design constraint. These estimates use the U1.

| Part | Grams | Estimated time |
| --- | ---: | ---: |
| 1 × 1 × 3U bin | 10.01 | 23m 06s |
| 2 × 3 baseplate | 7.90 | 15m 06s |
| Divided example | 52.15 | 1h 25m 27s |
| Knife | 17.23 | 40m 14s |
| Cutters | 79.08 | 2h 11m 40s |
| Caliper | 78.94 | 2h 14m 01s |
| Files | 105.20 | 3h 04m 28s |
| Wago 221-612 bin | 89.07 | 2h 46m 35s |
| Wago base, newer-file option | 183.61 | 4h 32m 37s |

**Review before printing.** Successful plate reports had empty warnings, but the slicer logged calc_exclude_triangles even during mesh inspection. Check bed exclusions manually. The divided bin selected Cool Plate at 35 °C despite a Textured PEI preset default. The Wago base initially failed with -24. With the explicit newer-file option it selected Textured PEI at 65 °C. The helper reports the difference and multiple plates where detected. Recheck the actual build surface, material, tool assignments and every intended plate in the slicer.
