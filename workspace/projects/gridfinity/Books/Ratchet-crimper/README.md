# Ratchet crimper

Red Book box, 4 cells across × 6 along the spine, 6U. Closed size 186.6 × 261.3 × 56.1 mm. Holds the Klein 3005CR in a shaped holder beside three boxes with blank label tabs.

Read [the shared directions](../README.md) first for slicer settings and assembly.

## This book only just fits the bed

The covers are 261.3 mm long. The sliced shell plates have **4.6 mm** at both the front and back of the 270 mm bed.

- Turn the prime tower and supports off for all four plates.
- Print the shell and holder with **brim off and skirt off** (skirt loops 0). Use automatic brim for the three boxes.
- Open each 3MF as its own project. Keep the shell and holder at their saved positions. Do not rotate or auto-arrange the holder. It has **8.5 mm** to the nearest edge with brim and skirt off.

## Load

Toolhead 2 white, 3 black, 4 red. Toolhead 1 yellow can stay empty.

## Print

| File | Plate | What it is | Filament and toolhead | Time |
| --- | ---: | --- | --- | ---: |
| `1-book-base.3mf` | 1 | Back cover, page block and pocket grid | T2 white 134.17 g, T3 black 0.09 g, T4 red 117.12 g | 6:04:01 |
| `2-book-spine-and-lid.3mf` | 2 | Spine and front cover | T2 white 34.05 g, T3 black 4.45 g, T4 red 133.49 g | 4:53:52 |
| `3-boxes-label.3mf` | 3 | Three identical 2 × 2 boxes | T2 white 133.54 g | 3:31:23 |
| `4-holder-crimper.3mf` | 4 | Raised 2 × 6 crimper holder | T2 white 181.85 g | 4:56:49 |

Total about 19 h 26 min using white 483.61 g, black 4.54 g and red 250.61 g of PLA. Confirm the shell's first-layer order in the slicer. The base uses white → black → red. The spine and lid use black → white → red.

**The holder file is a personal-use copy under the MakerWorld Exclusive License. Do not share it.**

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **262 mm**. The pin holes are **2.00 mm**. Feed the pins from the head until they wedge and trim them flush.
- Fourteen round **6 × 3 mm magnets**, two per pair along the opening edge. The holes are 6.00 mm across and 3.00 mm deep. Check that each pair attracts before pressing in the second magnet.

## Where things go

Spine at the left, head at the top. The three boxes are interchangeable.

```
            head
+----------------+---------+
|                |  Box 3  |
|                |         |
|                +---------+
|    Crimper     |  Box 2  |
|     holder     |         |
|                +---------+
|                |  Box 1  |
|                |         |
+----------------+---------+
            tail
```

- Seat the holder in the two spine-side columns, all six rows.
- Seat one box in each 2 × 2 space to its right, with each label tab toward the head. The blank tabs take 12 mm label tape.

## Check on the first print

- The shell plates and the holder stay adhered at both ends. The cover lettering and inlays print clearly.
- The magnets seat flush and attract in pairs. Both hinge pins feed and the lid swings freely.
- The empty holder and boxes seat flat and the lid closes freely. The exported meshes give 0.50 mm of clearance above their rims and 1.49 mm above the bare label tabs.
- Confirm the crimper drops in and lifts out, then check the lid over the tool, labelled boxes and contents. Physical seating, loaded closure and upright retention are untested. Keep the loaded book flat until it passes the retention check.
