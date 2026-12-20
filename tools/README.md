# Shared workshop tools

## Offline slice estimate

Use [slice-check.py](slice-check.py) with an unsliced STL or 3MF from any project. The [spacer example](../examples/spacer.md) shows the general workflow.

For a Snapmaker U1 with the Snapmaker Orca Flatpak, try this known input from the repository root.

```sh
python3 tools/slice-check.py workspace/projects/gridfinity/toolholders/knife_holder_1x1.3mf
```

The helper resolves inherited system presets for the selected printer and its default process and filaments. It disables networking, preserves orientation and checks **plate 1 only**. Plain STL and geometry-only 3MF need arranging. Projects with Metadata/model_settings.config keep their placement. It leaves the staged input, resolved settings, result.json, slicer.log and G-code in an ignored scratch directory for inspection. Machine defaults can override project settings. Do not use this as a production profile or a check of every plate, material or color. Inspect the actual settings and preview in the slicer. Use manual checks for other slicers.

An empty plate error can mean a part at the CAD origin needs centering. Check actual dimensions and printer selection before moving parts. Do not automatically rearrange a pre-positioned kit. The tested Snapmaker build can emit calc_exclude_triangles even on successful slices. Review the build area, plate warnings and output. Read the G-code estimate rather than the CPU slicing duration. Stop at review, with no printer connection or job submission.

Look for the actual bed in the G-code. In testing, the U1 profile defaulted to Textured PEI yet the command line selected Cool Plate and issued M140 S35 and M190 S35. Treat the output as an estimate only. Choose the installed surface explicitly and re-slice in the application before printing.

For error -24 on a trusted, newer project, try a matching slicer or explicitly pass --allow-newer-file to the helper for a provisional estimate. This permits unsupported settings. Check colors, temperatures and placement in the original project. The Wago base includes two other plates and the helper reports only the first.
