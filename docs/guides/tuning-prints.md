# Using prints that find a setting

How to print and read each test from the [survey](../research/test-and-gauge-prints.md). Written 20 December 2026 from the OrcaSlicer wiki and the authors' own pages. Nothing here has been printed on the U1 yet, so treat every step as untried. The [source list](print-sources.md) gives the author, licence, link check and files to fetch for each model.

Each entry is marked by where its instructions came from:

- **Wiki**: read from the OrcaSlicer wiki page linked in the entry.
- **Author**: read from the author's listing text.
- **Unread**: the listing refused automated requests. The entry rests on a search summary and generic practice. Read the page before printing.

Setting names are OrcaSlicer's. Confirm the same names in Snapmaker Orca 2.4.2 before relying on them.

## General rules

1. Follow the order below. Each test assumes the ones before it are done.
2. Use the filament, nozzle, plate and layer height of the real job. Dry the filament first.
3. Change one thing per print and write the value on the part.
4. For a downloaded 3MF, open a copy, select the U1 and your own filament, then check that the per-object settings survived in the object list. An STL of the same model carries no settings. See [3MF project contents](../research/3mf-projects.md).
5. Skip any `.gcode` that ships with a model. Those were sliced for another printer.

## Built into the slicer

Start these from the Calibration menu. The first five are per filament.

### 1. Temperature tower

