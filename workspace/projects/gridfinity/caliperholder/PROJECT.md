# Clockwise Tools 6-inch digital caliper

Store the closed caliper on edge in one row of six cells. The outside jaws face down at the left, with the display toward the drawer front. Inspect the [loaded view](views/4_iso.png), [empty supports](views/5_iso_empty.png) and [section](views/6_section.png).

## Rebuild

Use the original [FreeCAD document](caliper_holder_6x1.FCStd) or [run a scratch copy](../../../../docs/getting-started.md#rebuilding-a-holder) of [build_caliperholder.py](build_caliperholder.py) followed by [render_views.py](render_views.py). The [3MF](caliper_holder_6x1.3mf) excludes the reference caliper.

Scale the side outline from the half-inch mat. The photo suggests 239 mm end to end and 16.2 mm beam height. The builder includes the jaw polygons. The 3.5 mm steel and 16 mm display thicknesses are estimates. Place the display 12 mm forward and 4 mm behind the beam centre plane. Allow 5.5 mm slots and a flared entry, with relief for the roller and controls. Support the housing and far beam, leaving 1.2 mm below the jaw tips. The downloaded 8-inch holder was for a different instrument.

## Check

The 251.5 × 41.5 × 56.5 mm holder reaches 86.2 mm loaded, measured from its foot bottoms. The modeled reference clears at rest. Check the actual housing offset, lock screw and jaw tip gap before relying on the fit. No physical retest during migration.
