# Shared workshop tools

Python scripts with no extra packages. Run them from the repository root. None of them contacts a printer.

| Tool | Answers |
| --- | --- |
| [underside-check.py](underside-check.py) | Which faces are too steep to print without help? |
| [slice-check.py](slice-check.py) | Does it slice, with which settings, and how long does it take? |
| [port-snapmaker-profiles.py](port-snapmaker-profiles.py) | How do I use Snapmaker's presets in OrcaSlicer? |

[meshes.py](meshes.py) reads STL and 3MF files for the first two.

## Underside check

```sh
python3 tools/underside-check.py workspace/projects/gridfinity/toolholders/cutters_holder_3x2.3mf
```

It lists undersides steeper than 45° from vertical, grouped with their slope, height, area and extent. On this holder it finds the 58° hood that the slicer says nothing about. Flat undersides are listed separately, because they have to bridge or be supported. Use `--angle` and `--area` to change the limits.

- Parts are read as placed in the file, so export in the print orientation first.
- The lowest 0.3 mm of each object counts as resting on the bed.
- Modifiers and negative volumes in a slicer project are skipped.
- Overlapping bodies are not merged, so a face buried inside another body is still listed.
- It does not judge bridge length or whether support can be removed. Look at each group it lists.

## Offline slice estimate

Use it with an unsliced STL or 3MF from any project. The [spacer example](../examples/spacer.md) shows the general workflow. For a Snapmaker U1 with the Snapmaker Orca Flatpak, try this known input.

```sh
python3 tools/slice-check.py workspace/projects/gridfinity/toolholders/knife_holder_1x1.3mf
```

The helper uses the selected printer with its default process and filaments, without networking. It keeps the part's orientation and checks **one plate**, then lists the plates it did not check. Choose another with `--plate 2`.

The report covers:

- Settings read back from the G-code: wall type, layer heights, supports, brim, compensation, bed and temperatures.
- Drawn height against sliced height.
- Feature types in the toolpaths. Snapmaker Orca may not label a steep overhang.
- Settings that the file applies to single objects.

**A clean slice is not an inspection.** Look at the preview in the slicer before calling a part checked. Do not use this as a production profile or a check of every material or colour. Machine defaults can override project settings.

The bed comes from the printer preset, which is Textured PEI for the U1. Pass `--bed "High Temp Plate"` for a smooth PEI plate. `--help` lists the other names. Without that option the command line chose Cool Plate and a 35 °C bed in earlier tests, so the helper now always sets it and warns if the G-code disagrees.

Plain STL and geometry-only 3MF need arranging. Projects with Metadata/model_settings.config keep their placement. The staged input, resolved settings, result.json, slicer.log and G-code stay in an ignored scratch directory for inspection. Use manual checks for other slicers.

An empty plate error can mean a part at the CAD origin needs centering. Check actual dimensions and printer selection before moving parts. Do not automatically rearrange a pre-positioned kit. The tested Snapmaker build can emit calc_exclude_triangles even on successful slices. Review the build area, plate warnings and output. Read the G-code estimate rather than the CPU slicing duration. Stop at review, with no printer connection or job submission.

For error -24 on a trusted, newer project, try a matching slicer or explicitly pass --allow-newer-file to the helper for a provisional estimate. This permits unsupported settings. Check colors, temperatures and placement in the original project.

## Snapmaker presets in OrcaSlicer

```sh
python3 tools/port-snapmaker-profiles.py            # write to workspace/scratch for review
python3 tools/port-snapmaker-profiles.py --install  # also add to OrcaSlicer, which must be closed
```

It converts the U1 process presets and the PLA and PETG filament presets from the installed Snapmaker Orca Flatpak. They appear in OrcaSlicer with names starting **SM**, such as "SM 0.20mm Standard" and "SM PLA Matte", beside OrcaSlicer's own. Use `--materials PLA,PETG,TPU` for more filaments. Run it again with `--install --replace` after a Snapmaker Orca update. That overwrites any edits saved under the same names.

Keep OrcaSlicer's own **Snapmaker U1** printer. Snapmaker Orca's start G-code uses names that OrcaSlicer rejects, and OrcaSlicer's printer preset has its own.

What carries over, compared on 2 January 2027 with Snapmaker Orca 2.4.2 and OrcaSlicer 2.5.5:

- All eight 0.4 mm process presets slice one test part in both. Layer counts match, wall plastic agrees within 0.1%, and the total within 0.3% where neither adds a brim.
- All 25 filament presets keep their values, and all 33 presets load in the OrcaSlicer window.
- OrcaSlicer added a brim to the test part in PETG where Snapmaker Orca did not, about 5% more plastic. Set the brim type by hand if it matters.
- These have no equivalent and are dropped: the speed for fully unsupported overhangs, the internal bridge support thickness, the smoothing coefficient, chamber temperatures and scarf seam settings stored in a filament.
- The first layer of a raft or support may be a different size.

Only standard nozzles and single-colour slices were compared. High-flow values are included but unchecked. No converted preset has been printed. Snapmaker's presets stay under its own licence, so the converted copies are not kept in this repository.
