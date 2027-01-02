# Sources for the test and gauge prints

Link check and download status for every model in the [tuning](tuning-prints.md) and [gauge](gauge-prints.md) guides, 20 December 2026.

## Result

| Group | Links | Outcome |
| --- | --- | --- |
| OrcaSlicer wiki, Ellis, Teaching Tech, Snapmaker, Prusa, Fabbaloo, Fine Woodworking | 19 | All answered 200 |
| Printables models | 31 | 30 confirmed through the site's public API with title, author and licence. One has been removed |
| Thangs models | 2 | Both pages read |
| MakerWorld models | 18 | Not checked. The site answered 403 to every automated request |
| Accu chart, STLFinder page | 2 | Not checked. Both answered 403 to automated requests |

A 403 here means the site refuses scripts. It says nothing about whether the page exists. All 20 unchecked addresses came from a search index on the same day, so they probably open in a browser.

Corrections made to the survey:

- The Printables ironing test "Flow/Speed/Line Spacing" (model 896635) no longer exists. The parametric matrix covers the same three variables.
- The elephant foot test now links to its Printables page. The earlier link was a mirror.
- The parametric first layer test and the Calilantern review now use their current addresses.
- The Würth gauge identifies screw size, not pitch. The contour gauge is a scribing tool, not a pin comb.

## Downloads

No third-party model has been downloaded.

- **Printables** issues a download link only after a human verification step in the browser. The API returned `turnstile_verification_failed`.
- **MakerWorld** refuses automated requests outright, and downloads there need a signed-in account.
- **Thangs** pages show a download button. Its restricted-licence models and sign-in requirement were not tested.

These are deliberate controls, so the files need to be fetched by hand in a browser. Save each model's archive under `workspace/library/downloads/test-and-gauge-prints/<site>-<id>/`. That folder is ignored by git. Keep the original archive intact beside anything extracted.

The models that ship with the slicers need no download:

| Location | Contents |
| --- | --- |
| Snapmaker Orca 2.4.2, Calibration menu | Temperature tower, flow, pressure advance, retraction, max volumetric speed, input shaping, VFA |
| OrcaSlicer 2.5.4, Calibration menu | The same, plus cornering |
| Both, Add Handy Model | Orca tolerance test, string hell, Kickstarter and Autodesk FDM test, Orca cube, Voron design cube, Benchy |

## Printables

Confirmed through `api.printables.com` on 20 December 2026. "Take" lists the files worth fetching. Skip bundled `.gcode`, which is for other printers.

