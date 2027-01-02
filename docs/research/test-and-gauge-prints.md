# Which prints tune a setting, and which measure the world?

Web survey, 20 December 2026. Nothing here was downloaded or printed. The bundled-model lists were read from the two slicer installs on this workstation.

A later link check confirmed the Printables and reference links and could not reach MakerWorld. See the [source list](../guides/print-sources.md) for status, authors and licences, and the [tuning](../guides/tuning-prints.md) and [gauge](../guides/gauge-prints.md) guides for how to use each print. Rows that point to MakerWorld still rest on search summaries.

## Prints that find a setting

### Already in the slicer

The [OrcaSlicer calibration guide](https://www.orcaslicer.com/wiki/guides/calibration_guide) gives an order in which each test builds on the last. The first five are repeated per filament. The rest tune the machine and are repeated after hardware changes.

| Order | Test | What you read off the print | Snapmaker Orca 2.4.2 | OrcaSlicer 2.5.4 |
| --- | --- | --- | --- | --- |
| 1 | [Temperature](https://www.orcaslicer.com/wiki/calibration/temp_calib.html) tower | Best-looking band gives nozzle temperature | yes | yes |
| 2 | [Max volumetric speed](https://www.orcaslicer.com/wiki/calibration/volumetric_speed_calib.html) | Height where the surface fails, less a 10 to 20% margin | yes | yes |
| 3 | [Pressure advance](https://www.orcaslicer.com/wiki/calibration/pressure_advance_calib.html) | Sharpest corner or cleanest line | yes | yes |
| 4 | [Flow ratio](https://www.orcaslicer.com/wiki/calibration/flow_ratio_calib.html) | Smoothest top surface among numbered tiles | yes | yes |
| 5 | [Retraction](https://www.orcaslicer.com/wiki/calibration/retraction_calib.html) tower | Height where stringing stops | yes | yes |
| 6 | [Cornering](https://www.orcaslicer.com/wiki/calibration/cornering_calib.html) | Jerk or junction deviation before corners degrade | no | yes |
| 7 | [Input shaping](https://www.orcaslicer.com/wiki/calibration/input_shaping_calib.html) | Height with least ringing gives frequency, then damping | yes | yes |
| 8 | [VFA](https://www.orcaslicer.com/wiki/calibration/vfa_calib.html) | Speeds that show vertical fine artifacts | yes | yes |
| 9 | [Adaptive pressure advance](https://www.orcaslicer.com/wiki/calibration/adaptive_pressure_advance_calib.html) | PA at several flows and accelerations | not checked | not checked |
| last | [Tolerance](https://www.orcaslicer.com/wiki/calibration/tolerance_calib.html) | Tightest hexagon hole (0.0 to 0.4 mm) a 6 mm Allen key enters | handy model | handy model |

The yes and no columns reflect the `calib` and `handy_models` folders in each Flatpak. Both also bundle a string test, the Kickstarter and Autodesk FDM assessment, an Orca cube, the Voron design cube and a Benchy as handy models. The input shaping page recommends the printer's own accelerometer routine where one exists.

### Downloads for what the slicer lacks

| Setting | Print | Notes |
| --- | --- | --- |
| Ironing flow and speed | [Speed and flow grid](https://www.makerworld.com/en/models/2249988) | 10 to 25 mm/s against 5 to 20% in one print |
| Ironing flow, line spacing and speed | [Parametric test matrix](https://www.printables.com/model/175221-parametric-ironing-calibration-test-matrix) | Ready 2 × 2 and 3 × 3 blocks with modifier bodies, or generate your own. Flow and spacing first, speed second |
| Ironing on curved tops | [Complex surface calibration](https://makerworld.com/en/models/1274053-ironing-calibration-for-complex-surface) | For tops that are not one flat rectangle |
| First layer, live adjust | [Calibration strip](https://printables.com/model/105404-calibration-strip-for-simple-live-zfirst-layer-cal/comments) and [high visibility bed test](https://www.printables.com/model/118895-first-layer-calibration-bed-level-test-high-visibi) | Long or open layouts leave time to change Z offset while printing |
| First layer, whole bed | [Universal five squares](https://printables.com/model/611091-universal-first-layer-test), [parametric squares](https://www.printables.com/model/50256-parametric-first-layer-calibration-test-live-adjus) | The parametric one sizes to the bed |
| First layer, what good looks like | [First layer examples](https://printables.com/model/259440-first-layer-examples) | Reference for reading the result |
| Elephant foot | [Light-through-holes test](https://www.printables.com/model/843430-elephant-foot-compensation-test-that-really-works) | Print at zero compensation, read the smallest hole that shows light |
| XY hole and contour | [X-Y compensation tool](https://makerworld.com/fr/models/129893-x-y-compensation-tool) | Measure with calipers above the first layers. Do this before elephant foot |
| Fit by joint type | [Multi-type tolerance test](https://makerworld.com/en/models/137989), [bearing, round and square fit](https://makerworld.com/en/models/3504653) | Print-in-place and assembled fits in XY and Z. 608 bearing, 15 mm round and square at +0.05 to +0.25 mm |
| Support top Z distance | [Supports calibration test](https://www.printables.com/model/1433060-supports-calibration-test) | Five copies at 0.2 to 0.3 mm, for six support styles and six layer heights. Values that are not a multiple of the layer height get rounded |
| Seam and scarf seam | [Scarf seam guide and plate](https://printables.com/model/783313-better-seams-an-orca-slicer-guide-to-using-scarf-s), [Seam Test 3](https://makerworld.com/en/models/422555) | Presets were tuned on a Bambu X1C. Wiki advises scarf joints below 100 mm/s. A [Snapmaker forum thread](https://forum.snapmaker.com/t/scarf-seam-on-u1-snapmaker-orca/41694) covers the U1 |
| Heat-set insert holes | [Insert calibration block](https://makerworld.com/models/1794818) | Four hole sizes each for M2 to M8. Compare with the [Accu hole chart](https://accu-components.com/us/p/488-threaded-insert-hole-size-charts-for-3d-printing-pla-petg-resin) |
| Captured nuts | [Nut and screw capture gauge](https://www.printables.com/model/95749-nut-and-screw-capture-gauge) | Four hexagon offsets per nut size. One copy per nozzle size |
| Overhang, bridge, stringing at once | [All-in-one printer test](https://printables.com/model/848872-tiny-tester), [compact torture test](https://makerworld.com/models/1206925) | A quick health check, not a single-setting tuner |
| Scale and skew | [Calilantern](https://www.fabbaloo.com/news/design-of-the-week-calilantern) from Vector 3D | Paid, about US$13. Caliper readings go into a calculator for X and Y scale and skew in three planes. The same shop's Califlower covers XY only |
| Colour change purge | [Purge calibration stacks](https://thangs.com/m/856117), [flush test prints](https://www.printables.com/model/318506-bambu-lab-ams-test-prints-16-colours) | Written for single-nozzle systems. No toolchanger equivalent turned up |

Two generators cover firmware-level tuning outside a slicer: [Ellis' pressure advance pattern tool](https://ellis3dp.com/Pressure_Linear_Advance_Tool) with the [Print Tuning Guide](https://ellis3dp.com/Print-Tuning-Guide/), and the [Teaching Tech calibration site](https://teachingtechyt.github.io/calibration.html).

### U1 notes

- Toolhead alignment is a touchscreen routine, Settings > Device Calibration > Multi-toolhead Offset Calibration. Snapmaker's [misalignment guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/multi-color_misalignment) says to clean the nozzles first. Prusa publishes a [printed check for the XL](https://help.prusa3d.com/article/multi-tool-manual-calibration-xl_470560). No printable equivalent for the U1 turned up.
- Grid tests such as ironing matrices usually carry their settings as per-object overrides inside a Bambu Studio 3MF. An STL of the same model loses them. Whether Snapmaker Orca opens these projects with overrides intact is untested here. See [3MF project contents](3mf-projects.md).

## Prints that measure things

A printed gauge inherits the printer's error. Run the tolerance and XY compensation tests first, then check a new gauge against a known drill shank, fastener or caliper reading.

| Measures | Print | Notes |
| --- | --- | --- |
| Corner radius, inside and outside | [Radius gauge set](https://www.printables.com/model/540676-radius-gauge-set) | R1 to R15 in 1 mm steps, then to R30 in 5 mm steps |
| Corner radius, with a home | [Radius and fillet gauge](https://www.printables.com/model/436321-radiusfillet-gauge) | R1 to R20 both ways on M3 screws. Links a Gridfinity holder |
| Corner radius, fine steps | [R0.5 to R25 in 0.5 mm steps](https://makerworld.com/models/1175861) | |
| Corner radius, metric and inch | [Dual-unit set](https://printables.com/model/605551-radius-gauge-set) | |
| Chamfer | [Inner and outer chamfer gauge](https://makerworld.com/de/models/1496642-chamfer-gauge-tool-inner-outer) | 45°, 1 to 25 mm |
| Metric screw diameter and length | [Screw measuring device](https://www.printables.com/model/38356-metric-screw-measuring-device-m225345-4-50mm) | M2 to M5, 4 to 50 mm. Assumes coarse pitch |
| Metric nuts and bolts, wider range | [M2 to M22 tool](https://makerworld.com/models/2134669) | Lengths to 150 mm. Nut gauges for ISO 4032 and DIN 934 |
| Inch fasteners | [Inch tool for screws, nuts, heads and wrenches](https://www.printables.com/model/345844-inch-measuring-tool-for-screws-nuts-bolt-heads-wre) | UNC and UNF. The author has a metric version |
| Both systems | [Metric and imperial screw tool](https://www.printables.com/model/367413-metric-and-imperial-screw-measurement-tool), [Threadmaster Pro](https://makerworld.com/models/1003222) | The second adds BSP, a 100 mm rule and spanner sizes |
| Thread by fit | [Metric thread chart M2 to M10](https://www.printables.com/model/61525-metric-thread-checking-chart-m2-m10) | Printed threads with 0.1 mm clearance |
| Thread pitch | [Metric thread comb](https://printables.com/model/801179-metric-thread-comb) | The author warns that pitches under 1.0 mm may print poorly |
| Metric screw size card | [Würth gauge](https://www.printables.com/model/774729-wurth-metric-thread-gauge) | From the fastener maker. Identifies size, not pitch |
| Hex keys and sockets | [Hex gauge](https://makerworld.com/en/models/535932-hex-gauge) | |
| Hole and drill diameter | [Hole gauge](https://www.printables.com/model/1240722-hole-gauge), [drill gauge card](https://www.printables.com/model/643060-drill-gauge-card-1-13-mm) | 0.1 to 10 mm in 0.1 mm steps. Card covers 1 to 13 mm |
| Slot and sheet thickness | [Thickness gauge](https://www.printables.com/model/1242006-thickness-gauge) | 0.5 to 10 mm in 0.5 mm steps |
| Round stock, cable and pipe | [Radius gauge for rods and holes](https://makerworld.com/en/models/2329271-radius-gauge), [pipe step gauge](https://makerworld.com/models/1632387) | 2 to 18 mm. Step gauge is marked in DN pipe sizes |
| Wire size | [Card-size wire gauge](https://www.printables.com/model/1387960-credit-card-metric-wire-size-gauge), [mm² gauge](https://www.printables.com/model/673905-wire-gauge-in-mm2) | Metric cross-section, 5 to 70 mm² and 1 to 70 mm². An [AWG 0 to 30 gauge](https://www.stlfinder.com/model/wire-gauge-oGxFoV1i/2432676) exists on an aggregator |
| Shape of an uneven wall | [Contour scribing tool](https://www.printables.com/model/898608-contour-gauge-duplicator-100-printable) | Transfers the line with a pencil. Not a pin comb. Takes a 608 bearing or a printed substitute |
| Centre of round or square stock | [Centre finder](https://www.printables.com/model/181393-center-marker-finder-gauge-template-90-45-degree-s) | To about 150 mm. Doubles as a 90° and 45° square |
| Angle | [Mini fixed angle gauge](https://makerworld.com/en/models/141778-mini-fixed-angle-gauge), [transfer bevel](https://www.finewoodworking.com/2023/05/03/3d-printed-transfer-bevel) | Fixed 20° to 90° steps. The bevel copies an arbitrary angle |
| Mixed kit | [Printable "Precision" Measuring Tools](https://makerworld.com/en/models/61960-printable-precision-measuring-tools) | Feeler, hole and fillet gauges, rules and calipers in mm and inch |
| Gridfinity units | [Gridfinity ruler](https://www.printables.com/model/1142386-gridfinity-ruler), [height tool](https://printables.com/model/458001-gridfinity-height-tool) | 42 mm and 7 mm steps for drawers and items. A 6.5-unit version suits a 220 mm bed |
| Scale in a photo | [Tool to SVG calibration mat](https://thangs.com/m/1510915), [photo scale reference](https://makerworld.com/models/2455064) | For tracing tool outlines into CAD. Shoot straight down from a distance |

## Unknowns

- Whether the 18 MakerWorld listings are live, and their licences. The site refuses automated requests.
- Whether printed thread, pitch and wire gauges are fine enough to trust from a 0.4 mm nozzle. Search turned up user reports but no measured accuracy.
- No printable O-ring, washer or taper gap gauge was found. A further search would be needed.
- Purge and bleed tests for a toolchanger, where colour changes do not flush a shared nozzle.
