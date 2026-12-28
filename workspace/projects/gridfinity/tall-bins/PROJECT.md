# Tall open bins, 1 × 6, 1 × 7 and 3 × 5

Three plain bins, as tall as whole height units allow under a 75 mm limit. Digitally checked and sliced offline. Not printed.

![The 1 × 7 and 3 × 5 bins on 270 mm beds](views/on_bed.png)

| Part, one of each | Editable source | Print file | Outside, mm | Inside, mm |
| --- | --- | --- | --- | --- |
| 1 × 7 | `bin_1x7x10.step` | `bin_1x7x10.stl`, already turned 45° | 293.5 × 41.5 × 73.8 | 291.1 × 39.1 |
| 1 × 6 | `bin_1x6x10.step` | `bin_1x6x10.stl` | 251.5 × 41.5 × 73.8 | 249.1 × 39.1 |
| 3 × 5 | `bin_3x5x10.step` | `bin_3x5x10.stl` | 209.5 × 125.5 × 73.8 | 207.1 × 123.1 |

Ten 7 mm units plus the stacking lip make 73.8 mm, measured from the bottom of the feet. Eleven units would be 80.8 mm. The floor is 7 mm up. The lip narrows the opening by about 1.4 mm on each side. Walls are 1.2 mm. There are no dividers, label shelf, scoops or magnet holes.

## Reproduce

Install cqgridfinity 0.5.7 from the [setup notes](../../../../docs/installation.md), then run from the checkout root:

```sh
.local/cq/bin/python workspace/projects/gridfinity/tall-bins/build_bins.py
```

Print feet down without supports, one bin per plate. Keep the 1 × 7 at 45°, because it is longer than the 270 mm bed. The 1 × 6 fits straight, with about 9 mm to spare at each end. A brim is suggested for both long bins. Select Textured PEI in the slicer.

## Evidence

Digital checks, 27 December 2026: each reopened STEP is one valid solid and each STL is a closed mesh. Snapmaker Orca sliced all three for the U1 with default 0.20 mm PLA settings and no plate warnings. Estimates were 108 g and 2 h 40 min for the 1 × 7, 93 g and 2 h 18 min for the 1 × 6, and 154 g and 3 h 51 min for the 3 × 5. The command-line slice used Cool Plate, so slice again before printing.

Still to try: corner lifting and wall stiffness on the long bins, and seating on the printed baseplate.
