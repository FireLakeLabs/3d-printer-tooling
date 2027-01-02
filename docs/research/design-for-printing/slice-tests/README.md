# What the slicers do with thin and one-layer features

2 January 2027 · Offline slices only. Nothing was printed.

The [OrcaSlicer note](../notes/orcaslicer.md) inferred several clashes from code. One coupon was sliced in Snapmaker Orca 2.4.2 and OrcaSlicer 2.5.5 with nine settings variants each, all 18 on Cool Plate. Both used Snapmaker Orca's U1 0.20 mm Standard preset: Classic walls, thin-wall detection off, 0.42 mm outer line, 0.25 mm first layer. The results describe toolpaths, not prints.

## Results

Both slicers agreed unless noted.

| Question | Result |
| --- | --- |
| Do thin fins on a wall survive the preset? | Fins of 0.2 to **0.4 mm vanish**. 0.45 mm and wider are present |
| Do free-standing walls? | 0.2 to 0.35 mm vanish. 0.4 mm and wider are present |
| Do the thin ones that survive get the right amount of plastic? | **Not with Classic.** Walls of 0.40, 0.45, 0.50 and 0.60 mm become two overlapping lines with 1.59, 1.42, 1.28 and 1.20 times the drawn volume. Expect them to print wide. 0.85 mm gives two distinct lines |
| With Arachne, or Classic with thin-wall detection? | Every width from 0.2 mm is present, as a single line below 0.85 mm. Volume is close to drawn from 0.3 mm up |
| Does a modelled stepped counterbore (R3.5) slice as intended at 0.2 mm? | Yes. Bridges on both steps and the full 4.5 mm opening on every layer |
| Does the slicer's counterbore option spoil those steps? | Mostly not. Snapmaker Orca narrowed one layer from 4.5 to 4.2 mm, and OrcaSlicer's sacrificial option narrowed two to 4.4 mm. Inspect the preview if both are used |
| Do one-layer tricks survive other layer heights? | At 0.28 mm the sacrificial layer and the first step are **lost**. At 0.12 mm the second step covers two layers |
| With tree supports on, does a modelled counterbore stay clear? | **No, in either slicer.** Every bore received support. Setting Max bridge length to 10 mm did not prevent it. Block supports there |

Four one-off checks used the same tools and are not in the scripts:

- **OrcaSlicer's own U1 0.20 mm Standard profile**, taken from the v2.5.5 source, also has a 0.25 mm first layer but uses Arachne. With it every fin from 0.2 mm is present.
- **Bed-facing holes.** The sixteen 6.0 mm magnet holes in the [tape measure bin](../../../../workspace/projects/gridfinity/tapemeasure/PROJECT.md) slice to about 6.3 mm on the first layer and 6.0 mm above it, because of the preset's 0.15 mm elephant foot compensation.
- **Supports in magnet holes.** A block with four 6 × 2 mm bed-facing holes was sliced with tree supports on. Snapmaker Orca put support in the holes. OrcaSlicer 2.5.5 left them clear, because its default leaves short bridges alone.
- **Steep undersides.** The hood in the [flush cutter holder](../../../../workspace/projects/gridfinity/toolholders/PROJECT.md) leans 58° from vertical over about 540 mm². Snapmaker Orca gave no warning and did not label any of it as overhang or bridge. A clean slice is not evidence that an underside will print.

## Limits

One coupon, one bore size (9 mm with a 4.5 mm hole), one preset and only the automatic tree style. Open diameters assume a 0.42 mm line. Nothing here shows surface quality, sag or grip.

## Repeat it

From the repository root:

```sh
mkdir -p workspace/scratch/design-rules-slices
flatpak run --env=OUT=$PWD/workspace/scratch/design-rules-slices --filesystem=$PWD --command=FreeCADCmd org.freecad.FreeCAD $PWD/docs/research/design-for-printing/slice-tests/build.py
python3 docs/research/design-for-printing/slice-tests/run.py sm
python3 docs/research/design-for-printing/slice-tests/run.py oo
python3 docs/research/design-for-printing/slice-tests/analyse.py
```

run.py replaces the start G-code for OrcaSlicer, which rejects Snapmaker's. Its G-code is for analysis only and must never be printed. Both scripts stop with an error if a variant fails or is missing.
