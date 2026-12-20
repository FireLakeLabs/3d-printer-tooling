# Solder seals

Yellow book, 4 cells across × 5 along the spine, 6U. Closed size 186.6 × 219.3 × 56.1 mm. Holds the 350-piece solder-seal connector kit, decanted into four bins with five engraved bays.

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## Load

Toolhead 1 yellow, 2 white, 3 black, 4 red. All four are used: the book is yellow, white and black, and the bins are white, red and yellow.

## Print

| File                              | What it is                                     | Filament                                  | Time       |
| --------------------------------- | ---------------------------------------------- | ----------------------------------------- | ---------- |
| `1-book-base.3mf`                 | back cover, page block, pocket grid            | yellow 96.6 g, white 135.9 g, black 0.1 g | 6 h 15 min |
| `2-book-spine-and-lid.3mf`        | spine and front cover                          | yellow 115.0 g, white 23.6 g, black 5.7 g | 4 h 10 min |
| `3-bins-white-green-and-blue.3mf` | two bins on one plate: white + green, and blue | white 136.8 g                             | 4 h 9 min  |
| `4-bin-red.3mf`                   | bin for the red connectors                     | red 34.5 g                                | 1 h 7 min  |
| `5-bin-yellow.3mf`                | bin for the yellow connectors                  | yellow 42.7 g                             | 1 h 20 min |

Total about 17 h 2 min using yellow 254 g, white 296 g, black 6 g, red 34 g.

The white, green and blue connectors' bins print in white because those are the filaments loaded. Each bay is engraved with its colour and wire range.

Settings: the standard ones in `../README.md`. Prime tower off, brim automatic, supports off. The base comes within 14.1 mm of the front bed edge. The spine and lid come within 10.4 mm of the left edge.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **220 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 12 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.

## Where the bins go

Spine at the left:

```
              head
+--------+-----------------+
| WHITE  |      GREEN      |
| 26–24  |      18–16      |
+--------+--------+--------+
|                 |  RED   |
|      BLUE       | 22–18  |
|      16–14      +--------+
|                 | YELLOW |
|                 | 12–10  |
+-----------------+--------+
              tail
```

- White and green share one long bin across the head, with a divider between them.
- Blue is the tall bin on the spine side. Red and yellow are the two bins on the fore-edge side, red nearer the head.

## How many fit

Estimates for a loose pour, leaving a few millimetres under the lid:

| Bay    | Kit has | Bay holds about |
| ------ | ------- | --------------- |
| White  | 70      | 175–210         |
| Green  | 70      | 164–197         |
| Blue   | 80      | 126–151         |
| Red    | 100     | 140–168         |
| Yellow | 30      | 48–58           |

Blue and yellow use your caliper readings (6.5 mm and 7.8 mm across). The other sizes were measured from the photo.

## Check on the first print

- The bins seat flat and the lid closes on them.
- The whole kit pours in and the lid still closes. Red has the least room to spare.
- The engraved labels read clearly.
