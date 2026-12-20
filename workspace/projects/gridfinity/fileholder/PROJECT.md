# Slanted needle files

Six files and one interchangeable handle share a two-wide, three-deep base. The historical 3x2 filename lists the long dimension first. Face the low ends toward the front. The [loaded view](views/4_iso_front_right.png), [side](views/1_side.png) and [empty view](views/5_iso_empty.png) show where to grip each piece.

## Rebuild

Run [build_fileholder.py](build_fileholder.py) then [render_views.py](render_views.py) on a [scratch copy](../../../../docs/getting-started.md#rebuilding-a-holder). The original workshop model is [FreeCAD](needle_file_holder_3x2.FCStd) with separate tool references. The [3MF](needle_file_holder_3x2.3mf) contains the holder alone.

Start with an 83.5 × 125.5 mm footprint. For 150 × 6 mm files, tilt six 7.4 mm channels at 35.5° above horizontal. Cut 4 mm normal to the ramp. The 2 mm dividers brace the thin front stop. Extend the ramp about 14 mm into the last row, leaving roughly 34 mm of file exposed. The right cradle takes a handle bounded by 130 × 20 mm at 30°. A shared level stop at Z 24.32 mm keeps both sets of low ends in place.

## Fit limit

The modeled tools clear the holder at rest. The empty part reaches 77.81 mm and the handle 89.32 mm above the foot bottoms. Under an approximate 95 mm ceiling a 3 mm upper file end reaches **94.85 mm**. At 4 mm it reaches **95.66 mm**. Measure the actual high end and installed clearance before committing to this angle. Allow for drawer motion. No physical fit claim.