| Model | Author | Licence | Updated | Take |
| --- | --- | --- | --- | --- |
| [Parametric ironing calibration test matrix](https://www.printables.com/model/175221-parametric-ironing-calibration-test-matrix) | Xavier Faraudo | CC-BY-NC | 2022-08-30 | A 2×2 or 3×3 matrix STL with its matching modifier STLs, the tutorial PDF and the `.scad`. 123 STLs in all |
| [Calibration Strip for simple Live Z/First Layer calibration](https://www.printables.com/model/105404-calibration-strip-for-simple-live-zfirst-layer-cal) | fuchsr | CC-BY-NC-SA | 2025-01-01 | `Small Live Z Strip.stl`, `Live Z Template.pdf`. Other files are sized for Prusa printers |
| [First Layer Calibration & Bed Level Test – High Visibility…](https://www.printables.com/model/118895-first-layer-calibration-bed-level-test-high-visibi) | AUGU5TO | CC-BY | 2025-05-25 | Both 3MF files |
| [Universal First Layer Test](https://www.printables.com/model/611091-universal-first-layer-test) | Szymon Wesołowski | CC-BY-NC | 2023-10-12 | The one STL |
| [Parametric First Layer Calibration Test - Live Adjust Z Test](https://www.printables.com/model/50256-parametric-first-layer-calibration-test-live-adjus) | kenweblab | CC-BY-NC-SA | 2022-04-12 | The `.scad`, or the four ready STLs |
| [First layer examples](https://www.printables.com/model/259440-first-layer-examples) | Christian Pedersen | CC-BY | 2022-08-15 | Both STLs |
| [Elephant foot compensation test (that REALLY works)](https://www.printables.com/model/843430-elephant-foot-compensation-test-that-really-works) | sbuerger | CC-BY-SA | 2024-12-24 | `EF calibration.stl` |
| [Supports Calibration Test](https://www.printables.com/model/1433060-supports-calibration-test) | Kayess Guitars | CC-BY | 2025-10-03 | The 3MF for your layer height |
| [Better Seams: An Orca Slicer Guide to Using Scarf Seams](https://www.printables.com/model/783313-better-seams-an-orca-slicer-guide-to-using-scarf-s) | Adam L | CC-BY-SA | 2024-04-23 | `TestSuite_OrcaSlicerOnly_V6.3mf`, `BaseTestObjectsOnly_NoSettings.3mf` |
| [Nut and Screw Capture Gauge](https://www.printables.com/model/95749-nut-and-screw-capture-gauge) | Rod | CC-BY | 2021-12-17 | `Metric_Nut_Capture_Gauge_R2.stl`, plus the imperial STL if wanted |
| [Tiny Tester](https://www.printables.com/model/848872-tiny-tester) | GEAR | CC0 | 2026-01-11 | `Tiny_Tester.stl` |
| [Bambu Lab AMS Test prints - 16 colours!](https://www.printables.com/model/318506-bambu-lab-ams-test-prints-16-colours) | GuyH | CC-BY | 2022-11-16 | Both 3MF files. Single-nozzle printers only |
| [Radius gauge set](https://www.printables.com/model/540676-radius-gauge-set) | ErnumseTremWege | CC-BY-NC-ND | 2023-08-01 | All 18 leaves |
| [Radius/Fillet Gauge](https://www.printables.com/model/436321-radiusfillet-gauge) | JohnMartin | CC-BY-NC-SA | 2024-06-13 | All 42 parts. Needs M3 screws |
| [Radius Gauge Set](https://www.printables.com/model/605551-radius-gauge-set) | Joshua | CC-BY | 2023-10-06 | Eight leaves and the holder |
| [Metric screw measuring device - M2/2.5/3/4/5 4-50mm](https://www.printables.com/model/38356-metric-screw-measuring-device-m225345-4-50mm) | cmh | CC-BY-NC-SA | 2023-10-01 | The STL or the sanitized STL, plus the STEP |
| [Metric and Imperial Screw Measurement Tool](https://www.printables.com/model/367413-metric-and-imperial-screw-measurement-tool) | Cowen Prints | CC0 | 2023-01-12 | All three STLs |
| [Würth metric thread gauge](https://www.printables.com/model/774729-wurth-metric-thread-gauge) | Würth | Standard Digital File | 2025-12-05 | The STL |
| [Inch Measuring Tool for Screws, Nuts, Bolt Heads, Wrenches…](https://www.printables.com/model/345844-inch-measuring-tool-for-screws-nuts-bolt-heads-wre) | DJ | CC-BY-NC-SA | 2023-02-24 | `total` for one toolhead, or `base` and `values` for two. Small versions optional |
| [Metric Thread checking chart m2 - m10](https://www.printables.com/model/61525-metric-thread-checking-chart-m2-m10) | Timo | CC-BY-NC-SA | 2021-05-19 | The STL. Fusion source optional |
| [Metric Thread Comb](https://www.printables.com/model/801179-metric-thread-comb) | Balazs | CC-BY | 2024-03-12 | The pitches you need and `LINK.STL` |
| [Drill Gauge card 1-13 mm](https://www.printables.com/model/643060-drill-gauge-card-1-13-mm) | danshti | CC-BY-NC | 2023-11-10 | Single or multicolour STL |
| [Hole gauge](https://www.printables.com/model/1240722-hole-gauge) | Big Daddy | CC-BY | 2025-05-11 | The one STL |
| [Thickness gauge](https://www.printables.com/model/1242006-thickness-gauge) | Big Daddy | CC-BY | 2025-04-09 | The one STL |
| [Wire gauge in mm²](https://www.printables.com/model/673905-wire-gauge-in-mm2) | Koleno Nakashi | CC0 | 2023-12-08 | The sizes you use |
| [Credit Card Metric Wire Size Gauge](https://www.printables.com/model/1387960-credit-card-metric-wire-size-gauge) | Joakim Vinsnesbakk | CC-BY | 2025-08-18 | Standard or thick STL |
| [Center Marker Finder / Gauge / Template, 90 & 45 Degree Squ…](https://www.printables.com/model/181393-center-marker-finder-gauge-template-90-45-degree-s) | SteveJohnsen | CC-BY-NC | 2025-05-19 | One wall and slot combination, such as `3mm_Wall_x_1mm_Slot.stl` |
| [Contour Gauge / Duplicator 100% printable!](https://www.printables.com/model/898608-contour-gauge-duplicator-100-printable) | Meister Edel | CC-BY-NC-SA | 2024-06-14 | `Contour Gauge Set.3mf`, one base length, the pin variants |
| [Gridfinity ruler](https://www.printables.com/model/1142386-gridfinity-ruler) | Nickduino | CC-BY | 2025-03-20 | `Ruler.stl` or `Ruler - shorter.3mf` |
| [Gridfinity Height Tool](https://www.printables.com/model/458001-gridfinity-height-tool) | MyWay2Build | CC-BY | 2024-02-26 | Both 3MF guides |

Licence notes:

- NC licences bar commercial use. ND bars sharing a modified version. SA requires the same licence on remixes. Every CC licence here except CC0 requires credit.
- "Standard Digital File" on the Würth gauge allows personal printing only.
- None of these files should be committed. A project that uses one records the author, address, revision and terms, as the [reference library](../../workspace/library/README.md) asks.

## Thangs

| Model | Author | Licence | Notes |
| --- | --- | --- | --- |
| [Purge calibration flat stacks](https://thangs.com/m/856117) | MihaiDesigns | Restricted, text not shown | 3MF per colour count. Single-nozzle printers only |
| [Tool to SVG calibration mat (230x230)](https://thangs.com/m/1510915) | Dunt's Desings | Not stated | File list not shown on the page |

## MakerWorld, not checked

Open each in a browser to confirm it, read the author's instructions and note the licence. The titles in the second column come from search results where one was shown.

| Address | Listed as | Used for |
| --- | --- | --- |
| [2249988](https://makerworld.com/en/models/2249988) | Ironing Test – Speed & Flow (10–25 mm/s, 5–20%) | Ironing grid |
| [1274053](https://makerworld.com/en/models/1274053-ironing-calibration-for-complex-surface) | Ironing calibration for complex surface | Ironing on shaped tops |
| [129893](https://makerworld.com/en/models/129893-x-y-compensation-tool) | X-Y-Compensation Tool | Hole and contour size |
| [137989](https://makerworld.com/en/models/137989) | Multi-Type Tolerance Test | Joint clearance |
| [3504653](https://makerworld.com/en/models/3504653) | Not shown | Bearing, round and square fit |
| [422555](https://makerworld.com/en/models/422555) | Seam Test 3 (orca) | Seams |
| [1794818](https://makerworld.com/models/1794818) | Not shown | Heat-set insert holes |
| [1206925](https://makerworld.com/models/1206925) | All-In-One Torture Test - Fast. Compact. V1 | Health check |
| [1175861](https://makerworld.com/models/1175861) | Not shown | Radius, 0.5 mm steps |
| [1496642](https://makerworld.com/en/models/1496642-chamfer-gauge-tool-inner-outer) | Chamfer gauge tool (inner/outer) | Chamfers |
| [2134669](https://makerworld.com/models/2134669) | Metric Nut & Bolt Measuring Tool (M2–M22) | Metric fasteners |
| [1003222](https://makerworld.com/models/1003222) | Not shown | Metric, inch and BSP threads |
| [535932](https://makerworld.com/en/models/535932-hex-gauge) | Hex gauge | Hex keys |
| [2329271](https://makerworld.com/en/models/2329271-radius-gauge) | Radius gauge | Rods, cables and holes |
| [1632387](https://makerworld.com/models/1632387) | Not shown | Pipe sizes |
| [141778](https://makerworld.com/en/models/141778-mini-fixed-angle-gauge) | Mini fixed angle gauge | Angles |
| [61960](https://makerworld.com/en/models/61960-printable-precision-measuring-tools) | Printable "Precision" Measuring Tools | Mixed kit |
| [2455064](https://makerworld.com/models/2455064) | Not shown | Photo scale |

## Other

| Address | Status |
| --- | --- |
| [Calilantern review](https://www.fabbaloo.com/news/design-of-the-week-calilantern) | Answered 200. The model itself is paid and was not sought |
| [Accu insert hole chart](https://accu-components.com/us/p/488-threaded-insert-hole-size-charts-for-3d-printing-pla-petg-resin) | Not checked, 403 |
| [STLFinder AWG wire gauge](https://www.stlfinder.com/model/wire-gauge-oGxFoV1i/2432676) | Not checked, 403. An aggregator page, so find the original before use |
