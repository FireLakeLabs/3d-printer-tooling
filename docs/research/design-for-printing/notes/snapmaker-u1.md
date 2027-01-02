# Snapmaker U1: what the machine changes about the design rules

[Research index](../../README.md) · 2 January 2027 · Rule numbers refer to Rahix, [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/)

Scope: U1 with four 0.4 mm toolheads, a hood and textured PEI, printing mostly PLA with some PETG. Nothing was printed or sliced for this note, and the printer was not contacted.

## How to read this

- **[doc]** Snapmaker's wiki, product pages or release notes say so.
- **[source]** read in the installed Snapmaker Orca 2.4.2 presets (bundle 02.03.09.00), the v2.4.2 slicer code or the published firmware.
- **[test]** measured by a named reviewer. Nothing here was measured by us.
- **[opinion]** a forum post, bug report or reviewer's view.
- **[unread]** found but not opened, or blocked.
- _Inference_ marks our own reasoning. Check it in the slice preview or on a test piece.

## Decisions first

| Topic | Design for this | Rule affected |
| --- | --- | --- |
| Large single part | 263 mm square with stock settings. 270 mm is possible with care | R1.2, R3.3 |
| Multi-colour plate | Reserve about 60 × 65 mm for the prime tower until sliced | R3.8 |
| Supports | A second material makes flat supported faces practical | R3.1, R3.3 relaxed |
| PLA joined to PETG | Treat as a release joint. Add mechanical interlock | R1.2 |
| Raised text and thin ribs | At least 0.85 mm wide, or they vanish or print wide | R6.4 strengthened |
| Z-critical faces | Put them at 0.25 + 0.2 × n mm | R2.7 |
| Press fits | Keep ±0.1 mm per surface. Curves come out undersize | R2.3, R2.8 |
| Embedded hardware | Possible by pause. No Snapmaker guidance found | R5.7 |

## Effective profile values

