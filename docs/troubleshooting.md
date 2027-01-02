# Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python cannot install OCP | Use the [isolated Python 3.14 environment](installation.md). Run its executables explicitly. |
| FreeCAD cannot import the workbench | Verify the version-specific user Mod directory from inside the same FreeCAD runtime. Avoid nesting a second copy of the package folder. Restart an old GUI. |
| FreeCAD exits successfully but nothing changes | Look for “Exception while processing file” and check for fresh files in an empty scratch directory. A failed footprint assertion can still return shell status zero. |
| A STEP box appears half a millimeter too big | Compare tight bounds on the actual solid and the exported mesh. In the divided-bin trial a loose FreeCAD bound included the full pitch. |
| Extended fails on the stock Flatpak | Try the [separate build](installation.md#gridfinity-extended) with Manifold. The tested RC did not accept the older textmetrics switch. |
| Local trace page is unavailable | Check podman ps -a, start the existing container, inspect its logs and wait for /api/version to respond. Keep the loopback binding. Verify corners and paper dimensions before accepting a trace. |
| Slicer says the plate is empty | Check units, actual bounds and placement. Arrange plain exports. Preserve prearranged projects. Inspect result.json and slicer.log in the printed diagnostics directory. |
| Plate succeeds but bed settings or warnings differ | Read the bed and commands in the helper output. Pass `--bed` with the installed surface if they are wrong. Check exclusions and placement manually. |
| A successful slice still gives a poor fit | Compare the print to the specific pose and reference dimensions. Test neighboring objects, removal and any spring or latch motion. Record the failure against the revision. |
| OrcaSlicer rejects Snapmaker Orca's printer settings | Its U1 start G-code uses names OrcaSlicer does not have. Keep OrcaSlicer's own U1 printer and use the [converted presets](../tools/README.md#snapmaker-presets-in-orcaslicer). |
| Snapmaker rejects a newer 3MF with code -24 | Prefer a matching slicer. For an estimate on a known project see the [compatibility option](../tools/README.md). |
