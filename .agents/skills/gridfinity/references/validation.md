# Check what was produced

- Generated. Require a new nonempty output at the requested location. Confirm that the slicer sees the intended parts and metric scale. Generating a link alone does not make a file.
- Geometry. Check validity and expected solid count, manufactured bounds, mesh manifoldness and self-intersections. Inspect walls, bridges and orientation. Reopen the exported file independently when practical. Investigate diagnostics even on successful exits.
- Fit evaluated. Check actual contact, positive-volume intersections, tipping, grip, unintentional sliding and the loaded assembly height. Test all intended poses, stop positions and release motion in the drawer. Label estimated dimensions. If a few tenths determine success, report the sensitivity.
- Slice checked. Record slicer version, settings, plate numbers, warnings, time and material. Read the [slicing note](../../../../tools/README.md).
- Physically checked. State who tried which version, how it was loaded, what moved during normal use and which dimensions changed. Use [feedback](../../../../templates/print-feedback.md). Do not transfer a result between revisions.

For FreeCAD, check each reference against the holder using holder.common(reference).Volume. A near-zero result at rest does not prove restraint or a clear removal path. Show loaded and empty states, side, front, top, isometric and necessary sections. State what is still unverified.
