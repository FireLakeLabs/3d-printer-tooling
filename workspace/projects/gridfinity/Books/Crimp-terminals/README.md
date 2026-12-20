# Crimp terminals

White book, 4 cells across × 5 along the spine, 5U. Closed size 186.6 × 219.3 × 49.1 mm. Holds the heat-shrink crimp terminal kit, decanted into three divided bins, one per wire-size colour.

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## Load

Toolhead 1 yellow, 2 white, 3 black, 4 red. All four are used: the book is white and black, and the bins are red, white and yellow.

## Print

| File                       | What it is                              | Filament                   | Time       |
| -------------------------- | --------------------------------------- | -------------------------- | ---------- |
| `1-book-base.3mf`          | back cover, page block, pocket grid     | white 218.3 g, black 0.1 g | 5 h 54 min |
| `2-book-spine-and-lid.3mf` | spine and front cover                   | white 134.2 g, black 6.2 g | 4 h 9 min  |
| `3-bin-red.3mf`            | red terminals, 22–16 AWG, eight bays    | red 96.7 g                 | 3 h 9 min  |
| `4-bin-blue.3mf`           | blue terminals, 16–14 AWG, eight bays   | white 96.7 g               | 3 h 8 min  |
| `5-bin-yellow.3mf`         | yellow terminals, 12–10 AWG, eight bays | yellow 76.6 g              | 2 h 30 min |

Total about 18 h 50 min using yellow 77 g, white 449 g, black 6 g, red 97 g.

The blue terminals' bin prints in white because there is no blue filament loaded. Its first bay is engraved "BLUE BUTT 25" and its end wall "BLUE 16–14 AWG".

Settings: the standard ones in `../README.md`. Prime tower off, brim automatic, supports off.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **220 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 12 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.

## Where the bins go

The bins run the full length of the book. Spine at the left:

```
              head
+--------+--------+------+
|        |        |      |
|  red   |  blue  | yel- |
|        |(white) | low  |
|        |        |      |
+--------+--------+------+
              tail
```

The files print with each bin's long side across the bed. In the book, turn each one so its first bay (the butt connectors) is at the head.

Each bay is engraved with the terminal type and the kit's count. Reading from the head: butt, ring 1 to ring 4 (smallest eye to largest), female, male, fork. Lay the terminals lengthways along the spine.

## Check on the first print

- The bins seat flat and the lid closes on them.
- The 25 butt connectors fit their bays in red and in blue. This is the tightest fill and it is not verified; keep any overflow separate.
- The largest yellow ring terminal goes in under the label shelf. Feed it sleeve first.
- Several terminal types were hidden in the photo, so their bays were sized from the kit's key, not measured.
