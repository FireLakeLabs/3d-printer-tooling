# What other FDM design guides say

2 January 2027 · Compared with [Rahix, "Design for 3D-Printing"](https://blog.rahix.de/design-for-3d-printing/) (4 May 2025), called "the article" below. OrcaSlicer, Snapmaker, material data and the article's own citations are covered in separate notes.

Web reading only. Nothing was printed.

## How to read this

- **[standard]** standard or regulation. **[paper]** published study or manuscript. **[test]** someone printed and measured. **[doc]** vendor, library or makerspace guide, usually without data. **[opinion]** argued from experience. **[unread]** known to exist, text not seen.
- The article assumes a 0.4 mm nozzle and 0.2 mm layers. Other setups are stated where the source gives them. Most do not.
- Overhang angles are **from vertical**: 0° is a wall, 90° a flat ceiling. "Total" clearance is hole minus shaft. "Per side" is half that.

**These numbers are less independent than they look.** Melbourne's guide credits a 3D Hubs figure. A bare 0.5 mm clearance recurs at Hubs, Melbourne and JLC3DP with no test behind it. Formlabs and Fictiv give the same Z-direction strength reductions. Stratasys Direct's 2015 and 2025 guides share most of their wall chart. Treat agreement among vendor guides as one vote.

## Numbers side by side

### Overhangs and bridges

| Topic | Article | Others |
| --- | --- | --- |
| Overhang limit | No limit given. Uses 45° chamfers and 90° teardrops | 45°: [Hubs](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/), [UltiMaker](https://ultimaker.com/?p=4519) [doc]. 50°: [Markforged](https://ase.au.dk/fileadmin/www.ase.au.dk/Filer/Laboratorier_og_vaerksteder/Komposit-lab/3D_Print/Composites_Design_Guide_V1-2.pdf), Onyx, 0.1 mm layers, stated as 40° from horizontal [doc]. 45 to 60°, or 75° on printers with 360° cooling: [Prusa](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) [doc]. Cohesion lost from 50°: [MIT](https://fab.cba.mit.edu/classes/863.20/CBA/people/group/reports/3d.html), Prusa [test] |
| Smaller nozzle | none | Under 45° possible at 0.25 mm: Prusa [doc] |
| Bridge span | "Reasonable distances" | 5 mm before marks show: Hubs [doc]. 10 mm generally, 25 mm with tuned Tough PLA: UltiMaker [doc]. 20 mm, no visible sag under 2 mm: [Melbourne](https://ms-kb.msd.unimelb.edu.au/the-fablab/3d-printing/fdm/modelling-for-fdm) [doc]. 25 mm passed, the longest tried: MIT [test] |

The 5 mm bridge figure is cosmetic. 25 mm means it did not fail.

### Walls, pins, holes and slender features

| Topic | Article | Others |
| --- | --- | --- |
| Minimum wall | none | Two lines, 0.9 mm at 0.45 mm line width, avoiding widths between one and two lines: Prusa [doc]. 0.5 mm: UltiMaker [doc]. 1.0 mm, better 1.2 mm on a 0.4 nozzle: [Formlabs](https://formlabs.com/blog/minimum-wall-thickness-3d-printing/) [doc]. 4 × layer height, so 1.0 mm at 0.25 mm: [Stratasys Direct](https://www.stratasys.com/siteassets/sdm/content---website-storage/design-guides/dg_sdm_fdm_0725a.pdf) [doc]. 1.6 mm: Markforged [doc] |
| Wall for a useful part | "Fattest shape possible" | 2 mm for enclosures: [Hubs](https://www.hubs.com/knowledge-base/enclosure-design-3d-printing-step-step-guide/) [doc]. 1.6, 2.0 and 2.5 mm for parts of 50, 100 and 200 mm: [JLC3DP](https://jlc3dp.com/help/article/212-3D-Printing-Design-Guideline) [doc] |
| Ribs and gussets | none | 75 to 80% of wall: Hubs [doc]. No reduction needed: Stratasys Direct [doc]. |
| Vertical pin | none | 2.0 mm minimum: Markforged [doc]. Under 5 mm, fillet the base or fit a metal pin: Hubs [doc] |
| Height to width | none | Post height no more than 5 × diameter: Markforged [doc]. No sourced ratio found for walls |
| Smallest hole | none | 2 mm: UltiMaker [doc]. 1.0 mm vertical axis, 1.5 mm horizontal axis: Markforged [doc]. Below 1 mm is hard to tune: [Bambu](https://wiki.bambulab.com/en/software/bambu-studio/xy-hole-contour-compensation) [doc] |
| Smallest slot | none | Slots drawn at 0.6 mm and wider measured true. 0.2 to 0.5 mm came out about 0.1 mm narrow: [Chaihuo](https://fabacademy.org/2025/labs/chaihuo/docs/week5/chaihuo/week05_group_assignment_3d_printer_test_en/), A1 mini, PLA, 0.4 nozzle, 0.2 layer [test] |

[Weiss, Hamel and others](https://digital.lib.washington.edu/researchworks/bitstreams/6a83e8ec-9293-457d-9c9d-f45c79c6e82d/download) explain the spread. On one PLA printer at 0.183 mm layers, the minimum size ran from 0.18 to 1.58 mm for solid features and 0.31 to 1.25 mm for holes, depending on shape and angle. They warn against basing a rule on one coupon [paper, author manuscript].

### Accuracy and hole size

| Topic | Article | Others |
| --- | --- | --- |
| General accuracy | ±0.1 mm per surface, little growth with size | ±0.5%, never better than ±0.5 mm, on desktop machines: [Hubs](https://www.hubs.com/knowledge-base/dimensional-accuracy-3d-printed-parts/) [doc]. Within 0.2 mm: Prusa [doc] |
| Vertical-axis holes | Undersized, no value | Hole expansion of 0.13 mm with outer expansion at zero gave ISO 286 clearance fits: [Grgić and others](https://www.mdpi.com/2227-9717/11/10/2810), PLA, one printer [paper] |
| Modelled fix | 120° teardrop for the seam | Polyhole: a polygon with sides = 2 × diameter in mm, flats tangent to the circle. Drills above 1 mm fitted on two machines: [nophead](https://hydraraptor.blogspot.com/2011/02/polyholes.html) [test] |
| Horizontal-axis holes | Teardrop, or flat roof 0.4 mm above the circle | Also allow for the layer staircase: [nophead](https://hydraraptor.blogspot.com/2020/07/horiholes-2.html), in [NopSCADlib](https://github.com/nophead/NopSCADlib) as `teardrop_plus` [test] |

Compensate once. A polyhole, an enlarged CAD hole and slicer hole compensation will stack.

### Clearance by fit, XY

| Fit | Article | Total clearance elsewhere |
| --- | --- | --- |
| Press | Hexagon, crush ribs or grip fins | 0 to 0.05: Markforged [doc]. 0 to 0.1 on a Bambu H2D Pro, 0.4 on an UltiMaker S7: [UAL](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5) [doc]. 0.2 around a bearing: [ERCF](https://github.com/Enraged-Rabbit-Community/ERCF_v2/blob/master/Assets/Dev_Notes.md) [opinion] |
| Locating | none | 0.05 to 0.1: Markforged. 0.2 to 0.3 on H2D, 0.4 on S7: UAL |
| Sliding or removable | More than 2 × printer tolerance, so over 0.2 | 0.1 to 0.2: Markforged. 0.3 to 0.4 on H2D, 0.6 or more on S7: UAL. 0.3 to 0.4: ERCF |
| Basis not stated | none | 0.15 to 0.20 snug, 0.20 to 0.25 sliding, 0.30 to 0.40 loose: [Florida](https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/), MK4 and XL [doc]. 0.5 for [interlocking](https://www.hubs.com/knowledge-base/how-design-interlocking-joints-fastening-3d-printed-parts/) and [snap-fit](https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/) joints: Hubs [doc] |

UAL's two printers need values about 0.2 mm apart for the same fit. [Passeraub and others](https://www.mdpi.com/2504-4494/8/6/249) found that bed position and orientation shift the fit, printer price does not predict accuracy, and sliding friction vanished at a measured clearance near 0.2 mm [paper].

Always write "total" or "per side". Many guides omit it, hiding a factor of two.

### Print-in-place and Z gaps

| Source | XY | Z |
| --- | --- | --- |
| Article | 0.3 mm | not separated |
| [Stratasys Direct 2015](https://www.secs.oakland.edu/~latcha/ME4999/fdm_design_guidelines_2017-1.pdf) [doc] | One extrusion width | One layer |
| Prusa [doc] | 0.3 mm | not separated |
| MIT [test] | Over 0.2 mm | not separated |
| UltiMaker [doc] | 0.6 mm | not separated |
| [Chain mail example](https://lists.openscad.org/empathy/thread/RMKOZZDZTN4NSPAZBNHOXJE53CHF5KOX) [test] | 2 line widths (0.8 mm) | 3 layers (0.75 mm) |
| [BOSL2 hinge](https://github.com/BelfrySCAD/BOSL2/wiki/hinges.scad) [doc] | 0.2 mm default between segments | Smaller across the 45° cones |

Stratasys relies on soluble support, so its one-layer Z gap is a floor. Model Z gaps as whole layers. NopSCADlib rounds such heights [up to a layer boundary](https://github.com/nophead/NopSCADlib/blob/master/utils/core/global.scad) [doc].

### Elephant's foot

The article never mentions it.

- Model a 45° chamfer on bed edges: Hubs, UltiMaker and Markforged give no size. ERCF uses 0.4 mm [opinion].
- Or compensate in the slicer: around 0.2 mm for a 0.4 mm nozzle, on by default in [Prusa profiles](https://help.prusa3d.com/article/elephant-foot-compensation_114487) [doc].
- No controlled comparison was found. A chamfer travels with the file and can cover several squashed layers. Prusa's setting changes only the first.

### Screws, inserts and nuts

**Pilot hole for a screw driven straight into plastic, M3:**

| Source | Hole |
| --- | --- |
| [TR Fastenings](https://trfastenings.com/knowledge-base/fasteners-for-plastic/plas-tech-30-20-technical-information), 0.8 × diameter, plastic-specific screw, moulded parts [doc] | 2.4 mm |
| NopSCADlib tap radius, tapped thread [doc] | 2.5 mm |
| [BOSL2](https://github.com/BelfrySCAD/BOSL2/wiki/screws.scad) "self tap", machine screw, PLA on an MK3S [test] | 2.64 mm (calculated here) |
| Hubs enclosure guide, diameter minus 0.25 [doc] | 2.75 mm |
| ERCF, diameter minus 0.1 [opinion] | 2.9 mm |
| [Wisconsin](https://medesignlab.me.wisc.edu/?p=165), diameter **plus** 0.2, Bambu printers [doc] | 3.2 mm |

The spread exceeds the thread depth, so print a coupon. BOSL2's value is the best documented.

- **Clearance hole, M3:** 3.25 (Hubs), 3.3 (NopSCADlib), 3.4 (ERCF), over 3.4 (Wisconsin).
- **Boss:** wall equal to screw diameter, per [Hubs](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/). Outside diameter 2 × (TR) or [2 to 3 ×](https://www.assemblymag.com/articles/89275-fasteners-driving-into-plastic-edge-wise) the screw in moulded plastic. Engagement of [2 to 2.5 ×](https://www.jcfasteners.com/wp-content/uploads/2020/01/Plastite-Screw-Guide.pdf) [doc]. Tie bosses into a wall or corner.
- **Insert wall:** 2.0 mm beyond the insert (Stratasys Direct). [Markforged](https://markforged.com/blog/heat-set-inserts) suggests a smaller insert below 2 mm. NopSCADlib defaults to two line widths.
- **Insert depth:** insert length plus about 1 mm: [CNC Kitchen](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey), [EPFL](https://make.epfl.ch/wiki/public/spot_-_3d_printing/how_to_use_threaded_inserts).
- **Insert hole:** follow the insert's datasheet. "M3 insert" is not one size: NopSCADlib uses 4.0 mm and ERCF 4.7 mm.
- **Insert lead-in:** CNC Kitchen says normally no chamfer. EPFL wants 0.3 to 0.5 mm, ERCF 0.4 mm.
- **Nut pocket:** 0.2 mm total as a loose start (Hubs).
- **Mid-print nut:** put the nut's top flush with a layer boundary and close over it with hanging-hole bridges, because ABS did not stick to steel: [nophead](https://hydraraptor.blogspot.com/2014/03/buried-nuts-and-hanging-holes.html) [test].
- **Washers:** spread load with flanged screws or washers (Stratasys Direct). No sizing rule was found.

### Printed threads

| Topic | Article | Others |
| --- | --- | --- |
| Smallest | M8 | M5: Hubs. M6: JLC3DP. Holes over 3.8 mm: Stratasys Direct |
| Form | none | Rounded ACME: Stratasys Direct. 60° trapezoid at 3.5 or 5 mm pitch, usable at 0.3 mm layers: [CustomThreads](https://github.com/BalzGuenat/CustomThreads) [opinion]. Teardrop and blunt-start options: [BOSL2](https://github.com/BelfrySCAD/BOSL2/wiki/threading.scad) |
| Clearance | none | BOSL2 examples use `$slop` of 0.05 to 0.2. Its [calibration part](https://github.com/BelfrySCAD/BOSL2/wiki/constants.scad) finds yours |

### Clips, hinges, joints, gears, text

- **Clips:** root fillet at least 0.5 × thickness, width at least 5 mm, tapered arm, lugs to carry shear (Hubs). For a plain cantilever, strain = 1.5 × thickness × deflection ÷ length² ([JLC3DP](https://jlc3dp.com/blog/3d-printed-snap-fit-design), citing Bayer) [doc].
- **Allowable strain is disputed.** [Fictiv](https://www.fictiv.com/articles/how-to-design-snap-fit-components) lists 4 to 8% for PLA. [Hackaday](https://hackaday.com/2022/11/11/oh-snap-3d-printing-snapping-parts-without-breakage) quotes about 8% as PLA's *breaking* elongation. Do not design to Fictiv's figure.
- **Living hinge:** 0.4 to 0.6 mm and at least two layers. [Hubs'](https://www.hubs.com/knowledge-base/how-design-living-hinges-3d-printing/) FDM example lasted 25 cycles.
- **Flexure:** three layers thick, 1.5 mm long, about 6° of travel: [OpenFlexure](https://build.openflexure.org/openflexure-delta-stage/v1.2.3/pages/stage_geometry_notes.html) [doc].
- **Dovetail:** BOSL2 defaults to a 1:6 slope, with optional taper and chamfer, and puts `$slop` on three faces.
- **Alignment pins:** 0.5 mm undersize (Melbourne). Markforged prefers metal dowels.
- **Glue:** no guide gave an area. Prusa advises clean, lightly sanded faces and pegs.
- **Lids:** lips and lugs at least 5 mm wide, 0.5 mm around contents, 1 mm per side around ports (Hubs). Formlabs allows [1.5 to 2 mm](https://formlabs.com/stories/designing-snap-fit-enclosures) around a PCB in FDM.
- **Gears:** avoid undercut. Standard teeth need 17 at 20° pressure angle, and 14 is tolerable ([BOSL2](https://github.com/BelfrySCAD/BOSL2/wiki/gears.scad)). [HowToMechatronics](https://howtomechatronics.com/how-it-works/how-to-3d-print-gears-the-ultimate-guide/) ran modules 1.5 and 2.5 with −0.15 mm expansion [test].
- **Text:** the article gives 0.6 mm strokes, 0.5 mm deep. Markforged allows 0.5 mm engraved and 0.8 mm raised strokes, 0.2 mm deep. JLC3DP wants 1.0 × 1.0 mm. Stratasys Direct says 16 pt bold flat and 10 pt bold upright in 2015, 24 pt or more in 2025. No sourced colour-change text rule was found.

## Standards

- **[VDI 3405 Part 3.4](https://www.dinmedia.de/en/technical-rule/vdi-3405-blatt-3-4/340144243)** (December 2021) is the one that fits. Its [contents](https://www.din.de/en/wdc-beuth:din21:340144243/toc-3264075/download) list minimum holes, walls, gaps, cylinders, overhangs and moving clearances for material extrusion. Values are paywalled [standard, unread].
- **ISO/ASTM 52911** is a powder-bed series. [Part 3](https://www.iso.org/standard/81137.html) covers electron-beam metal, not FDM [standard, unread].
- **[ISO/ASTM 52902](https://www.iso.org/standard/79683.html)** defines test artefacts for judging a machine, not limits for parts [standard, unread]. **ISO/ASTM 52910** is general design guidance [standard, unread].

## Disagreements with the article

Ranked by effect on tool holders, enclosures and organisers.

1. **±0.1 mm per surface is optimistic for unknown printers.** Hubs allows ±0.5 mm. Use looser fits, or adjustment, in shared designs.
2. **Test prints for fit.** The article discourages tuning dimensions by test print because it ties the design to one printer. Markforged, Prusa, BOSL2 and Florida recommend them. Both hold if clearance is one named parameter, tuned locally and published with a coupon.
3. **A single 0.3 mm print-in-place gap.** Others range from 0.2 to 0.8 mm, and the sources that separate Z count it in layers.
4. **Living hinges "absolutely" flat on the bed.** Hubs recommends printing them upright so each layer runs across the bend. Neither shows a side-by-side test.
5. **Circular holes.** The article's seam teardrop fixes seam position, not undersize. Polyholes address undersize and give the seam corners.
6. **Ribs and cut-outs.** The article favours fat shapes over ribs. Stratasys Direct agrees for solid parts but adds ribs against warping in thin walls and gussets on bosses. Use ribs on thin bins and lids, not to lighten blocks.
7. **Printed threads from M8.** Hubs and JLC3DP go to M5 or M6.
8. **The overhanging counterbore's origin is not wholly unclear.** nophead published the method in March 2014. In the comments, whosawhatsis describes an earlier version for RepRap Wallace pulleys.

## Topics the article lacks

Ranked by usefulness for the same parts.

1. **Elephant's foot.** It spoils sliding fits, lids and anything that seats on its first layer. Chamfer bed edges, including hole mouths.
2. **Separate XY and Z clearances, by fit type.** See the tables above.
3. **Minimum sizes.** Walls in whole line widths, pins, slots and bridge spans.
4. **Fillets at the base of walls, pins, bosses and clips.** The article covers corners in general. Hubs and Markforged name these spots. A [student study](https://commons.erau.edu/pr-discovery-day/2024/presentations/50) suggests perimeters following a notch reduce its effect [paper, abstract only].
5. **Lead-ins.** Chamfer pegs, sockets and slots on both parts. Florida rates them among the most effective tools. They also hide first-layer flare.
6. **Creep.** Hubs warns that constant load weakens clips, so they should rest unstressed. By extension, watch clamps, loaded hooks and screw preload. No usable long-term load figure was found. Service temperature is also absent; see the materials note.
7. **Screw bosses, pilot holes, insert walls and washers.** The article names the methods without sizes.
8. **Tolerance stack-up.** No guide treated it well. Working rule [opinion, mine]: locate from one datum face, give one feature the close fit and leave the rest loose. For a row of pockets, dimension from one end.
9. **Inside corners for square inserts.** Nozzles round them. Florida adds corner reliefs.
10. **Parameters and export.** Name clearance, wall, line width and layer height. Hubs suggests 0.01 mm deviation and 1° for meshes. STL carries no units, so prefer 3MF or STEP. At 0.05 mm deviation a 20 mm circle has only about 32 sides (calculated here).
11. **Watertight parts.** Prusa advises [3 to 4 perimeters](https://help.prusa3d.com/article/watertight-prints_112324) [doc]. In a [PLA test](https://reference-global.com/download/article/10.2478/bipcm-2025-0023.pdf), 96 to 102% flow with 0.64 to 0.80 mm lines held water, 0.40 mm lines leaked, and leaks clustered at the seam [paper]. Prusa found [lids and seals](https://blog.prusa3d.com/watertight-3d-printing-part-2_53638/) the hard part [test].
12. **Wear and repair.** Markforged puts metal pins or bushings at wear points and splits worn areas into replaceable parts.
13. **Touch and child safety.** ERCF fillets handled edges by 0.5 to 1.0 mm [opinion]. US rules ban toys for under-threes that fit wholly inside the [small-parts cylinder](https://www.law.cornell.edu/cfr/text/16/1501.4), including pieces that break off [standard]. The federal [sharp-edge test](https://www.law.cornell.edu/cfr/text/16/1500.49) covers only metal and glass.
14. **Finishing allowance.** Print critical bores undersize and drill (Hubs, UltiMaker), with enough perimeters that the drill stays out of infill. No sanding or paint allowance was found.

## Not reached

Xometry, ISO pages, Louisville's cheat sheet and the SPIROL reprint refused access. Adam and Zimmer's design-rule paper is paywalled. No Bambu Lab page on general part design, and no Voron CAD guideline, was found. ERCF is a separate community project. The [Markforged guide](https://ase.au.dk/fileadmin/www.ase.au.dk/Filer/Laboratorier_og_vaerksteder/Komposit-lab/3D_Print/Composites_Design_Guide_V1-2.pdf) was read from a university mirror, version 1.2.