Wiki: [temp_calib](https://www.orcaslicer.com/wiki/calibration/temp_calib.html)

- **Print:** Set the start and end temperature for the filament. Leave "Auto-scale for nozzle" on.
- **Read:** Compare the blocks for stringing, layer bonding, overhang and bridge quality, and warping. Pick the cleanest block. If several look good take the middle, or the hotter end if you print fast.
- **Set:** Nozzle temperature in the filament profile.

### 2. Max volumetric speed

Wiki: [volumetric_speed_calib](https://www.orcaslicer.com/wiki/calibration/volumetric_speed_calib.html)

- **Print:** Defaults are start 5, end 20, step 0.5 mm³/s. If the wall reaches the top cleanly, repeat with a higher end.
- **Read:** Measure three heights from the bed: where gloss is lost, where the wall deforms, and where it under-extrudes. Speed = start + (height in mm × step). The wiki's example: 36 mm gives 5 + 36 × 0.5 = 23 mm³/s.
- **Set:** In the filament profile, Max volumetric speed 10 to 20% below the deform point, never at the failure point. Max external volumetric speed just below the gloss point.

### 3. Pressure advance

Wiki: [pressure_advance_calib](https://www.orcaslicer.com/wiki/calibration/pressure_advance_calib.html)

- **Print:** Choose Tower, Pattern or Line, in the direct-drive version. The Line method depends on a good first layer. The Tower does not.
- **Read:** Tower: find the height with the sharpest corners and cleanest seam, then PA = start + (step × height). The wiki's example: 0 + 0.002 × 8 = 0.016. Pattern and Line: pick the corner or line that is most even, with no gap and no bulge, and read its printed number.
- **Set:** Pressure advance in the filament profile.

### 4. Flow ratio

Wiki: [flow_ratio_calib](https://www.orcaslicer.com/wiki/calibration/flow_ratio_calib.html)

- **Print:** "YOLO (Recommended)" prints 11 tiles from −0.05 to +0.05 in 0.01 steps. The older route is Pass 1 (9 tiles) then Pass 2 (10 tiles).
- **Read:** Choose the tile with the smoothest top, no gaps between arcs and the faintest line between the inner spiral and outer arcs. Judge by fingertip and a low-angle light.
- **Set:** Flow ratio in the filament profile. YOLO: old ratio + the tile's modifier, such as 0.98 + 0.01 = 0.99. Pass method: old ratio × (100 + modifier) / 100.
- **Then:** If the ratio moved a lot, run a quick pressure advance test again.

### 5. Retraction

Wiki: [retraction_calib](https://www.orcaslicer.com/wiki/calibration/retraction_calib.html)

- **Print:** Defaults for direct drive are 0 to 2 mm in 0.1 mm steps.
- **Read:** Find the lowest height where strings stop. Look up that height in the G-code preview under the `Calib_Retraction_tower` comment to get the length. Use the shortest length that is clean.
- **Set:** Retraction length in the printer's extruder settings.
- **If strings persist to the top:** Dry the filament and check for a leaking nozzle before adding more retraction.

### 6. Cornering

Wiki: [cornering_calib](https://www.orcaslicer.com/wiki/calibration/cornering_calib.html). Present in OrcaSlicer 2.5.4 only.

- **Print:** A tower at high acceleration and speed, in an opaque glossy filament.
- **Read:** Find the height where corners stop being sharp and read the value set there. Repeat with a narrower range.
- **Set:** Jerk limitation under the printer profile's motion ability, or in firmware.
- **Skip** if corners and print time are already acceptable. Restore normal acceleration afterwards.

### 7. Input shaping

Wiki: [input_shaping_calib](https://www.orcaslicer.com/wiki/calibration/input_shaping_calib.html)

- **First:** The wiki recommends the printer's own accelerometer routine where one exists. Check the U1's touchscreen calibration menu before printing a tower.
- **Print:** The Ringing Tower at high speed and acceleration in an opaque glossy filament. The default sweep is 15 to 110 Hz.
- **Read:** Find the height with the least ghosting after corners and read the frequency label there. Print the damping test at that frequency and read it the same way.
- **Set:** Shaper type, frequency and damping in firmware and the printer profile. Repeat yearly or after mechanical work.

### 8. VFA speed test

Wiki: [vfa_calib](https://www.orcaslicer.com/wiki/calibration/vfa_calib.html)

- **Print:** Sweep the range of your outer wall speeds, for example 20 to 200 mm/s in steps of 10. Leave both auto options on. Each speed block is 25 layers.
- **Read:** Hold the tower to a raking light and note the speed bands where fine vertical ripples appear or vanish.
- **Set:** Keep outer wall speed outside the bad bands, or enter them as the Resonance Avoidance Speed Range in the printer profile.

### 9. Adaptive pressure advance

Wiki: [adaptive_pressure_advance_calib](https://www.orcaslicer.com/wiki/calibration/adaptive_pressure_advance_calib.html)

- **Print:** The PA pattern in batch mode across accelerations of 1k, 2k and 4k and speeds of 50, 100, 150 and 200 mm/s. That is 12 patterns.
- **Read:** The best PA for each pattern. Gaps at corners mean too high. Bulges mean too low.
- **Set:** One `PA, flow, acceleration` line per pattern in the filament profile's adaptive pressure advance measurements.
- **Caution:** The wiki has tested this on Klipper only and asks for a recent Klipper. Whether the U1's firmware qualifies is unknown. Leave this for last.

### 10. Tolerance test

Wiki: [tolerance_calib](https://www.orcaslicer.com/wiki/calibration/tolerance_calib.html)

- **Print:** Right-click the plate, Add Handy Model, Orca Tolerance Test. It has six hexagon holes at 0.0, 0.05, 0.1, 0.2, 0.3 and 0.4 mm clearance and a hexagon tester.
- **Read:** Try a 6 mm Allen key or the printed tester in each hole. The tightest hole it enters is the least clearance that works, with nothing to spare. Measure the tester and holes with calipers.
- **Set:** The clearance in CAD, one step looser than the tightest fit for parts that must slide. Record it in the [measured fits](../measured-fits.md) with the hole direction, filament and profile.
- **Leave X-Y compensation at 0 for this.** It moves every opening on the plate, including standard ones, and is dropped on colour-painted objects. The wiki suggests it, and it suits a steady error that shows on every part.

### Other bundled models

Both slicers also carry these under Add Handy Model. They show a symptom without giving a number.

- **Orca string hell:** many thin spikes. Any hairs mean retraction, temperature or moisture needs work.
- **Kickstarter and Autodesk FDM test (ksr_fdmtest):** one part scored for accuracy, overhang, bridging, stringing and fine detail.
- **Voron design cube and Orca cube:** measure X, Y and Z faces with calipers, and look at corners and top surface.
- **Benchy:** a general before-and-after comparison.

## Downloads for what the slicer lacks

### Ironing matrix, own ranges

Author: [Parametric ironing calibration test matrix](https://www.printables.com/model/175221-parametric-ironing-calibration-test-matrix), Xavier Faraudo

- **What it is:** A stepped block of 2 × 2 or 3 × 3 cells plus one modifier body per cell. Each modifier carries its own ironing settings, so one print compares two variables.
- **Prepare:** Take a ready matrix STL and its matching modifier STLs, or generate your own from the OpenSCAD file. Load the matrix, add every modifier to it as a modifier part, and enter that cell's ironing flow and line spacing on each. If a modifier sits off the model, set it to X0 Y0 and drop it to the bed.
- **Order:** Tune flow and line spacing together first. Then hold those and vary speed.
- **Read:** Under a low-angle light pick the cell that is flattest and glossiest without ridges at the edges or a dragged, rough patch.
- **Set:** Ironing flow, line spacing and speed in the process profile.
- **Caution:** The author's 3MF files are for a 0.6 mm nozzle, and ironing depends heavily on nozzle size. Use them for layout only. The author recommends calibrating ironing after everything else.

### Ironing speed and flow grid

Unread: [Ironing Test, speed and flow](https://www.makerworld.com/en/models/2249988)

- **What it is:** By its title, a 2 × 2 grid of 10 to 25 mm/s against 5 to 20% flow.
- **Use:** As above, pick the best cell under raking light. This is a Bambu Studio project, so rule 4 applies.
- **Related, also unread:** [complex surface version](https://makerworld.com/en/models/1274053-ironing-calibration-for-complex-surface) for tops that are not one flat rectangle.

### First layer strip, adjusted while printing

Author: [Calibration strip](https://www.printables.com/model/105404-calibration-strip-for-simple-live-zfirst-layer-cal), fuchsr

- **What it is:** A long single-layer rectangle with tick marks. Each tick is the cue to change Z offset, giving eight values in one print.
- **Print:** Get adhesion roughly right first. Start a little high, then lower the offset by 0.02 mm at every tick. The author's example runs −1.040, −1.060, −1.080 and so on. Write the values down. A template PDF is included.
- **Read:** Peel the strip and find the section where lines are fused into a sheet with no gaps, but not so squashed that ridges or a rough, translucent surface appear.
- **Set:** That section's Z offset.
- **Unknown:** Whether the U1 allows a Z offset change mid-print. If not, print one short copy per offset.

### First layer, whole bed

Author: [High visibility bed test](https://www.printables.com/model/118895-first-layer-calibration-bed-level-test-high-visibi), AUGU5TO · [Universal five squares](https://www.printables.com/model/611091-universal-first-layer-test), Szymon Wesołowski · [Parametric squares](https://www.printables.com/model/50256-parametric-first-layer-calibration-test-live-adjus), kenweblab

- **What they are:** Single-layer patterns that reach the corners and centre. The high visibility one leaves the middle open so every zone can be watched. It comes with connected and unconnected lines. The parametric one is an OpenSCAD file with four patterns: 25 squares, 5 squares, shrinking outlines and a full sheet. Set the bed size, nozzle and layer height before exporting.
- **Print:** One layer at 0.2 mm. The five squares model is drawn for a 200 mm bed, so scale it in X and Y only for the U1.
- **Read:** Compare zones. One zone too thin or too rough while others are right points to bed mesh or a dirty plate. All zones wrong the same way points to Z offset. The connected version can also be measured with calipers against the layer height.

### First layer reference

Author: [First layer examples](https://www.printables.com/model/259440-first-layer-examples), Christian Pedersen

- A 60 mm square and a cross, with photos on the listing of a correct result. Print in a few minutes and compare.

### Elephant foot

Author: [Elephant foot compensation test](https://www.printables.com/model/843430-elephant-foot-compensation-test-that-really-works), sbuerger

- **Print:** A plate under 1 g with five numbered pinholes. Set elephant foot compensation to zero. The author uses a clean smooth plate and a clean nozzle. Ours is textured PEI, so use that and expect a less even edge. The author's settings: 0.15 mm layers, line width equal to the nozzle, classic walls, four walls, four or more bottom layers, inner walls first, ironing off, and a first layer speed of 4 mm/s.
- **Read:** Hold it to a light. The number under the smallest hole that shows light is the value.
- **If no hole shows:** Reprint at 0.2 mm compensation and add the smallest visible hole's number to 0.2.
- **Confirm:** Reprint at the result. All five holes should show.
- **Set:** Elephant foot compensation in the process profile.
- **Order:** Do this after temperature, flow, pressure advance and Z offset. The author sees no value in chasing finer than ±0.05 mm.

### X-Y hole and contour compensation

Unread: [X-Y compensation tool](https://makerworld.com/en/models/129893-x-y-compensation-tool)

- **Use, from the summary:** Measure the printed holes and outer faces with calipers. Half the deviation from nominal goes into X-Y hole compensation and X-Y contour compensation.
- **When to use it:** Only for an error that is the same on holes and outer faces across several parts. Put the allowance for one fit in CAD. Keep a note of the value, since every [measured fit](../measured-fits.md) made before the change needs rechecking.
- **Avoid error:** Measure above the first few layers so elephant foot does not skew the reading, and average several readings.
- The bundled tolerance test covers the same two settings and needs no download.

### Fit by joint type

Unread: [Multi-type tolerance test](https://makerworld.com/en/models/137989) · [Bearing, round and square fit](https://makerworld.com/en/models/3504653)

- **Multi-type, from the summary:** Print-in-place and assembled joints in XY and Z. The smallest gap that still frees has nothing to spare. Design one step looser.
- **Bearing fit, from the summary:** Pockets for a 608 bearing, a 15 mm round and a 15 mm square at 0.00 and +0.05 to +0.25 mm. Start at the smallest and work up until the part seats as you want.
- Print both with the real job's filament and profile. The answer is a number for CAD, not a slicer setting.

### Support gap

Author: [Supports calibration test](https://www.printables.com/model/1433060-supports-calibration-test), Kayess Guitars

- **What it is:** Six 3MF files, one per layer height from 0.08 to 0.28 mm. Each has six plates, one per support style: tree organic, slim, strong and hybrid, snug and grid. Each plate has five copies at Top Z distance 0.2, 0.225, 0.25, 0.275 and 0.3 mm.
- **Print:** Open the file for your layer height and print only the plate for the support style you use.
- **Read:** Remove the supports. Choose the smallest distance that releases cleanly without tearing the underside. Larger distances release easily but leave a rougher, sagging surface.
- **Set:** Top Z distance under Support in the process profile.
- **Note:** The slicer rounds a distance that is not a multiple of the layer height. The five loose STLs carry no settings.

### Seams

Author: [Better Seams scarf guide](https://www.printables.com/model/783313-better-seams-an-orca-slicer-guide-to-using-scarf-s), Adam L

- **Print:** Open `TestSuite_OrcaSlicerOnly_V6.3mf`. It holds three shapes for each of three setting sets: scarf for general use, scarf tuned for curved overhangs, and a traditional seam for reference. Assign your own filament and keep the per-object settings.
- **Read:** Compare the same shape across the three sets and note which hides the seam on curves without denting the wall.
- **The author's findings:** Outer wall and scarf speed of 50 to 100 mm/s. A 0.6 mm outer wall on a 0.4 mm nozzle. Inner, outer, inner wall order. Conditional scarf joint on. Wipe on loops off. Paint the seam away from overhangs where possible.
- **Set:** Seam options in the process profile.
- **Caution:** Tuned on a Bambu X1C with one PLA. Treat the values as a start. A [Snapmaker forum thread](https://forum.snapmaker.com/t/scarf-seam-on-u1-snapmaker-orca/41694) discusses the U1.
- **Related, unread:** [Seam Test 3](https://makerworld.com/en/models/422555), an Orca 3MF.

### Heat-set insert holes

Unread: [Insert calibration block](https://makerworld.com/models/1794818)

- **Use, from the summary:** Four hole sizes each for M2, M3, M4, M5, M6 and M8. Press an insert into each with the iron. Keep the smallest hole that seats flush without a ring of displaced plastic and still resists pull-out.
- Print in the job's filament with the job's wall count. The insert maker's chart is the starting size. The [Accu chart](https://accu-components.com/us/p/488-threaded-insert-hole-size-charts-for-3d-printing-pla-petg-resin) also refused automated requests.
- The [book fit kit](../../workspace/projects/gridfinity/Fit-kit/README.md) already takes this approach for its own hardware.

### Captured nuts and screw holes

Author: [Nut and screw capture gauge](https://www.printables.com/model/95749-nut-and-screw-capture-gauge), Rod

- **What it is:** For each nut size, four hexagons at −0.05, nominal, +0.05 and +0.10 mm, with a row each for standard and locking nuts. M3, M4 and M5 screw holes sit on the right with nominal at 12 o'clock, undersize anticlockwise and oversize clockwise. The underside lists socket head and nut height dimensions.
- **Print:** 0.2 mm layers, three walls, no supports. A colour change for the text is optional. Metric and inch versions are separate files.
- **Read:** Press a nut into each hexagon and note the offset that holds it without splitting the wall. Use that offset in CAD.
- **Note:** Print one per nozzle size. The fit changes with the nozzle.

### Quick health check

Author: [Tiny Tester](https://www.printables.com/model/848872-tiny-tester), GEAR · Unread: [compact torture test](https://makerworld.com/models/1206925)

- **Tiny Tester:** Align the model with the Y arrow on its base. Add support only under the D-shaped overhang. After printing, snap off the screw-shaped pins and try them in the vertical and horizontal holes for clearance. Then look over stringing, bridges, overhang angles, engraved text and layer consistency.
- Use these to spot which of the tests above to run. They do not give a value.

### Scale and skew

Not fetched: [Calilantern](https://www.fabbaloo.com/news/design-of-the-week-calilantern) from Vector 3D, a paid model.

- Print in the production material, measure the marked points with calipers and enter them in the maker's calculator. It returns X and Y scale and skew in three planes. Buy and read the maker's guide before relying on this outline.

### Colour change purge

Read from the listing: [Purge calibration flat stacks](https://thangs.com/m/856117), MihaiDesigns · Author: [16 colour flush tests](https://www.printables.com/model/318506-bambu-lab-ams-test-prints-16-colours), GuyH

- Both are for printers that push every colour through one nozzle. Each stacked section should be a single clean colour. A gradient means more purge is needed.
- **U1:** Each colour has its own toolhead, so there is no shared nozzle to flush. These are listed for completeness and are not expected to apply.
- **Toolhead alignment** is the U1 equivalent. Run Settings > Device Calibration > Multi-toolhead Offset Calibration on the touchscreen with clean nozzles, per [Snapmaker's guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/multi-color_misalignment).

## Generators

- [Ellis' pressure advance pattern tool](https://ellis3dp.com/Pressure_Linear_Advance_Tool) writes G-code directly. Orca's Pattern method uses the same design, so this is only needed outside the slicer. The [Print Tuning Guide](https://ellis3dp.com/Print-Tuning-Guide/) explains how to read each result.
- [Teaching Tech's calibration site](https://teachingtechyt.github.io/calibration.html) generates G-code for first layer, temperature, retraction and acceleration tests. Its start G-code must be replaced with the U1's before use.
