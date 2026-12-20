# Fire Lake Labs book boxes: print files

These are the retained workshop print projects. Start with the [fit kit](../Fit-kit/README.md) to check hardware. The numbered project files and individual build notes are the record for reproducing each book.

Seven books. Each folder holds the files to print, numbered in a sensible print order, a picture of the front cover, and a `README.md` with that book's directions.

| Folder            | Book                   | Body colour | Plates | Print time (estimate) | Magnets |
| ----------------- | ---------------------- | ----------- | ------ | --------------------- | ------- |
| `Wago`            | Wago lever-nuts        | yellow      | 4      | 13 h 31 min           | 10      |
| `Crimp-terminals` | Crimp terminals        | white       | 5      | 18 h 50 min           | 12      |
| `Wood-screws`     | Wood screws            | yellow      | 5      | 14 h 35 min           | 12      |
| `Multimeter`      | Multimeter             | black       | 6      | 19 h 32 min           | 12      |
| `Riveting`        | Riveting               | black       | 5      | 22 h 26 min           | 14      |
| `Solder-seals`    | Solder-seal connectors | yellow      | 5      | 17 h 2 min            | 12      |
| `Ratchet-crimper` | Ratchet crimper        | red         | 4      | 19 h 26 min           | 14      |

**The original workshop notes record no completed book prints.** They report successful Snapmaker U1 slicing, but hinge fit, magnet seating in the shells, how the bins seat and whether the lid closes on a full load are untested. Print one book first and check it before committing filament to the rest. Wago is the smallest and the simplest, so it is the one to start with.

## The same for every file

**Printer:** Snapmaker U1, 0.4 mm nozzle, PLA.

**Filament loading, the same for every book:**

| Toolhead | Filament |
| -------- | -------- |
| 1        | yellow   |
| 2        | white    |
| 3        | black    |
| 4        | red      |

Each book's directions say which of the four it uses; the others can stay empty.

**Exception:** the Multimeter files are made for a different loading, 1 black, 2 red, 3 white, 4 yellow. The other six books still expect the table above.

**In Snapmaker Orca:**

1. Open one file at a time with **File → Open Project**. Do not use Import or drag several files onto one plate. Opening as a project keeps the colours, the toolhead for each part, the first-layer colour order and the position on the bed.
2. Printer **Snapmaker U1 (0.4 nozzle)**, process **0.20mm Standard**, filament **Generic PLA** in each slot.
3. **Turn the prime tower off** (Multi-material → Prime tower). These plates are too big for one: a tower lands on the parts or off the bed.
4. Supports off. Use automatic brim except for the Riveting and Ratchet crimper shells, the riveter insert and the crimper holder. Those plates need brim and skirt off.
5. Do not auto-arrange and do not move the parts. They are already placed, and the big plates have little room to spare.
6. Set the plate type to the build surface that is on the printer.

Follow the numbered list for each book. Open **plate 1 only** of the Wago and Multimeter `1-book-base.3mf` projects for the base. Both also contain other plates that overlap the later files. Any separate unified project is an alternative arrangement and can include duplicates. Check quantities against the numbered list. Keep bin feet down. The book files are already oriented.

## Putting a book together

Each book is three printed pieces: the **base** (back cover with the page block and the pocket grid), the **spine**, and the **lid** (front cover).

1. **Magnets.** Fit one magnet in the lid and one in the base at each position in the row along the opening edge. There is a pair near each end and at each interior row boundary. Use 6 mm × 3 mm round magnets. The seven books take 86 magnets in total. The holes are 6.0 mm across and 3.0 mm deep, a press fit you chose from the test print. Check each pair attracts before pressing the second magnet in.
2. **Hinge pins.** Two lengths of ordinary 1.75 mm filament, cut to the length in the book's directions. Line the spine up with the base, push a pin in from the head (top) of the book until it wedges, then do the same for the lid. To take a pin out, push it back from the tail with a piece of wire. The pin holes are 2.00 mm for 1.75 mm filament.
3. **Bins.** Drop them into the pocket grid as the book's directions show. They sit 0.5 mm under the closed lid.

"Head" is the top of the book as you read the cover, "tail" is the bottom, and the "fore-edge" is the side that opens, opposite the spine.