Chain for the default process: `0.20mm Standard @Snapmaker U1 (0.4 nozzle)` → `fdm_process_U1_0.20` → `fdm_process_U1_common` → `fdm_process_U1`. Machine: `Snapmaker U1 (0.4 nozzle)` → `fdm_U1` → `fdm_toolchanger` → `fdm_klipper`. "Code default" means no preset in the chain sets the value, so the [v2.4.2 code](https://github.com/Snapmaker/OrcaSlicer/blob/v2.4.2/src/libslic3r/PrintConfig.cpp) supplies it. All [source].

| Setting | Value | Preset file |
| --- | --- | --- |
| Printable area | X 0.5 to 270.5, Y 1 to 271, Z 270.05 mm | `Snapmaker U1 (0.4 nozzle)` |
| Excluded area | none (`0x0`) | `fdm_toolchanger` |
| Z hop | 0.4 mm, Auto Lift | `Snapmaker U1 (0.4 nozzle)` |
| Layer height range | 0.08 to 0.32 mm | `Snapmaker U1 (0.4 nozzle)` |
| By-object clearance | radius 72.5, rod 27.5 mm | `Snapmaker U1 (0.4 nozzle)` |
| Layer height | 0.2 mm | `fdm_process_U1_common` |
| First layer height | 0.25 mm | `0.20mm Standard` |
| First layer line width | 0.5 mm | `fdm_process_U1_common` |
| Outer / inner wall width | 0.42 / 0.45 mm | `fdm_process_U1` |
| Wall loops | 2 | `fdm_process_U1` |
| Wall generator | Classic | `fdm_process_U1_common` |
| Detect thin wall | off | `fdm_process_U1` |
| Gap fill between solid lines | top and bottom only. Does not govern gaps between walls | `0.20mm Standard` |
| Top / bottom layers | 5 (minimum 1.0 mm) / 3 | `fdm_process_U1_0.20` / `_common` |
| Infill | 15% grid | `fdm_process_U1` |
| Elephant foot compensation | 0.15 mm | `fdm_process_U1_0.20` |
| XY hole / contour compensation | 0 / 0 | `fdm_process_U1` |
| Precise wall / precise Z | off / off | `0.20mm Standard` |
| Bridge flow / density / speed | 1.0 / 100% / 50 mm/s | `0.20mm Standard` / `_common` |
| Max bridge length | 0, so all bridges get support when supports are on | code default |
| Seam | aligned, 15% gap, no scarf | `_common` / `0.20mm Standard` / code default |
| Supports | off. Tree (auto) when enabled, 30° threshold | `fdm_process_U1` / `0.20mm Standard` / `_common` |
| Support top Z / XY gap | 0.2 / 0.35 mm | `fdm_process_U1_common` |
| Support interface | 2 top layers, 0.5 mm spacing | `fdm_process_U1` / `_common` |
| Prime tower | on, 30 mm wide, 45 mm³ per change, rib wall, 5 mm brim | `_common` / `0.20mm Standard` |
| Brim | 5 mm wide, 0.1 mm gap | `fdm_process_U1` / `_common` |
| Outer / inner wall speed | 200 / 300 mm/s | `0.20mm Standard` |
| Outer wall / default acceleration | 5,000 / 10,000 mm/s² | `_common` / `fdm_process_U1` |

Filament values come from each `… @U1 0.4 nozzle` preset:

| Filament | Nozzle °C | Textured PEI °C | Max flow mm³/s | Part fan % | Shrinkage setting |
| --- | ---: | ---: | ---: | --- | --- |
| Snapmaker PLA SnapSpeed | 220 | 65 | 20 | 100 | 100% (none) |
| Snapmaker PLA Matte | 215 | 65 | 22 | 100 | 100% |
| Generic PLA | 220 | 65 | 12 | 100 | 100% |
| Snapmaker PETG HF | 245 | 70 | 20 | 20 to 40 | 100% |
| Generic PETG | 255 | 80 | 12 | 40 to 90 | 100% |

**Consequences**

- **Thin features (R6.4, R6.5).** Classic walls keep a constant width, and thin-wall detection is off. One loop is two lines, about 0.8 mm. Two loops are about 1.6 mm. [Slice tests](../slice-tests/README.md) show fins of 0.4 mm and under vanishing, and features from 0.45 to 0.6 mm getting two overlapping lines and too much plastic. Draw raised strokes, ribs and fins at 0.85 mm or more, or switch to Arachne. Ordinary 1.2 mm bin walls slice solid, with gap fill between two outer lines.
- **Heights.** With a 0.25 mm first layer, layer tops fall at 0.25 + 0.2n. _Inference:_ a 10.00 mm part prints at 10.05. The 0.039 mm height error [measured by 3DPI](https://3dprintingindustry.com/news/snapmaker-u1-brings-purge-free-four-toolhead-printing-to-the-desktop-for-under-900-257284/) on 10 mm parts is consistent with that. Apply this to pocket floors, magnet recesses and colour boundaries.
- **Bottom edge.** Elephant foot is already compensated by 0.15 mm. Keep bottom chamfers for handling (R2.1), and do not also draw a correction.
- **Bridge tricks (R3.4 to R3.6).** With supports on, the slicer can fill sacrificial-layer and counterbore bridges. Block support there.
- **Older projects.** V2.4.1 raised default bridge flow from 0.8 to 1.0 and density from 80 to 100% ([notes](https://wiki.snapmaker.com/en/snapmaker_orca/release_notes/v241)) [doc]. The `0.20mm High Quality` preset still uses 0.8 and 80% [source].

## Usable volume

- Stated volume is 270 × 270 × 270 mm ([specs](https://www.snapmaker.com/snapmaker-u1/specs)) [doc].
- 3DPI printed a 270 × 270 mm outline with all four toolheads, and a tower to 270.00 mm. Toolheads dock outside the print area, so none loses reach ([review](https://3dprintingindustry.com/news/snapmaker-u1-brings-purge-free-four-toolhead-printing-to-the-desktop-for-under-900-257284/)) [test].
- Stock settings warn earlier. A 265 mm cube triggers a request for a 3.5 mm gap because of spiral Z hop ([issue 161](https://github.com/Snapmaker/OrcaSlicer/issues/161)) [opinion]. That leaves 263 mm. Forum advice is to plan on 265 mm ([thread](https://forum.snapmaker.com/t/the-real-build-volume/41457)) [opinion].
- Firmware stops X at 271 mm. Travel moves, spiral hops and the active toolhead's offset all count, even when the part itself fits ([travel limit page](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/xy_movement_exceeded_travel_limit)) [doc]. The preset leaves 0.5 mm on that side [source].
- The start line runs along Y = 1 from X 85 to 185 [source]. Keep full-depth parts off the front centre edge.
- The bed mesh covers 3 to 267 mm ([firmware](https://github.com/Snapmaker/u1-klipper/blob/main/lava/printer.cfg)) [source]. Put critical first layers inside it.

### Prime tower

- It is still needed. It clears filament that degraded while a toolhead waited ([FAQ](https://wiki.snapmaker.com/en/FAQ/u1)) [doc].
- Snapmaker suggests 40 to 60 mm³ per change, and a brim of 3 to 8 mm, or 10 mm and up for tall towers ([multi-colour guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/multi-color_printing_guide)) [doc].
- One four-colour file on 2.4.2 shows a 58 mm wide box around the tower, ribs included ([issue 1363](https://github.com/Snapmaker/OrcaSlicer/issues/1363)) [opinion]. The 60 × 65 mm reserve is an _inference_ from its coordinates.
- Collapse is a documented failure. Fixes are rib walls, a wider brim, and one filament for the tower shell when materials differ ([collapse guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/prime_tower_collapse)) [doc].
- Leave "No sparse layers" off. On 2.4.0 to 2.4.2 it can drive the head into the print. A reporter found the fix in 2.5.0-alpha ([issue 966](https://github.com/Snapmaker/OrcaSlicer/issues/966)) [opinion].
- **CAD:** keep tool changes to few layers, and low in the part. A colour band near the top of a tall part costs a tall tower (_inference_).

## Accuracy and toolhead alignment

| Measure | Value | Evidence |
| --- | --- | --- |
| Dimensional accuracy | up to ±0.1 mm | [FAQ](https://wiki.snapmaker.com/en/FAQ/u1) [doc] |
| Repeatability per axis | ±0.04 mm | same [doc] |
| Toolhead XYZ offset after calibration | within 0.04 mm, clean nozzles | [product page](https://www.snapmaker.com/en-US/snapmaker-u1) [doc] |
| 12 mm hole | 0.049 mm undersize | 3DPI [test] |
| Tube outer diameter | 0.09 mm undersize | 3DPI [test] |
| 20 mm cylinders, 16 measured | about 0.05 mm off, spread about 0.005 mm | 3DPI [test] |
| Smallest gap that separates | about 0.15 mm | 3DPI [test] |

3DPI used generic PLA at 0.2 mm, mostly across all four toolheads. We found no independent measurement of the offset error itself.

- The article's ±0.1 mm per surface fits this one unit and test. Errors are consistent, so one test piece and one compensation value go a long way (R2.7).
- Holes and outer curves both shrink (R2.3). Hexagons measured best, though R2.8 is about how they flex under a press fit, which was not tested.
- Keep the article's 0.3 mm print-in-place clearance (R4.8).
- M3 to M10 printed threads worked by hand [test]. That adds an option beside tapping (R5.3).
- Recalibrate offsets after moving the printer or changing a hotend, with clean nozzles ([misalignment guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/multi-color_misalignment)) [doc].
- **CAD for colour (_inference_):** allow 0.1 mm of visible misregistration. Use strokes of 0.8 mm or more, put boundaries on a step or groove (R6.2), and never build a precision fit from two toolheads.
- **Flush two-colour text** is a real alternative to engraving (R6.4). Painted colour reaches 3 layers deep from the bottom and 5 from the top [source], so make modelled inlays about 0.65 mm and 1.0 mm deep.
- Light walls over dark infill show through. Snapmaker advises three or more walls ([guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/multi-color_printing_guide)) [doc].
- Mixed shrinkage values are ignored with a warning, so PETG plus PLA jobs lose that correction ([issue 200](https://github.com/Snapmaker/OrcaSlicer/issues/200)) [opinion]. Scale the model instead.

## Mixing materials

Snapmaker's [bonding table](https://wiki.snapmaker.com/en/FAQ/u1) [doc], for the pairs that matter here:

| Pair | Rating | Use |
| --- | --- | --- |
| PLA + PETG | weak | support interface, release joint |
| PLA + TPU | weak | support, or interlocked grip |
| PETG + TPU | strong | bonded grip or foot |

- 3DPI could not peel TPU from PETG under load [test].
- For weak pairs Snapmaker points to Beam Interlocking [doc]. It is off by default, with 0.8 mm beams [source]. Dovetails or through-holes in CAD are easier to inspect.
- All nozzles in a job must share one diameter ([hotend guide](https://wiki.snapmaker.com/en/snapmaker_u1/hot_end_guide)) [doc].

### Second material as support interface

Settings from the [PLA and PETG guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/pla_and_petg) [doc]:

| Setting | PETG model, PLA interface | PLA model, PETG interface |
| --- | --- | --- |
| Top Z distance | 0 | 0 |
| Interface | 3 layers, Rectilinear Interlaced, 0 spacing top and bottom | same |
| Nozzle | PLA 230 °C | PLA 230 °C, PETG 265 °C at 10 mm³/s |
| Bed | 65 °C | 65 °C |
| Support base | same as the model | same as the model (_our reading_) |
| Prime tower shell | model filament | model filament |

- The slicer detects this pair and offers five of these settings ([code](https://github.com/Snapmaker/OrcaSlicer/blob/v2.4.2/src/slic3r/GUI/Tab.cpp)) [source]. It omits bottom spacing ([issue 1347](https://github.com/Snapmaker/OrcaSlicer/issues/1347)) [opinion]. The default 0.2 mm gap suits same-material support only.
- Orca uses the higher bed temperature of the loaded filaments ([V2.3.6](https://wiki.snapmaker.com/en/snapmaker_orca/release_notes/v236)) [doc]. PLA beside Generic PETG therefore gets 80 °C unless changed.
- PETG on small PLA interfaces can fail to stick. One user reports about 15% failures on small areas, and none after ironing the interface. Another prefers a 0.1 mm gap ([thread](https://forum.snapmaker.com/t/pla-als-schnittstellenfilament-fur-petg/41545)) [opinion].
- Snapmaker also sells Support for PLA. Use it for the interface only, because it is brittle ([guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/Support_for_PLA)) [doc].
- **R3.1 and R3.3 become a cost choice.** One broad, flat, reachable supported face is reasonable. Avoid scattered small contacts, blind cavities and curved undersides. Each interface layer adds tool changes and a tower.

## Hood and heat

These apply to Snapmaker's own Top Cover, which is the one fitted here. A hood from another maker may not exhaust automatically.

- There is no chamber heater. Heat comes from the bed ([beta report](https://www.snapmaker.com/blog/snapmaker-u1-top-cover-user-test-feedback-next-steps/)) [doc].
- PLA uses the exhaust fan automatically, to prevent softening and clogs ([Top Cover guide](https://wiki.snapmaker.com/en/snapmaker_u1/top_cover)) [doc]. Presets target 42 °C and alarm at 48 °C [source].
- PLA plus PETG follows PLA's cooling mode [doc].
- **Conflict:** the guide lists PETG under heat retention. The v2.4.2 [code](https://github.com/Snapmaker/OrcaSlicer/blob/v2.4.2/src/libslic3r/GCode.cpp#L3145) and PETG presets select exhaust cooling, with a 45 °C target [source]. Do not count on a warm chamber to stop PETG warping (R2.6).
- Rerun Vibration Compensation after fitting the cover [doc].
- We found no Snapmaker instruction to remove the cover for PLA on the U1.

## Bed and adhesion

- Textured PEI ranges: PLA 55 to 65 °C, PETG 60 to 80 °C, TPU 30 to 35 °C ([guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/multi-color_printing_guide)) [doc].
- Glue as a release layer is required for PETG on _smooth_ PEI ([plate guide](https://wiki.snapmaker.com/en/snapmaker_u1/plates)) [doc]. We found no equivalent statement for textured PEI.
- Let the plate cool to room temperature before removing parts [doc].
- Snapmaker's fixes for tall or small-footprint parts are more contact area, a brim or added supports ([first layer guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/first_layer_printing_troubleshooting_guide)) [doc]. R3.8 is therefore a batch rule, not a default. Mouse ears (R3.9) fit well.
- For warping it suggests a 5 to 10 mm brim with 0 gap ([warping guide](https://wiki.snapmaker.com/en/snapmaker_u1/u1_model_warps_detaches_or_collapses)) [doc]. The preset gap is 0.1 mm. Leave room on the plate.

## Overhangs, bridges and seams

- Snapmaker says to support overhangs beyond 45° ([overhang guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/poor_overhang_quality)), yet its 30° threshold supports only surfaces within 30° of horizontal [doc].
- 3DPI saw clean overhangs to 60° and curling at 65° in PLA, angles from vertical as we read it [test]. Design to 45° from vertical and test anything steeper. PETG gets less fan and was not reported separately.
- Curled overhangs are a listed cause of nozzle strikes and layer shift ([layer shift guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/xy_axis_layer_shifting)) [doc]. Steep overhangs risk the whole print, not only the finish.
- 3DPI's shorter bridges (the 5 to 25 mm set) printed cleanly. It gives no limit for the longer spans [test]. Snapmaker's [bridging guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/poor_bridging) suggests 15 to 30 mm/s [doc], against 50 in the preset.
- Seams hide in corners and show on cylinders ([seam guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/seam)) [doc]. R2.3 and R2.4 apply unchanged.

## Pauses and embedded hardware

- The slicer's pause sends `M600`, which the firmware maps to a pause. It lowers the bed 5 mm and parks the toolhead ([firmware](https://github.com/Snapmaker/u1-klipper/blob/main/lava/fluidd.cfg)) [source].
- No Snapmaker page read here covers nuts, magnets or inserts. 3DPI printed a PCTG part with an embedded nut, but does not describe the method.
- Editing the layer slider can silently drop a pause that shares a layer with a filament change ([issue 1380](https://github.com/Snapmaker/OrcaSlicer/issues/1380)) [opinion]. Check the G-code.
- Do not pause by-object prints. Parking can hit taller finished parts. The proposed fix is still open ([firmware PR 17](https://github.com/Snapmaker/u1-klipper/pull/17)) [opinion].
- **CAD (R5.7, _inference_):** make pockets deep enough that hardware sits at least 0.2 mm below the pause layer, and retain magnets against pull toward the nozzle.

## Other limits

- **TPU:** 90A or harder ([FAQ](https://wiki.snapmaker.com/en/FAQ/u1)). Manual loading is required below 95A ([guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/multi-color_printing_guide)), and TPU towers collapse more easily ([TPU guide](https://wiki.snapmaker.com/en/snapmaker_u1/printing_guides/tips_for_reliable_tpu_printing)) [doc]. Reviews split: 3DPI had no jams, [3Dnatives](https://www.3dnatives.com/en/3dnatives-lab-snapmaker-u1-26032026/) had repeated clogs.
- **Nozzles:** 0.2, 0.4, 0.6 and 0.8 mm. Ours are stainless steel, and Snapmaker lists fibre-filled filament only with hardened hotends [doc].
- **Layer height:** the FAQ says 0.08 to 0.24 mm, the preset allows 0.32. Stay at 0.24 or below.
- **Speed:** maximum 500 mm/s and 20,000 mm/s² [doc]. Actual prints ran 15 to 40% longer than the slicer estimate [test].
- **Height errors:** Z step loss shows as missing bands and excess height, more often in multi-colour prints ([guide](https://wiki.snapmaker.com/en/snapmaker_u1/troubleshooting/z_axis_step_loss)) [doc]. Measure total height before blaming the CAD.

## Unknown

- Measured XY or Z offset error between toolheads, and its drift.
- PLA to PETG bond strength, and the smallest reliable interface area.
- PETG accuracy, shrinkage and overhang limit on this machine.
- Maximum bridge length, and bed temperature near the edges.
- Chamber temperature during long PLA prints with the hood closed.
- Alignment after a pause, and tower footprint by part height and colour count.

## Coverage

A link crawl from the wiki home and U1 pages found 197 English pages, 164 of them U1 pages. It followed only links that looked relevant, so some accessory and FAQ pages may be missing.

- **Read:** U1 FAQ, Orca quick start, Top Cover, build plates, hotends, multi-colour, PLA and PETG, Support for PLA (guide and FAQ), TPU, Full Spectrum FAQ, filament library and supported filaments (both predate the U1), misalignment, tower collapse, bridging, overhangs, seams, sloped tops, layer shift, known issues, plate scraping, tilted bed, blobs, gloss, pick and park, travel limit, diameter mismatch, smooth PEI, warping, first layer (both guides), firmware notes V0.9.0 to V2.2.0, and Orca notes V2.1.1 to V2.4.3.
- **Read in part or by keyword:** Z step loss, interlayer cracking, under-extrusion, stringing, pitting, nozzle adhesion, PEBA, Full Spectrum guide, error codes.
- **Titles only [unread]:** part replacement, wiring, network and loading pages, and the Chinese wiki.
- **Failed:** four wiki links returned 404 (`U1_The_first_layer_does_not_adhere`, `docking_Hall_sensor_board_replacement_guide`, `how_to_export_log_files`, `u1_false_filament_runout_detection_0002-0523-0000-0000`), as did `/en/FAQ/filament`. `support.snapmaker.com` blocks automated reading. 3DPrint.com and All3DP returned 403.
