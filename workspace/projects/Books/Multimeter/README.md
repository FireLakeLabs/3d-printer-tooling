# Multimeter

Black book with a red title and no subtitle, 4 × 5 cells, 9U. Closed size 186.6 × 219.3 × 77.1 mm. Holds the MM600 meter in a plain open bin beside two plain boxes. None of the bins has a label.

This replaces the earlier red 5 × 5 Multimeter book. It is 42 mm narrower.

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## Load

**This book uses the loading that is on the printer now, not the one in `../README.md`:**

| Toolhead | Filament |
| -------- | -------- |
| 1        | black    |
| 2        | red      |
| 3        | white    |
| 4        | yellow   |

The files only name a toolhead for each part; the slicer shows whatever colour its own slot has. With the slots as above, the preview shows the book in its real colours. Yellow is only used on the lid, for the body of the meter in the cover picture.

## Print

This book takes three plates for the shell, because the spine is too wide to share a plate with the lid.

| File               | What it is                          | Filament                                          | Time       |
| ------------------ | ----------------------------------- | ------------------------------------------------- | ---------- |
| `1-book-base.3mf`  | back cover, page block, pocket grid | white 178.9 g, black 96.6 g                       | 7 h 17 min |
| `2-book-spine.3mf` | spine                               | white 0.4 g, black 40.7 g, red 1.5 g              | 1 h 12 min |
| `3-book-lid.3mf`   | front cover                         | yellow 2.4 g, white 17.2 g, black 92.8 g, red 1.2 g | 3 h 17 min |
| `4-bin-meter.3mf`  | open bin for the meter, 2.5 × 5     | white 155.6 g                                     | 4 h 20 min |
| `5-box-a.3mf`      | plain box, 1.5 × 2                  | white 53.4 g                                      | 1 h 24 min |
| `6-box-b.3mf`      | plain box, 1.5 × 3                  | white 74.1 g                                      | 2 h 1 min  |

Total about 19 h 32 min using white 480 g, black 230 g, red 3 g and yellow 2 g.

Settings: the standard ones in `../README.md`. Prime tower off, brim automatic, supports off. All six plates use the standard 15 % infill; nothing carries its own setting.

The base plate is the tightest on the bed in this book: 14.1 mm to the front edge with its brim.

First-layer colour order, to confirm in the slicer: base white then black; spine red, white, black; lid red, white, yellow, black.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **220 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 12 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.

## Where things go

Spine at the left:

```
          head
+---------+-----+
|         |     |
|         |  A  |
|  meter  |     |
|         +-----+
|         |     |
|         |  B  |
|         |     |
+---------+-----+
          tail
```

- The meter lies on its back with the boot on and the stand folded, display up. The bin opens 100.9 × 205.9 mm, so the meter has 5.5 mm each side and 27.6 mm of spare length; lift it out by the end with the gap.
- Box A opens 58.9 × 79.9 mm and box B 58.9 × 121.9 mm. Both are 60.4 mm deep.
- The lead box is narrower than in the old book (58.9 mm against 100.9 mm), so tie the leads into a long, thin bundle.

## Check on the first print

- The meter is loose in its bin by design: 7.6 mm between its top and the closed lid, and it can slide. Check you are happy with that when the book stands on a shelf.
- The leads and thermocouple fit box B and the adapters fit box A. Neither was measured against the new, narrower boxes.
- The bins seat flush on the half-cell pocket grid and lift out with their neighbours in place.
- The cover picture has a thin black line between each colour and the white outline; the app cannot put two inlay colours closer than 0.6 mm. Check the red and yellow read well against the black.
