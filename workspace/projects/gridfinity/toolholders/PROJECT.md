# Everyday tools

These original workshop designs use approximate photo outlines and a drawer limit of about 95 mm from the foot bottoms. The drawings show what must fit. Small margins need checking on real tools.

| Review | Width × depth in cells | Loaded height | What matters |
| --- | --- | --- | --- |
| [Husky folding knife](views/knife_holder_1x1.png) | 1 × 1 | 91 mm | Stand the closed 85 × 34 mm knife upright. Allow about 14 mm across the clip. The 37 × 17 mm pocket is 40 mm deep. |
| [Skeletool CX on face](views/leatherman_holder_1x2_on_face.png) | 1 × 2 | 93.6 mm | Lay the closed 103 mm tool on a 49° ramp extending three quarters of the way into the back cell. Check the clip and pivot heads. |
| [Skeletool on edge](views/leatherman_holder_1x2_on_edge.png) | 1 × 2 | **104.4 mm** | **Too tall for this drawer.** Keep the 55° option for comparison only. |
| [Monocle case](views/monocle_case_holder_2x1.png) | 2 × 1 | 76 mm | Place the 65 × 65 × 26 mm case rounded end down. Recess the bottom stud and leave the flap accessible. |
| [Flush cutters](views/cutters_holder_3x2.png) | 2 × 3 | 89.9 mm | Seat the tips under the hood. Allow a slide of about 29 mm up the ramp before lifting. Check the rear neighbor. |

## Why the cutters changed

The first print constrained the handles to about 44 mm and the 5 mm walls failed to retain the tool. The naturally sprung handles span roughly 56 mm capped and 75 mm uncapped. Model both states around the pivot, including the downward shift when the cap comes off. Allow for 12.6 mm grips and a 10 mm cap. On the 32° ramp use 14 mm rails and a flush 29 mm long, 1 mm thick hood. That leaves about 3 mm above the cap. The revised design still needs a physical trial, including ordinary drawer movement and withdrawal.

## Rebuild

[Run a scratch copy](../../../../docs/getting-started.md#rebuilding-a-holder) of [build_holders.py](build_holders.py) followed by [render_views.py](render_views.py). This regenerates all five designs. Each matching FCStd contains reference geometry and each 3MF contains only the holder. Adjust the corresponding function and regenerate after changes. The rebuild reported watertight meshes and zero modeled interference at rest. That check cannot establish retention or ease of removal.
