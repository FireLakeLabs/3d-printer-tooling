# OrcaSlicer features that change a geometry rule

2 January 2027 · Rule numbers (R2.3 and so on) are from Rahix, [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/)

Where a slicer setting changes, replaces or conflicts with a modelled feature. Nothing was sliced or printed for this note. Later [slice tests](../slice-tests/README.md) confirmed the thin-wall and layer-height claims. They found only a small effect from combining counterbore methods, and showed tree supports entering a modelled counterbore in **both** slicers. Where they differ from this note, use the tests.

## How to read this

- **[doc]** the OrcaSlicer wiki or release notes say so.
- **[source]** read in code or an installed profile. Where a consequence is reasoned from code, it says "inferred".
- **[test]** measured. No claim here earned this tag.
- **[opinion]** a judgement, mine unless attributed.
- **[unread]** seen but not opened.

Advice is one of: **model it**, **slicer** (leave it to the slicer), or **not both**.

**Versions.** The OrcaSlicer Flatpak now reports 2.5.5, not the 2.5.4 in our settings file. Snapmaker Orca ("the fork") is 2.4.2. Defaults come from [PrintConfig.cpp at v2.5.5](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/PrintConfig.cpp) and the [fork at v2.4.2](https://github.com/Snapmaker/OrcaSlicer/blob/v2.4.2/src/libslic3r/PrintConfig.cpp). The wiki also covers nightly builds, so check that a feature is installed.

## Rules to carry into the skill

1. **Slicer fixes do not travel with an STL.** Use geometry for anything shared. A project 3MF carries settings, and OrcaSlicer's [Publish 3MF](https://www.orcaslicer.com/wiki/publishing_3mf/publish_3mf) carries a chosen subset [doc]. The fork has no Publish 3MF [source].
2. **Put clearance in CAD and leave XY compensation at 0.** Use compensation only to correct a measured error in one printer and filament [opinion].
3. **Inspect the preview** when a hole has both modelled steps and the slicer's counterbore option. Block supports in modelled bores.
4. **State the layer height and first layer height** with any one-layer trick.
5. **Name the wall generator** when a part has walls under about 0.8 mm. The two installs differ.

## Setting-to-design map

"Default" is the code default, the same in both installs unless noted. "U1" is the fork's 0.20 mm Standard profile for the 0.4 mm nozzle [source].

| Setting | Default, then advice | Rule | For CAD |
| --- | --- | --- | --- |
| [Wall generator](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_wall_generator) | Arachne. **U1: Classic** | R4.2, R6.4 | Model walls as whole line counts. See [thin walls](#thin-walls) |
| [Line width](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_line_width) | Auto. U1: 0.42 outer, 0.45 inner. Wiki: outer 105 to 120% of nozzle | R1.3, R4.3 | Sets the thickness steps a flexure can have |
| [Detect thin wall](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_walls#detect-thin-wall) | Off. Classic only | R4.2 | Prints one open line, weaker. Model two lines |
| [Precise wall](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#precise-wall) | On. **U1: off** | R2.5 | Slicer. Ignored unless wall order is inner/outer |
| [Wall order](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_wall_and_surfaces#walls-printing-order) | Inner/outer, best for overhangs. Inner/outer/inner is best for accuracy, needs 3 walls | R2.2, R2.5 | Accurate faces and steep overhangs conflict. Model the overhang away |
| [X-Y hole and contour compensation](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#x-y-compensation) | 0, 0 | R2.8 to R2.10, R4.8 | **Not both** with a CAD allowance tuned on the same printer |
| [Elephant foot compensation](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#elephant-foot-compensation) | 0. U1: 0.15 mm, 1 layer | R2.1 | A modelled bottom chamfer is portable. The two add up on layer 1 |
| [Polyholes](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#polyholes) | Off | R2.3, R2.8 | **Not both** with hole compensation or a modelled polygon |
| [Seam position](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_seam#seam-position) | Aligned | R2.3, R2.4 | Model the notch. Works with Aligned, not with Back or Random |
| [Scarf seam](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_seam#scarf-joint-seam) | None. Length 20 mm | R2.3, R2.4 | For smooth outer curves. Use conditional mode if the part has seam notches |
| [Overhang slowdown](https://www.orcaslicer.com/wiki/print_settings/speed/speed_settings_overhang_speed) | On | R2.1, R2.2 | Slicer. Does not replace a chamfer |
| [Extra perimeters on overhangs](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_overhangs#extra-perimeters-on-overhangs) | Off | R3.1 | Slicer, as a rescue for areas a bridge cannot anchor |
| [Make overhang printable](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_overhangs#make-overhang-printable) | Off. 55°, wiki suggests 45 to 60° | R3.1, R3.4, R3.5 | **Model it.** See [below](#make-overhang-printable) |
| [Bridge flow, density](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging) | 1, 100%. Wiki: above 100%, up to 125% | R3.5, R3.6 | Slicer. U1 High Quality uses 0.8 and 80%, the opposite direction |
| [Thick bridges](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging#thick-bridges) | External off, internal on | R2.2, R3.6 | Longer spans, rougher underside. Leave droop room under a flat roof |
| [Extra bridge layer](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging#extra-bridge-layers) | Off. Wiki suggests external | R3.5, R3.6 | Second layer runs parallel. Check it against a crossed modelled step |
| [Bridge angle](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_advanced#bridge-infill-direction) | 0, automatic | R3.5, R3.6 | Leave at 0. A fixed angle applies to every bridge in the region |
| [Counterbore bridging](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging#bridge-counterbore-hole) | None | R3.4, R3.5 | **Not both**. See [counterbores](#counterbores) |
| [Support top Z distance](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_advanced#z-distance) | 0.2 mm, rounded to layer height | R3.1 | Supported faces lose accuracy. Keep fits off them. 0 is for soluble interfaces |
| [Support interface](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_filament) | 3 top layers. U1: 2 | R3.1, R3.3 | A second material suits flat undersides. From 2 layers up, one is always the base filament |
| [Support style](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_support#style) | Grid for normal, Organic for tree. U1: tree, supports off | R3.1 | Organic cannot be combined with variable layer height |
| [Max bridge length](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_advanced#max-bridge-length) | 10 mm. **Fork: 0** | R3.5, R3.6 | See [supports under modelled bridges](#supports-under-modelled-bridges) |
| [Brim](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_brim) | Auto. U1 gap 0.1 mm | R3.8, R3.9 | See [mouse ears](#mouse-ears) |
| [Wall loops](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_walls#wall-loops) | 2 | R1.3 | Ask for walls, or thicken the section. Can be set per modifier |
| [Infill](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_patterns_quick_reference) | Cross Hatch 20%. U1: Grid 15% | R1.3, R1.5 | See [strength](#strength) |
| [Top and bottom shells](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_top_bottom_shells) | 4 and 3. U1: 5 and 3 | R1.3 | Plates thinner than the sum print solid (inferred) |
| [Ensure vertical shell thickness](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_advanced#ensure-vertical-shell-thickness) | All | R3.7 | Slopes gain solid infill |
| [Interlocking beam](https://www.orcaslicer.com/wiki/print_settings/multimaterial/multimaterial_settings_advanced) | Off. 0.8 mm beams, depth and avoidance 2 cells | R1.2, R5.7 | Slicer, for materials that bond poorly. Dovetail for a shared STL |
| [Fuzzy skin](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_fuzzy_skin) | Off. 0.2 mm thick | R6.3 | Keep off fits. Displacement mode weakens the shell. Painted skin disables XY compensation |
| [Ironing](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_ironing) | Off | R6.3, R6.4 | Flat tops only. Raised text breaks the surface up |
| [Spiral vase](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_special_mode#spiral-vase) | Off | R7.1 | **Model as a solid** with one outline per layer. See [vase mode](#vase-mode) |
| [Variable layer height](https://www.orcaslicer.com/wiki/print_prepare/prepare_variable_layer_height) | Off | R2.1, R3.4, R3.5 | Softens fillet steps. Can break one-layer features |
| [Z contouring](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_z_contouring) | Off. Not in the fork | R2.1 | Makes top fillets more acceptable. Does nothing underneath |
| [Precise Z height](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#precise-z-height) | Off. Experimental | R2.5 | Model heights on layer planes instead. It alters the last five layers |
| [Pause](https://www.orcaslicer.com/wiki/print_prepare/prepare_pauses_and_filament_changes) | By height | R5.6, R5.7 | Model the cavity roof on a layer plane, state the pause height. Lost in an STL, unavailable when printing by object |
| [Slice gap closing](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision#slice-gap-closing-radius) | 0.049 mm | R4.8 | Gaps under 0.098 mm are filled. Slits must be wider |

Table claims are [doc] for behaviour and [source] for defaults, except the "For CAD" advice, which is [opinion] built on them.

## Where the detail matters

### Thin walls

- **Arachne** skips features thinner than 25% of the nozzle (0.10 mm) and widens anything up to 85% (0.34 mm) to that width [doc] [source]. A 0.2 mm rib therefore prints at about 0.34 mm.
- **Classic with thin-wall detection off** is what all eight U1 0.4 mm profiles in the fork use [source]. Walls narrower than the 0.42 mm outer line shrink to nothing, except short islands, which get a slightly narrower line ([PerimeterGenerator.cpp](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/PerimeterGenerator.cpp#L1560-L1603)) [source, inferred].
- OrcaSlicer's own U1 Standard profile uses Arachne, so **the same STL can lose a rib in one install and keep it in the other** [source, inferred].
- Crush ribs (R2.9), grip fins (R2.10) and fine text are the features at risk. Keep them at 0.45 mm or more, preferably 0.85 mm, and check the preview [opinion].

### Hole compensation

- It offsets **every closed loop in a layer**, including hexagons, magnet pockets and box interiors. An open slot belongs to the contour instead ([code](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/PrintObjectSlice.cpp#L1715)) [source].
- A bore that breaks through a side wall changes from hole to contour partway up. Users report a ridge there ([#8011](https://github.com/OrcaSlicer/OrcaSlicer/issues/8011), [#11533](https://github.com/OrcaSlicer/OrcaSlicer/issues/11533)). Put the allowance in CAD for such bores.
- It is an object setting, so a modifier cannot limit it to one hole [source].
- It is **dropped entirely on colour-painted objects**, with a warning, and on objects with painted fuzzy skin [source]. On a four-colour printer, a fit tuned this way fails once the part is painted.
- The [Orca tolerance test](https://www.orcaslicer.com/wiki/calibration/tolerance_calib) has hexagon holes at 0.0 to 0.4 mm and should be done last [doc]. It measures a hexagon fit, not a round one.

### Polyholes and teardrops

- Conversion needs a convex hole with more than 8 points, all within a small margin of a circle [doc]. A 120° teardrop tip lies 15% outside the radius, so **teardrops, squares and hexagons are left alone** (inferred) [source].
- Side count is about twice the diameter in mm. The flats touch the original circle and the corners stand outside it: about 0.13 mm for 5 mm, 0.06 mm for 10 mm (calculated from [the code](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/PrintObject.cpp#L209)).
- Conversion runs after XY compensation, so the two enlargements stack [source].
- With elephant foot compensation over several layers, some layers stay round ([#10124](https://github.com/OrcaSlicer/OrcaSlicer/issues/10124), open).
- Polyholes correct undersize. They do not give the seam one chosen place, since by default the corners rotate each layer. R2.3 still stands where the seam matters [opinion].

### Seams

- The placer strongly prefers a concave corner to a convex one of equal sharpness, and a 60° turn to a smooth wall ([scoring](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/GCode/SeamPlacer.cpp#L82)) [source]. This supports R2.4 and the 120° teardrop in R2.3, and refines the article's "concave or convex".
- Avoiding overhangs ranks above corners. So does the rearmost point in Back mode, so there a teardrop works only if its tip points to +Y [source, inferred].
- The wiki suggests **Random** for strength, giving a pin through a hole as the example [doc]. That spreads the bump around a sliding fit, so choose between strength and fit.
- Conditional scarf keeps an ordinary seam on loops with a corner sharper than 155° [doc], so a 120° notch keeps its seam. Unconditional scarf on holes spreads a 20 mm ramp, longer than the whole loop of a 6 mm hole.
- [Precise Seam modifiers](https://www.orcaslicer.com/wiki/print_prepare/prepare_precise_seam) place the seam with a helper body that can be exported from CAD. In OrcaSlicer 2.5, absent from the fork [source]. Lost in an STL.

### Counterbores

- **Sacrificial layer** is R3.4 done by the slicer. **Partially bridged** resembles R3.5 but makes one layer of strips, not the article's two crossed steps [doc].
- The code looks for any unsupported, bridgeable area on a layer that has a hole. It does not recognise counterbores as such ([code](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.5/src/libslic3r/PerimeterGenerator.cpp#L2130)) [source]. A modelled first step matches that description, so the slicer may fill or re-bridge it (inferred).
- One user modelled a sacrificial layer and found the slicer partially bridged it anyway. The same thread reports sacrificial mode missing some holes, including on 2.4.2 ([#10633](https://github.com/OrcaSlicer/OrcaSlicer/issues/10633), open).
- Release notes for 2.5.0 fix missing walls and missing partial bridges [doc]. The fork at 2.4.2 predates them. Separate backports were not checked.
- **Advice:** model R3.5 for shared parts and set the option to None. For an STL you cannot edit, use the option and inspect the layer. It is a region setting, so a modifier can confine it to some holes [source].

### One-layer features and layer planes

- Each layer samples the model at its mid-height [source]. A 0.2 mm step is caught by exactly one 0.2 mm layer, may be caught twice at 0.12 mm, and can be missed at 0.28 mm.
- U1 Standard has a 0.25 mm first layer, so layer tops fall at 0.25, 0.45, 0.65 mm. Steps modelled on multiples of 0.2 mm still print once but shift by up to 0.05 mm [source, calculated].
- Make step height and first layer height parameters in the CAD file. Do not use variable layer height across the steps [opinion].

### Make overhang printable

It adds cone-shaped material below steep overhangs on the whole object or region, and by default also fills holes in the base [doc]. Counterbores, pockets and clearances below an overhang can close up (inferred). Keep it for decorative meshes you cannot edit.

### Supports under modelled bridges

With tree supports on, OrcaSlicer 2.5.5 leaves bridges up to 10 mm unsupported if anchored at both ends. The fork's default of 0 supports all of them in Slim, Strong and Hybrid styles. Its Organic style follows **Don't support bridges** instead, which U1 profiles leave off [source]. Supports would then fill a modelled counterbore or a bridge stack. If one region needs support, use manual support with painted areas, or block the modelled features.

### Mouse ears

- Automatic ears appear at first-layer corners of 125° or sharper, after smoothing details under 1 mm [source]. Well-rounded footprints may get none, and rounded footprints are what R2.1 and R2.6 ask for. Paint ears or model them.
- Auto brim can decide on no brim [doc].
- R3.9 holds for shared STLs. Painted ears suit our own 3MF. Do not use both at one corner.
- Elephant foot compensation pulls the part edge away from the brim. **Brim use EFC outline** addresses that in 2.5 and is missing from the fork [source]. Modelled ears are part of the body and avoid the gap.

### Strength

- The wiki agrees with R1.3: more walls raise strength, stiffness and layer adhesion [doc]. Its pattern ratings for strength are [set by hand](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_patterns_quick_reference), not measured. Cubic, Gyroid, Grid and Honeycomb share the top rating. Treat them as [opinion].
- [Multiline infill](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_infill#fill-multiline) keeps the set density and is suggested for gears and torque.
- Wall count and density can be set in a modifier, so a screw boss can be reinforced without new geometry [source]. For a shared STL, thicken the boss.

### Vase mode

The slicer forces one wall, no top layers and no infill, and keeps only the largest contour above the base [source]. Internal holes and separate islands vanish. Ribs must be folds of the outer contour, as in R7.1. Any slit must exceed 0.098 mm or it is closed. One material per object.

### File format

STEP import meshes at 0.003 mm linear and 0.5 angular deflection by default, adjustable in the dialog [source]. STL quality depends on the CAD export [doc]. Prefer STEP or a fine STL for round fits. Avoid **Simplify model** on them: the wiki warns of lost detail.

## Missing or different

| Feature | OrcaSlicer 2.5.5 | Fork 2.4.2 |
| --- | --- | --- |
| Precise Seam, Z contouring, Publish 3MF, polyhole edge limit, outer-only ears, unsupported walls last, top surface expansion | yes | no |
| Counterbore bridging, polyholes, scarf seam, interlocking beams, painted ears, make overhang printable | yes | yes |
| Wave and other bridge patterns, Arachne sharp inner corners, bottom surface expansion, pause inside a layer | no, nightly only | no |

Checked by searching both installed binaries for setting names, except painted ears and pause inside a layer, which rest on source and wiki. Wave bridges are experimental but could weaken R3.1 and R3.5 if released.

## Coverage

The [wiki repository](https://github.com/OrcaSlicer/OrcaSlicer_WIKI) was cloned at its 2 January 2027 revision and its page tree listed.

- **Read in full:** quality (wall generator, line width, layer height, precision, walls and surfaces, seam, overhangs, bridging, ironing, Z contouring); strength (walls, shells, advanced, pattern quick reference); support (all six); others (brim, fuzzy skin, special mode); overhang speed; multimaterial advanced; tolerance calibration; Publish 3MF (two); mixed nozzle sizes; prepare (pauses, variable layer height, precise seam, seam, support and fuzzy painting, brim ears, emboss, cutting, mesh boolean, auto orient, object set, object manipulation, toolbar).
- **Read in part:** infill, infill patterns, import and export, STL transformation, Design tab pages, material cooling and basic information, calibration guide, release notes for 2.4.0 to 2.5.5 (keyword search).
- **[unread]:** the remaining speed, multimaterial, printer, material, calibration, plugin, CLI, belt, general and developer pages.
- **Failed:** none. Three `.html` page addresses redirect, so links here omit the suffix.

**Modelling advice in the wiki is thin.** The cutting and emboss pages are a sentence each, and the tree has no page on designing parts for printing.

## Not verified

- No slice was run. The counterbore clash, thin-wall loss and support-in-bridge claims need one test part sliced in both installs.
- Issue reports are user accounts on versions 2.3 to 2.5.0-beta. Only #10124 was seen reproduced on a later build.
- Profile values were read from the installed fork. OrcaSlicer's U1 values came from its v2.5.5 source, since its Flatpak ships profiles packed.
