# What the article's own sources say

2 January 2027 · Source article: [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/) (Rahix, 4 May 2025)

This note follows the article's citations and checks them against its rules. Nothing here was printed or tested locally.

Evidence tags:

- **[test]** measured, method described
- **[doc]** vendor or project documentation
- **[opinion]** experienced practitioner, no data
- **[unread]** could not be opened

**No cited YouTube video was reviewed.** YouTube served no captions. Entries say what was read instead: the author's article, the video description or a third-party write-up. Most tests used one printer and few samples, so trust ratios over absolute loads.

## Orientation and strength

- **R1.1, the "3 times" figure.** The cited [My Tech Fun video](http://www.mytechfun.com/video/49) tests printed bolts, not general parts: M10 and M6 PLA, 0.4 mm nozzle, 0.15 mm layers, 5 perimeters, 100% infill, 220-225 °C. The rig stopped at 140 kg and the M10 pull test did not break, so M6 bolts were added. The page gives no results, so the ratio is unconfirmed. [unread]
- **R1.1, better number: about 2.** PLA coupons at 0.2 mm layers reached 63 MPa flat and 31 MPa upright ([CNC Kitchen](https://www.cnckitchen.com/blog/stop-printing-flat-the-45-secret-for-stronger-parts)). [test]
- **R1.1, it depends on material.** Upright hooks kept 55% of flat strength in PLA, 46% in PETG and 29% in ASA, all Prusament on stock MK3S profiles ([comparison](https://www.cnckitchen.com/blog/comparing-pla-petg-amp-asa-feat-prusament)). [test] A ratio of 3 is still possible: Prusament's PLA sheet lists 51 MPa printed tensile yield against 17 ± 3 MPa interlayer adhesion, by different methods ([datasheet](https://www.matterhackers.com/r/xFvGl8)). [doc]
- **R1.2, R3.2, tilting.** In the same coupon test, 30°, 45° and 60° tilts gave 44, 40 and 36 MPa. The source puts 45° at 27% above upright, still well below flat. A tilted hook held no more than an upright one. [test]
- **R1.3, walls before infill.** The cited [2018 video](https://www.youtube.com/watch?v=AmEaNAwFSfI) is [unread]. A later CNC Kitchen test compared hooks of equal weight: 5 perimeters with 10% infill beat 2 perimeters with 42% by about 22% ([3ders report](https://www.3ders.org/articles/20190208-stefan-at-cnc-kitchen-experimenting-with-smart-infill-for-stronger-3d-prints.html), second-hand). [test]
- **R1.3, cost per kilogram of load.** Extra perimeters needed 0.25 m of filament per added kg of breaking load and extra infill 0.64 m. Perimeters did not make the bar noticeably stiffer; they let it bend further before breaking ([HackSpace](https://magazine.raspberrypi.com/articles/experiments-with-strong-3d-prints); material not stated). [test]
- **R1.3, limit.** In 4 × 4 mm PETG bars, going from 2 to 4 walls and from 25% to 50% infill each added about 2.7 MPa on average (our arithmetic from 16 single runs, [UW-Madison](https://additive-mfg.me.wisc.edu/?p=2774)). Thin sections are mostly wall already. [test]
- **Wall thickness matters more than wall count.** Upright hooks, 20% infill, three per setting: 2 perimeters at 100% width failed at 20 kg, 4 at 100% at 33 kg, 2 at 200% at 39 kg. Layer adhesion peaked near 150% width ([extrusion width](https://www.cnckitchen.com/blog/the-effect-of-extrusion-width-on-strength-and-quality-of-3d-prints)). With walls matched, 0.4 and 0.8 mm nozzles performed the same ([nozzle test](https://www.cnckitchen.com/blog/big-nozzles-how-do-they-make-your-3d-prints-stronger), 23 samples). [test]
- **Standard profile.** With a 0.4 mm nozzle, PLA hooks were similar from 0.05 to 0.2 mm layers. Upright hooks at 0.3 mm held about half, and at 0.4 mm almost nothing. Keep strong parts at or below half the nozzle diameter ([layer height](https://www.cnckitchen.com/blog/the-influence-of-layer-height-on-the-strength-of-fdm-3d-prints)). [test]

## Holes and fits

- **Printed holes shrink by different amounts.** About 0.1 mm undersize on one Prusa with Prusament PLA ([insert comparison](https://www.cnckitchen.com/blog/threaded-inserts-for-3d-prints-cheap-vs-expensive)) and 0.25 mm on a CORE One L with PolySonic PLA ([hole test](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong)). The second exceeds the article's ±0.1 mm per surface on a diameter. Bears on the tolerance section and R2.7. [test]
- **Shrinkage is a material property.** 0.35% PLA, 0.4% PETG, about 0.7% ABS and ASA. Compensate per material, not with steps/mm ([calibration](https://www.cnckitchen.com/blog/calibration-cubes-are-bad-this-is-how-you-calibrate-your-3d-printer)). The article mentions shrinkage without numbers. [test]
- **Goldilocks arrays.** [Hackaday](https://hackaday.com/2020/06/09/finding-perfect-part-fits-with-the-goldilocks-approach-and-openscad/) describes printing many sizes and keeping the best. No data; the answer applies to one printer. [opinion]
- **R2.9, crush ribs.** [Hackaday's report](https://hackaday.com/2020/10/15/adding-crush-ribs-to-3d-printed-parts-for-a-better-press-fit/) explains the idea but gives no rib count, interference or retention force. The article's 0.2 and 0.4 mm are its author's own. Commenters warn that a bearing then rests only on the ribs. [opinion]
- **R2.8, R2.9, reuse.** In plain round PETG seats (25.8 mm bore, 608 bearing listed as 26 mm OD, 0.2 mm layers, 20% gyroid), insertion force fell from about 600 to 400 N on the second cycle and extraction from about 300 to under 250 N ([Tribology in Industry 2025](https://scidar.kg.ac.rs/bitstream/123456789/22638/1/M24-JovanovicPesic-Tribology%20in%20industry.pdf)). Reuse costs grip, but a round fit did work. A standard 608 is 22 mm OD, so do not copy the sizes unchecked. [test]
- **R2.10, grip fins.** The cited [Slant 3D video](https://www.youtube.com/watch?v=yzg_NXM-NRs) is [unread]. A BOSL2 contributor says constant-thickness fins concentrate strain at the root, where PETG can take a permanent set, and prefers the tapered fins of Slant 3D's later design ([pull request](https://github.com/BelfrySCAD/BOSL2/pull/1783)). [opinion]
- **Gap under a flexible fin.** At least 0.3 mm so the slicer does not close it, at most about 0.5 mm ([third-party notes](https://weavingwords.pages.dev/notes/2026-05-21_how-to-design-a-print-with-perfect-tolerance-every-time/) made from a later Slant 3D video's captions). Also bears on R4.8. [opinion]

## Supports and bridging

- **R3.6, sequential bridging.** OpenFlexure's [code comments](https://gitlab.com/openflexure/openflexure-microscope/-/raw/master/openscad/libs/utilities.scad) give a recipe for a hole above a void. Start with a slot across the full void, so every bridge line has two ends. Next leave a square, bridging across the slot. Then fill the corners over further layers until round. [doc]
- **R3.6, keep bridges straight.** The project reworked roofs that were not straight, complete bridges, although they had printed acceptably ([merge request 335](https://gitlab.com/openflexure/openflexure-microscope/-/merge_requests/335)). [doc]
- **R3.1, test first.** It publishes a 5 g leg print for checking bridges and warns that slicer supports damage the mechanism. Settings: PLA, 0.4 mm nozzle, 0.2 mm layers ([printer test](https://build.openflexure.org/openflexure-microscope/v7.0.0-beta6/high_res_microscope/test_your_printer.html)). [doc]
- **R3.2, diagonal printing.** The cited [video](https://www.youtube.com/watch?v=8TIhkxQNINY) is [unread]. [Hackaday's report](https://hackaday.com/2024/02/02/an-alternative-orientation-for-3d-printed-enclosures/) of a related Slant 3D video recommends 45° enclosures, held by a thin designed fin joined with small sprues. [opinion] CNC Kitchen's tilted coupons failed whenever loose slicer supports were used: the part curled, released and was hit by the nozzle. Cutting a small flat and adding a brim worked ([same test](https://www.cnckitchen.com/blog/stop-printing-flat-the-45-secret-for-stronger-parts)). [test]

## Flexures, clips, hinges and bearings

- **R4.3, R4.4, worked numbers.** OpenFlexure's flexures were 0.72 mm thick, 1.5 mm long and 4 mm wide, limited to 6°. Estimated peak strain is thickness × angle (radians) ÷ (2 × length), about 2.4%, which the authors call close to yield for PLA and ABS ([paper](https://arxiv.org/pdf/1509.05394v2)). Current code uses 0.75 mm and calls it [well tested in PLA](https://gitlab.com/openflexure/openflexure-microscope/-/raw/master/openscad/libs/microscope_parameters.scad). [doc]
- **R4.2, orientation.** The same paper keeps hinge axes horizontal, because layers can be thinner than an extrusion is wide. [doc]
- **Living hinges: material decides.** Mean 180° folds to failure, five samples each: PLA 163, nylon 199, PETG 857, PP about 1.07 million, TPU over 2 million without failure. Hinges were pre-flexed ten times at 80 °C ([UTEP study](https://utw10945.utweb.utexas.edu/sites/default/files/2016/188-Balderrama-Armendariz.pdf)). In its PLA pre-test, the XYZ orientation with 0° raster lasted longest, at 208 folds. [test]
- **Living hinges: geometry.** Hubs suggests 0.4-0.6 mm and at least two layers, and shows an FDM hinge that lasted 25 cycles ([guide](https://www.hubs.com/knowledge-base/how-design-living-hinges-3d-printing/)). It often prefers building the hinge upright, which conflicts with the article's flat-on-bed advice. [doc]
- **Cited hinge videos.** [Engineers Grow](https://www.youtube.com/watch?v=E2CqXgaQsyI), now listed as Ultimate Tool Changer, says in its description that thin hinges can last hundreds of cycles. Its data and [Slant 3D's](https://www.youtube.com/watch?v=TiEyFle6lTM) are [unread].
- **Printed bearings.** The [Positive Altitude video](https://youtu.be/0KhV6JW2sHg) is [unread]; its parts list uses 4 mm steel balls. One builder's wire races stuck occasionally until they added a ball cage ([Hackaday](https://hackaday.com/2021/12/13/adding-wire-races-improves-3d-printed-bearings/)). [opinion]
- **R4.1, zip ties.** The [video description](https://www.youtube.com/watch?v=qgt9P6jsyaY) says Zip Tie City tests whether your printer manages every channel orientation. Channel sizes were unavailable: Printables blocked access. [unread]

## Threads and fasteners

M3 results from CNC Kitchen, all at 100% infill:

| Method | PLA pull-out | PETG pull-out | PETG torque limit |
| --- | --- | --- | --- |
| Screw straight into plastic | 142 kg | 118 kg | 1 Nm |
| Ruthex heat-set insert | 181 kg | 119 kg | 3 Nm |
| Cheap straight-knurl insert | 39 kg | not tested | not tested |
| Helicoil | not tested | 120 kg | 1 Nm |
| Nut in side slot | not tested | 86 kg | 2 Nm |
| Nut in pocket underneath | not tested | 166 kg | 2 Nm |

Sources: [PLA, 0.15 mm layers, 2.7 mm hole for the direct screw](https://www.cnckitchen.com/blog/threaded-inserts-for-3d-prints-cheap-vs-expensive); [PETG, 4 perimeters, three pull-out samples each](https://www.cnckitchen.com/blog/helicoils-threaded-insets-and-embedded-nuts-in-3d-prints-strength-amp-strength-assessment). [test]

- **R5.3, R5.5.** An insert mainly buys torque margin and reuse. In PETG it added no pull-out strength.
- **R5.6.** Nut direction matters: the side slot held about half as much as the pocket underneath. Sanladerer also reports cracks at slots ([article](https://toms3d.org/2025/01/14/a-better-way-to-add-threads-to-your-3d-prints/)). [opinion]
- **Preload.** 1 Nm on M3 is over 1,500 N by calculation, enough for most printed joints (same PETG test).
- **R5.5, hole size.** For a 4.0 mm nominal M3 insert, 4.2 mm in CAD seated cleanly with about 90% of peak strength; strength drops sharply if much larger. Nearly 50 samples, PLA. Start 0.2-0.3 mm over nominal and check with an insert ([hole test](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong)). [test]
- **R5.5, installation.** Iron 10-20 °C above print temperature, melt in 90%, then press flush and hold. Blind holes about 1 mm deeper than the insert; straight, normally no chamfer ([guide](https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts)). [doc]
- **R5.4, rib threads.** Sanladerer's article uses three ridges in a slightly oversized hole, with one ridge pointing straight down when the hole is horizontal. He uses them up to M5, then printed threads. His scores are star ratings, not measurements. He melted out about a third of his power-tapped PETG threads (R5.3). [opinion]
- **R5.1, threadlocker.** Henkel does not normally recommend Loctite 243 on plastics, citing stress cracking in thermoplastics ([datasheet](https://datasheets.tdx.henkel.com/LOCTITE-243-SG-en_GL.pdf)). [doc]

## Bed adhesion

- **R3.8, R3.9.** The cited Slant 3D videos on [bed contact](https://www.youtube.com/watch?v=SZwXREFoWKA) and [mouse ears](https://www.youtube.com/watch?v=MCcFMDv_4eo) are [unread]. Their descriptions frame the advice around automatic ejection and print-farm labour.

## Appearance

- **R2.4, seams.** PrusaSlicer's Nearest and Aligned modes look for a concave, non-overhanging vertex first, then a convex one ([seam position](https://help.prusa3d.com/article/seam-position_151069)). [doc]
- **R6.2.** The [Teaching Tech video](https://youtu.be/8dhFhU7Nl_0) on shadow lines is [unread].
- **R6.3, texture.** Fuzzy skin moves wall points both inward and outward by up to the set thickness, so keep it off mating faces ([Prusa](https://help.prusa3d.com/article/fuzzy-skin_246186)). [doc]
- **R6.4, R6.5, text.** Notes from another Slant 3D video agree: engrave on side walls, 0.25-0.5 mm deep, at least 3 mm tall ([third-party notes](https://weavingwords.pages.dev/notes/2026-05-21_how-do-design-text-for-mass-production-3d-printing/)). [opinion]

## Vase mode

- **R7.1, direction matters.** The [article version](https://www.cnckitchen.com/blog/texturing-3d-prints-in-ideamaker-for-strength) of the cited video shows horizontal lines stiffening a cylinder most, while vertical lines best prevented warping in a PETG cube. Some patterns reduce stiffness. No figures given. [opinion]
- A later post says circumferential stripes made a vase cylinder almost ten times stiffer, without describing the method ([BumpMesh](https://www.cnckitchen.com/blog/stop-using-fuzzy-skin-i-made-something-better)). [opinion]
- The [4ming handbook](https://4ming.de/de/forming-handbuch/leichtbau-durch-sicken-fachbuch) needs JavaScript; only its contents list loaded. [unread]

## Rules the sources support

- R1.1 in direction; R1.3 for breaking strength.
- R2.4 in PrusaSlicer. R2.9's single-use limit, by analogy with round press fits.
- R3.6, R4.3 and R4.4, through OpenFlexure.
- R5.5 for reuse and torque. R7.1 if the bead direction suits the load.

## Rules the sources weaken or contradict

- **R1.1:** use about 2 for PLA, more for ASA, instead of a universal 3.
- **R1.3:** more walls do not guarantee stiffness, and the advantage fades in thin sections.
- **R5.1:** choose mechanical locking, or test the adhesive on the actual plastic.
- **R5.5:** "much stronger than plastic threads" holds for torque, not reliably for pull-out. Insert design matters.
- **R5.6:** a side-slot nut was the weakest option in the PETG pull-out test.
- **R2.8:** the absolute ban on round interference holes has no cited evidence.
- **R3.8:** production advice, not a general rule.

## Useful things the article left out

- Flexure strain formula and working dimensions.
- Living-hinge life by material: PP or TPU for real use, PLA for prototypes.
- Layer height limit, and wider extrusions for strength.
- Shrinkage by material, plus hole compensation.
- Insert hole sizing and installation.
- Tilted parts need rigid designed supports or a brimmed flat.
