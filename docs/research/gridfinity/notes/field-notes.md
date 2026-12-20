# Field reports, mobile apps and evidence checks

[Research index](../README.md) · 20 December 2026

These sources complement the three parallel surveys. They include discrepancies that change how strongly we can read a feature list. No paid plan was purchased or mobile app installed.

## Evidence from people using the systems

| Report | Observation | What it does and does not establish |
|---|---|---|
| [FabLab Kanda, office drawer, Japanese](https://note.com/fablabkn/n/nc0aebb92eaf5) | An 8×8 area used multiple plate prints trimmed at the edges. The team used both a MakerWorld configurator and a Fusion add-in. Selective dividers and internal depths were constraints in the web version they tried. | Demonstrates mixed sourcing and the cost of making a substantial base under every box. It does not establish the feature limits of current releases. |
| [Printed drawer on an aluminum frame, Japanese](https://note.com/mocktail_ssm/n/n2cf26ded6f60) · [English rendering](https://note.com/mocktail_ssm/n/n2cf26ded6f60?hl=en) | The builder corrected a bracket whose inside and outside dimensions were confused and rails that let the drawer come out too easily. | Matching the grid did not settle the mounting details. |
| [A sewing notions drawer](https://www.reddit.com/r/gridfinity/comments/18l8mkx/organising_my_sewing_room_with_gridfinity/) | A maker documents organizing a sewing room in separate drawers. Discussion includes adapting bins and machine feet. | A non-workshop use case. No measured comparison of packing efficiency. |
| [CNC Kitchen using Tooltrace](https://www.cnckitchen.com/blog/this-free-ai-tool-auto-generates-gridfinity-bins) | The author actually printed bins and reports the effect of choosing offsets and marking regions of multi-colored tools. | A specific product version, collection of tools and print setup. The author's preferred clearance is not universal. |
| [Tooltrace tolerance reports](https://www.reddit.com/r/gridfinity/comments/1qqmrzb/is_there_a_good_way_to_test_tooltraceai_tolerances/) and [mixed-generator discussion](https://www.reddit.com/r/gridfinity/comments/1nfwln9/tooltrace_ai_and_gridfinity_generator_a_lot_of/) | Users report both loose fits and success after changes to camera distance, detail or offsets. One printed a thin cross-section to compare with the tool. | Shadow, perspective and scaling are plausible causes. The posts do not isolate them. Inlay-to-case clearance is a separate issue from tool-to-cutout clearance. |
| [Custom holder clearance discussion](https://www.reddit.com/r/gridfinity/comments/1jcjpnh) | Users distinguish simple measured regions from harder contours. A commenter describes testing multiple opening sizes and notes that a thin sample flexes more. | A thin outline can detect shape errors while missing grip, stiffness or depth effects. The thread is anecdotal, not a tolerance standard. |
| [Scanned cutters in a solid bin](https://raspberry.tips/en/3d-druck/scan-tool-gridfinity-insert) | The author reports difficulties scanning polished metal and describes limiting depth to keep a usable withdrawal path. Hardware was supplied for review. | Demonstrates taking a scanned shape into a slicer. No general accuracy claim or evidence for spring-loaded retention during drawer travel. |

## Phone and tablet applications

These are developer descriptions from regional store listings. Availability and pricing may differ in another storefront. The platform links identify the particular product. Several share similar names.

| App | Stated capability | Cost, data and limits |
|---|---|---|
| [FitGrid on iOS and iPadOS](https://apps.apple.com/au/app/fitgrid-gridfinity-designer/id6817166019) | Drawer sizing, split plates, edge cells, plain bins, STL and 3MF. Claims on-device LiDAR object reconstruction and fitted inserts on supported devices. | Listed free, local projects, no account. No independent fit measurements found. Smaller edge cells require matching parts. |
| [Gridify on iOS and iPadOS](https://apps.apple.com/dk/app/gridify-gridfinity-designer/id6837560888) | Model or print-bed STL/3MF export, project arrangement, true-scale AR preview on supported devices. | Three free models, a one-time upgrade for more and drawer fill. iCloud sync described. AR preview does not establish capture accuracy. |
| [Gridfinity Generator on Android](https://play.google.com/store/apps/details?hl=en_US&id=com.arzdrz.gridfinity_generator) | Configurable bins, printer-aware plate splitting and STL export. Leftover space becomes solid margins. | Listing indicates ads and purchases. Developer claims offline generation and no account. |
| [Sorted w/ Gridfinity on Android](https://play.google.com/store/apps/details?id=com.gridfinity.drawerdesigner) | Plans a drawer and submits a design for printed parts. | Developer describes offline use after first load. A downloadable manufacturing file was not established. |

A single calibrated photograph, a depth-sensor scan and an AR preview are distinct. [FitGrid's listing](https://apps.apple.com/au/app/fitgrid-gridfinity-designer/id6817166019) is direct evidence that a Gridfinity LiDAR feature is advertised. It supplies no measured accuracy for small tools. Results from general LiDAR studies do not verify or disprove this particular implementation.

## Additional web tools and points of disagreement

- **Two studios.** [GridfinityStudio.com](https://gridfinitystudio.com/) offers drawer planning, STL import and exports. At review, free accounts got one saved project and individual exports. The advertised US$29 introductory license included whole-drawer ZIP export and 25 photo traces. The [FTDesign planner](https://gridfinity.ftdesign.at/) in the [browser survey](web-tools.md) points to a MakerWorld model. Similar branding alone is not evidence of a shared product.
- **Lightweight holders.** The [GridfinityStudio changelog](https://gridfinitystudio.com/whats-new) describes bands around tools, contact at corners or ends, and slots extending to an edge. Certain lightweight blanks give up the lip, attachment holes and automatic splitting. This is an example of preserving a few contact surfaces instead of filling a block. The advertised material savings were not reproduced.
- **Old project, new output.** The [same changelog](https://gridfinitystudio.com/whats-new) records a magnet-pocket correction that affects exports from already saved designs. Existing bins and newly generated parts can consequently differ. This is a documented reason to distinguish editable settings from the exact geometry previously made.
- **Sharing ambiguity.** [Binforge features](https://binforge.app/features/) describes URL-encoded designs while its [pricing FAQ](https://binforge.app/pricing) describes saving and sharing as future features. Account libraries and URL sharing may be different features. No round trip was tested.
- **Version and export ambiguity.** The OpenSCAD library, the hosted configurator and the host's export wrapper are distinct. [Gridfinity Extended author notes](https://docs.ostat.com/docs/openscad/gridfinity-extended/) and [FabLab Kanda's build](https://note.com/fablabkn/n/nc0aebb92eaf5) establish real MakerWorld use. Neither parallel survey verified today's exact MakerWorld output menu. The [browser test log](web-tools.md#test-log) does confirm an STL from Perplexing Labs.
- **Default dimensions.** The [browser tests](web-tools.md#test-log) produced two default bins with the same 83.5 mm square footprint but overall heights of 25.4 and 24.8 mm. Their detailed settings were not normalized. The discrepancy is evidence that a default export needs context, not a demonstrated incompatibility.

## How these relate to the earlier holders

These distinctions come from the earlier workshop projects. They are examples for interpreting the evidence, not new specifications or a proposed process.

| Observation from the earlier work | Capability that has to be distinguished |
|---|---|
| Knife on end and Skeletool tilted in the same drawer | An empty-bin height check, a loaded height check and a way to compare other storage orientations are three separate capabilities. |
| Slanted files and handle at different angles | Tilting a bin, angling a closed hole and creating several open ramps with independent stops are different operations. [Examples](uses.md#different-ways-to-use-height) |
| Calipers supported at the housing and beam, with the measuring faces clear | Capturing an outline does not encode which faces can support a load. |
| Capped and uncapped cutters had different resting widths | A trace captures the pose in the photograph. A 3D scan also captures a particular pose. Neither supplies the spring response. |
| The final cutter hood required sliding about 29 mm along a 32° ramp | That straight motion alone projects to about 24.6 mm horizontally and 15.4 mm vertically, calculated from the recorded dimensions. A stored footprint does not describe the removal path or the clearance available with the drawer open. |

The cutter revision was CAD-checked in the earlier work. Physical confirmation of that revision was absent from the history. The current survey did not test it.
