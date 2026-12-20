# Riveting

Black book, 4 cells across × 6 along the spine, 7U. Closed size 186.6 × 261.3 × 63.1 mm. Holds the riveter in a shaped pocket, a four-bay bin for the rivets, and a holder for the four drill bits.

Read `../README.md` first for the slicer settings and assembly that are the same for every book.

## This book only just fits the bed

The covers are 261.3 mm long. After slicing, both shell plates have **4.6 mm** of space at the front and back of the 270 mm bed.

- **Brim off and skirt off** (skirt loops 0), as well as the prime tower off.
- **Do not move the parts.** The files place them in the exact centre of the printable area. If the slicer moves them anyway, centre the plate front to back again.

Print the riveter insert with brim and skirt off too. It has 9.5 mm to spare at each end with those settings. Automatic brim brings it within 1.5 mm of both edges.

## Load

Toolhead 2 white, 3 black. Yellow and red are not used.

## Print

| File                       | What it is                          | Filament                     | Time       |
| -------------------------- | ----------------------------------- | ---------------------------- | ---------- |
| `1-book-base.3mf`          | back cover, page block, pocket grid | white 171.3 g, black 111.6 g | 7 h 29 min |
| `2-book-spine-and-lid.3mf` | spine and front cover               | white 34.1 g, black 142.6 g  | 4 h 58 min |
| `3-insert-riveter.3mf`     | shaped pocket for the riveter       | white 240.4 g                | 6 h 29 min |
| `4-bin-rivets.3mf`         | four bays for the rivets            | white 56.5 g                 | 1 h 47 min |
| `5-holder-drills.3mf`      | grooves for the four drill bits     | white 64.0 g                 | 1 h 44 min |

Total about 22 h 26 min using white 566 g, black 254 g.

**One thing to check:** the riveter insert is a big solid block, so its file carries its own lighter infill, **7 % rectilinear**. After opening it, click the object and look at its own settings. If the slicer dropped it, set it by hand.

## Hardware

- Two hinge pins of 1.75 mm filament, each cut to **262 mm**. The pin holes are 2.00 mm for 1.75 mm filament.
- This book needs 14 round 6 × 3 mm magnets, two per pair along the opening edge. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print.
- A strip of soft self-adhesive foam, **36 × 8 mm and 1.5 mm thick**, to hold the drill bits down.

## Where things go

Spine at the left:

```
            head
+------------------+------+
|                  |      |
|                  |RIVETS|
|     riveter      |      |
|                  +------+
|                  |DRILLS|
|                  |      |
+------------------+------+
            tail
```

- **Riveter:** nose towards the spine, the same way round as in your photo. Lift it by the two finger recesses at the grips.
- **Rivets:** the bays are engraved, from the head: 2 mm RED, 3 mm GRN, 4 mm BLU, 5 mm YEL. Lay the rivets with their pins across the book.
- **Drill bits:** the grooves are for the 2, 3, 4 and 5 mm bits, smallest nearest the spine. Shanks go at the labelled end. The scoop across the middle lets you tip a bit up from underneath.
- **Foam strip:** the drill holder has a shallow recess across the plain shanks. Stick the foam to the inside of the lid directly above that recess, long side across the grooves, so it presses on the bits when the book is shut.

## Check on the first print

- Both book plates stay on the bed front and back.
- The riveter drops in and lifts out. The pocket follows your measurements (246.5 × 110.7 mm, 33 mm thick at the head, 27 mm at the grips) with about 1 mm all round and 2.5 mm under the lid.
- The lid closes without force once the foam is on, and the bits stay put when you shake the closed book upright. Keep the book flat until that passes.
- The white lettering and the large white plate on the black cover may look grey. You accepted that.
