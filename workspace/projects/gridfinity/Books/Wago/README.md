# Wago lever-nuts

Yellow book, 4 × 4 cells, 6U. Closed size 186.6 × 177.3 × 56.1 mm. Holds two refill bins: 221-612 (2-way) and 221-413 (3-way).

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## Load

Toolhead 1 yellow, 2 white, 3 black. Red is not used.

## Print

| File                       | What it is                          | Filament                                  | Time       |
| -------------------------- | ----------------------------------- | ----------------------------------------- | ---------- |
| `1-book-base.3mf`          | back cover, page block, pocket grid | yellow 82.0 g, white 102.8 g, black 0.1 g | 4 h 36 min |
| `2-book-spine-and-lid.3mf` | spine and front cover               | yellow 98.5 g, white 14.8 g, black 3.5 g  | 3 h 22 min |
| `3-bin-221-612.3mf`        | bin engraved "221-612 2-WAY"        | white 89.1 g                              | 2 h 47 min |
| `4-bin-221-413.3mf`        | bin engraved "221-413 3-WAY"        | white 89.1 g                              | 2 h 46 min |

Total about 13 h 31 min using yellow 180 g, white 296 g, black 4 g.

Settings: the standard ones in `../README.md`. Prime tower off, brim automatic, supports off.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **178 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 10 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.

## Where the bins go

Each bin is 4 cells wide and 2 deep, so the two fill the book. Spine at the left:

```
        head
+--------------------+
|      221-612       |
+--------------------+
|      221-413       |
+--------------------+
        tail
```

They are the same size, so they can swap places.

## Check on the first print

- The bins seat flat in the pocket grid and the lid closes on them.
- The lid still closes with 50 connectors poured into each bin. The estimate is 60 to 72 of the 221-612 and 70 to 84 of the 221-413 per bin.
- The engraved labels read clearly in white.
