# Wood screws

Yellow book, 3 cells across × 5 along the spine, 6U. Closed size 144.6 × 219.3 × 56.1 mm. Holds the wood screw assortment, decanted into two trays of four bays each, plus a small pad for the key and the driver bit.

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## Load

Toolhead 1 yellow, 2 white, 3 black. Red is not used.

## Print

| File                       | What it is                           | Filament                                  | Time       |
| -------------------------- | ------------------------------------ | ----------------------------------------- | ---------- |
| `1-book-base.3mf`          | back cover, page block, pocket grid  | yellow 74.8 g, white 117.3 g, black 0.1 g | 5 h 13 min |
| `2-book-spine-and-lid.3mf` | spine and front cover                | yellow 96.0 g, white 18.4 g, black 4.4 g  | 3 h 31 min |
| `3-tray-left.3mf`          | left tray, bays L1 to L4             | white 90.4 g                              | 2 h 48 min |
| `4-tray-right.3mf`         | right tray, bays R1 to R4            | white 90.3 g                              | 2 h 47 min |
| `5-key-and-bit-pad.3mf`    | lift-out pad for the key and the bit | white 9.0 g                               | 17 min     |

Total about 14 h 35 min using yellow 171 g, white 325 g, black 4 g.

Settings: the standard ones in `../README.md`. Prime tower off, brim automatic, supports off. The pad prints flat side down.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **220 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 12 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.

## Where things go

Spine at the left:

```
          head
+-----------+-----------+
| L1 (pad)  |    R1     |
+-----------+-----------+
|    L2     |    R2     |
+-----------+-----------+
|    L3     |    R3     |
+-----------+-----------+
|    L4     |    R4     |
+-----------+-----------+
          tail
```

The files print with each tray's long side across the bed. In the book, turn each one so bay 1 is at the head.

- Bay L1 is engraved "KEY / BIT". Drop the pad into it with its long edge across the book.
- The other bays are engraved L2 to L4 and R1 to R4, matching the compartments of the original box, because the screw sizes have not been measured yet. Lay the screws across the tray.

## Check on the first print

- The trays seat flat and the lid closes on them.
- The longest screw (about 49 mm, from the L1/L2 corner of the original box) goes into its bay. It is close: lower it in at an angle if it will not drop straight in.
- The pad is a first try. Only about 24 mm of the driver bit showed in the photo, so check the bit and the key fit their recesses before relying on it. Nothing grips them, so they can fall out of the recesses when the book stands upright.
