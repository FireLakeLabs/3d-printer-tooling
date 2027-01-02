# Using printed gauges

How to print and use each measuring tool from the [survey](../research/test-and-gauge-prints.md). Written 20 December 2026 from the authors' own pages. None has been printed here yet. The [source list](print-sources.md) gives the author, licence, link check and files to fetch for each model.

- **Author**: instructions read from the author's listing text.
- **Unread**: the listing refused automated requests. The entry rests on a search summary and generic practice. Read the page before printing.

## Before trusting any of them

1. Finish the [tolerance, X-Y compensation and elephant foot tests](tuning-prints.md) first. A gauge copies the printer's error onto everything it measures.
2. Print flat, with the reading edge on the bed side only if elephant foot is compensated. Use a 0.4 mm or smaller nozzle and do not scale.
3. Check each new gauge once against something known: a drill shank, a gauge pin, a caliper reading or a marked fastener. Write any offset on the gauge.
4. Make the numbers readable. Use a colour change at the text layer, a second toolhead for the text body, or a marker wiped over raised digits.
5. Treat the result as identification, good to a few tenths of a millimetre. Use calipers when the dimension drives a fit.

## Corners and edges

### Radius and fillet leaves

Author: [Radius gauge set](https://www.printables.com/model/540676-radius-gauge-set), ErnumseTremWege · [Radius/Fillet Gauge](https://www.printables.com/model/436321-radiusfillet-gauge), JohnMartin · [Radius Gauge Set](https://www.printables.com/model/605551-radius-gauge-set), Joshua · Unread: [R0.5 to R25 set](https://makerworld.com/models/1175861)

- **Choose one:**
  - ErnumseTremWege: one leaf per size, R1 to R15 in 1 mm steps, then R20, R25 and R30. Each has a 3.5 mm hole. Thread them on an M3 rod.
  - JohnMartin: separate convex and concave leaves for R1 to R20, held in a frame by M3 screws through printed tubes. A Gridfinity holder and a newer metric and inch version are linked from the listing.
  - Joshua: eight leaves pairing an inch and a metric radius, 1/16 in with 2 mm up to 1/2 in with 9 mm, plus a holder. The author printed the leaves at 0.1 mm layers.
  - The unread set claims 0.5 mm steps.
- **Use:** Hold a leaf square to the corner against a bright background. The right size shows no light along the whole arc. Light at the middle of the arc means the leaf is too small for an outside corner or too large for an inside one. Light at the ends means the reverse.
- **Outside corners** take the leaf's concave cut-out. **Inside fillets** take its convex nose.
- **Limit:** A corner between two sizes can only be bracketed. For CAD, take the smaller size on an outside corner that a pocket must clear.

### Chamfers

Unread: [Inner and outer chamfer gauge](https://makerworld.com/de/models/1496642-chamfer-gauge-tool-inner-outer)

- **Use, from the summary:** 45° steps from 1 to 25 mm. Seat the gauge on both faces and find the step that meets the chamfer edge with no gap.

## Fasteners

### Metric screw size and length

Author: [Metric screw measuring device](https://www.printables.com/model/38356-metric-screw-measuring-device-m225345-4-50mm), cmh · [Metric and Imperial Screw Measurement Tool](https://www.printables.com/model/367413-metric-and-imperial-screw-measurement-tool), Cowen Prints · [Würth metric thread gauge](https://www.printables.com/model/774729-wurth-metric-thread-gauge), Würth · Unread: [M2 to M22 tool](https://makerworld.com/models/2134669), [Threadmaster Pro](https://makerworld.com/models/1003222)

- **cmh:** Plain go/no-go holes for M2, M2.5, M3, M4 and M5 with a length scale from 4 to 50 mm. The smallest hole the screw drops through is its size. Rest the head on the stop and read length at the tip. A STEP file is included. The "sanitized" STL omits the keyring loop and back text.
- **Cowen Prints:** Metric and inch sizes and lengths on one tool. Print the body and labels as separate parts for two colours, or the flat base alone. The author suggests 0.1 mm layers and 30 to 50 mm/s for the lettering.
- **Würth:** A screw size card. Würth states it assists and is not an accurate measuring device. Print at 0.2 mm, 15% infill, no supports.
- **Length convention:** Countersunk screws are measured overall. Other heads are measured from under the head.
- **Limit:** A clearance hole tells diameter only. M-coarse is assumed. Confirm pitch with the comb below or by fit in the chart.

### Inch fasteners

Author: [Inch measuring tool](https://www.printables.com/model/345844-inch-measuring-tool-for-screws-nuts-bolt-heads-wre), DJ

- **Layout:** Length scale to 2 in at top left, with an inch and mm scale below. Thread sizes #5 to 1 in across the centre with the usual head size for each. Wrench openings from 7/32 to 15/16 in. A table of threads per inch for UNC and UNF on the right. Nut bores down the right edge.
- **Nut check:** A UNF nut slides over the shoulder of its post. A UNC nut stops at it.
- **Print:** Two colours. Use the `base` and `values` pair on two toolheads, or the `total` file with a colour change. A smaller version is included.

### Thread by fit

Author: [Metric thread checking chart](https://www.printables.com/model/61525-metric-thread-checking-chart-m2-m10), Timo

- **What it is:** A plate of printed threads from M2 to M10 at 0.1 mm clearance. Left and right columns are duplicates in case one prints badly.
- **Use:** Thread the fastener in by hand. The right size runs in with light drag and no wobble.
- **Limit:** Printed threads below M3 are marginal on a 0.4 mm nozzle. Run a real screw or tap through each once to clean it.

### Thread pitch

Author: [Metric thread comb](https://www.printables.com/model/801179-metric-thread-comb), Balazs

- **What it is:** One leaf per pitch from 0.5 to 6.0 mm and a link to join them.
- **Use:** Lay the teeth into the thread along its axis against a light. The right pitch seats fully with no light and no rocking.
- **Coarse pitches to expect:** M3 0.5, M4 0.7, M5 0.8, M6 1.0, M8 1.25, M10 1.5, M12 1.75.
- **Limit:** The author warns that leaves under 1.0 mm pitch may not print well. That covers every size below M6, so use the thread chart for those.

### Captured nut pockets

See the [nut and screw capture gauge](tuning-prints.md#captured-nuts-and-screw-holes). It answers what size to draw, where the tools above answer what size a part is.

### Hex keys

Unread: [Hex gauge](https://makerworld.com/en/models/535932-hex-gauge)

- **Use, generic:** Push the key into each socket. The right one enters with no rotational play. A 2.5 mm key in a 3 mm socket turns noticeably.

## Holes, rods and thickness

### Drill and hole size

Author: [Drill gauge card](https://www.printables.com/model/643060-drill-gauge-card-1-13-mm), danshti · [Hole gauge](https://www.printables.com/model/1240722-hole-gauge), Big Daddy

- **Drill card:** Holes from 1 to 13 mm. Insert the drill shank, not the flutes. The smallest hole it enters is the size. Single and two-colour files.
- **Hole gauge:** Listed as 0.1 to 10 mm in 0.1 mm steps. The listing has no description, so look at the model before printing to see whether it is a plate of holes or a tapered blade for insertion. Steps of 0.1 mm are finer than a printed part can resolve reliably. Expect ±0.2 mm.
- **Limit:** Printed round holes come out small unless X-Y hole compensation is set. Calibrate the card with a few known drill shanks.

### Slot and sheet thickness

Author: [Thickness gauge](https://www.printables.com/model/1242006-thickness-gauge), Big Daddy

- Listed as 0.5 to 10 mm in 0.5 mm steps, with no description. Slide the sheet into slots until one just accepts it, or the tongue into a gap until one just enters.

### Round stock, cable and pipe

Unread: [Radius gauge for rods and holes](https://makerworld.com/en/models/2329271-radius-gauge) · [Pipe step gauge](https://makerworld.com/models/1632387)

- **Use, from the summaries:** The first covers 2 to 18 mm. Seat the rod in each arc until one matches with no light. The second is a stepped cone marked in DN sizes. Push the pipe over it and read the step where it stops.

### Wire cross-section

Author: [Wire gauge in mm²](https://www.printables.com/model/673905-wire-gauge-in-mm2), Koleno Nakashi · [Credit card wire gauge](https://www.printables.com/model/1387960-credit-card-metric-wire-size-gauge), Joakim Vinsnesbakk

- **mm² set:** One small gauge per size: 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50 and 70 mm². For bare solid-core wire only. Each has a keyring hole.
- **Card:** 5 to 70 mm² on one card, in standard and thick versions. A Fusion file is included for raising the text.
- **Use:** Strip the wire and try it in the slots. The smallest slot it enters is the size.
- **Limit:** Stranded wire spreads and reads large. Sizes under 2.5 mm² differ by a few tenths of a millimetre in diameter, which is at the edge of what a print resolves.
- An AWG gauge was found only on an [aggregator page](https://www.stlfinder.com/model/wire-gauge-oGxFoV1i/2432676) that refused automated requests.

## Layout and marking

### Centre of round or square stock

Author: [Center marker finder](https://www.printables.com/model/181393-center-marker-finder-gauge-template-90-45-degree-s), SteveJohnsen

- **Choose a file:** Wall thickness of 2 mm or 3 mm, and a slot width from 0.6 to 3 mm to suit the pencil or marker. The author prefers the 3 mm wall. A version with 50 mm fences suits ends that are not flat.
- **Use:** Push the stock into the inside corner so it touches both fences. Draw a line through the slot. Turn the stock about a quarter turn and draw again. The lines cross at the centre. A third line shows the error.
- **Range:** Round or square stock to about 150 mm. It also stands on edge as a 90° square, and marks 45° across stock to about 70 mm wide.
- **Print:** The author used 100% infill.

### Transferring a wall's shape

Author: [Contour gauge and duplicator](https://www.printables.com/model/898608-contour-gauge-duplicator-100-printable), Meister Edel

- **What it is:** A scribing tool, not a comb of pins. A pointer rides along an uneven wall or edge while a pencil held at a fixed offset draws the same line on the workpiece.
- **Print:** PLA, three walls, 25% infill, no supports, with a brim on the handle pieces. Clearances are 0.15 to 0.2 mm across many small parts, so calibrate first. Pins come in three clearance variants. Bases come in S, M and L lengths.
- **Hardware:** One 608 bearing, or the printed substitute linked from the listing. A pencil. Optionally a nail for scratching a line.
- **Assemble:** Build the pencil cage with its brake, wheel and axle lock. Fit the cage, bearing and wall pointer into the body. Clip on the handle halves. Wedge the pencil in place.
- **Use:** Set the pencil offset and lock it with the pin. Keep the tool square to the wall and slide it along in one pass. Candle wax frees any stiff parts.

### Angles

Unread: [Mini fixed angle gauge](https://makerworld.com/en/models/141778-mini-fixed-angle-gauge) · Read: [Fine Woodworking's transfer bevel](https://www.finewoodworking.com/2023/05/03/3d-printed-transfer-bevel)

- **Fixed gauge, from the summary:** Preset angles from 20° to 90°. Hold each to the part and find the one that closes with no light. It can only bracket an angle between presets.
- **Transfer bevel:** Copies an unknown angle by locking two arms to it. Read the angle afterwards with a protractor or in CAD.

### Mixed kit

Unread: [Printable "Precision" Measuring Tools](https://makerworld.com/en/models/61960-printable-precision-measuring-tools)

- **From the summary:** Feeler, hole and fillet gauges, rules and calipers in mm and inch. The author suggests checking them against real tools. Printed feeler leaves and calipers are the least trustworthy items here. Use them for learning and rough comparison.

## Gridfinity and photo scale

### Gridfinity ruler

Author: [Gridfinity ruler](https://www.printables.com/model/1142386-gridfinity-ruler), Nickduino

- **What it is:** A 7-unit rule marked every 42 mm with half-unit marks. One edge is marked in 7 mm height units. The underside carries centimetres and inches. A 6.5-unit version is included.
- **Use:** Lay it along a drawer or an item to read whole and half grid units. Stand the height edge in a drawer or bin for depth in height units, or lay it across an item for thickness.
- **Print:** The author recommends 0.6 mm line width because the mark ends are 0.6 mm wide, a 0.25 mm first layer, 0.2 mm layers, three top and bottom layers and 15% infill. Change colour at layer 13 and back at layer 16, or use a marker. Add four mouse ears. No supports.
- **Fit:** The full rule is 294 mm, so check it against the U1 bed diagonally in the slicer before choosing a version.
- **With the drawer tools:** This gives a quick count. Use caliper or tape measurements for the [drawer plan](../../.agents/skills/gridfinity/SKILL.md).

### Gridfinity height tool

Author: [Gridfinity Height Tool](https://www.printables.com/model/458001-gridfinity-height-tool), MyWay2Build

- Two stepped guides marked in 7 mm units, one for 2 to 5 units and one for 6 to 9. Stand an item beside the steps to read the bin height it needs. A Fusion file is included. The author printed at 0.25 mm layers and 10 to 15% infill without supports.

### Scale in a photo

Read from the listing: [Tool to SVG calibration mat](https://thangs.com/m/1510915), Dunt's Desings · Unread: [photo scale reference](https://makerworld.com/models/2455064)

- **Mat:** A 230 × 230 mm frame for the tooltopath.oneapp.dev tracing site. Each corner L is 25 mm long and 5 mm thick. Print a white base with black corners and use a light background. The listing claims about 0.5 mm accuracy on spans over 120 mm, and the site recommends at least 2 mm of clearance around the traced tool.
- **Use:** Lay the tool inside the frame, shoot straight down from well above and zoom in. A close wide-angle shot distorts the outline.
- Compare with the outline capture notes in the [Gridfinity research collection](../research/gridfinity/README.md) before adopting a second method.
