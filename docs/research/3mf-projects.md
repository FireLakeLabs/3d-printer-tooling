# What is in a 3MF?

Workshop observations, 20 December 2026. These checks describe files in this collection and Snapmaker Orca 2.4.2. Other exporters can organize their archives differently.

## One file can represent several print jobs

The [knife holder](../../workspace/projects/gridfinity/toolholders/knife_holder_1x1.3mf) came from FreeCAD. Its geometry needed centering on the slicer bed. The [Wago base](../../workspace/projects/gridfinity/Books/Wago/1-book-base.3mf) already had three plates. Its second and third plates contain the lid, spine and bins that are also available as separate files. Printing every plate and then the separate files would duplicate parts.

For a quick inventory, open a copy in the slicer and compare the list of plates with the intended parts and counts. In these Orca projects a ZIP viewer also shows `Metadata/model_settings.config`. Its plate entries associate object IDs with instances. Count instances by plate, including repeated objects. Compare with the assembly instructions before arranging the bed.

## Read what the slicer selected

The [spacer](../../examples/spacer.md) used Cool Plate at 35 °C in the command-line estimate. The Wago base, opened with newer-file compatibility enabled, used Textured PEI at 65 °C on the same machine. This makes a printer preset alone insufficient evidence of the selected surface.

The [helper](../../tools/README.md) reports the bed and estimates from generated G-code, warns about multiple plates and deliberately checks only plate 1. Check each production plate in the intended slicer. Inspect author, source path, network settings and thumbnails before publishing project archives.
