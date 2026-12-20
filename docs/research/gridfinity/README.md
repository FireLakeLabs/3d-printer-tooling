# Gridfinity storage options

**Research snapshot · 20 December 2026**

How can a growing collection of things be stored, found, removed and put back using Gridfinity, with as little personally maintained software as necessary?

The research assumes no obligation to preserve the current application, scripts, CAD files or time investment. It treats the public Gridfinity Layout Tool as one of the available products. The earlier holders supply some demanding examples. They do not define the limits of the search.

**The main finding is that custom fit and custom software are independent choices.** A [flat adapter](https://thangs.com/designer/atucom/3d-model/Gridfinity%20Adapters-61462) can reuse a case that already fits perfectly. A [flexible insert](https://thangs.com/designer/Hideout%20Hobbyist/3d-model/Gridfinity%20Flexible%20Insert%20Tool%20Holder-1032349) can accommodate a succession of different tools. [A browser editor](https://github.com/wcscr/pocketry) can generate unique pockets from outlines. A [FreeCAD workbench](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench) can produce editable parts through properties. None of these uses inherently requires maintaining a geometry program. They differ considerably in design effort, physical constraints and what is left when something changes.

This is an evidence collection. It leaves the choice of software, priorities, exceptions and working process open.

## Reading guide

| Question | Research |
|---|---|
| Where is personal code actually needed? What could be reopened, revised or moved elsewhere? | [Maintenance and file portability](portability.md) |
| Which parts of the standard really interchange? What about magnets, half units, plate joins and lids? | [Physical interfaces and exceptions](notes/interfaces.md) |
| What can be purchased, reused, downloaded, adapted or fabricated another way? | [Parts, services and materials](notes/sourcing.md) |
| How are people using it outside tool drawers? How do they locate or account for things? | [Storage arrangements, labels and inventory](notes/uses.md) |
| Which planners and generators exist, and which are different fronts for the same models? | [Browser survey](notes/web-tools.md#main-comparison) · [28 additional listings](notes/web-tools.md#other-tools-seen) · [export tests](notes/web-tools.md#test-log) |
| What can be derived from a photograph, scan, drawing or existing model? | [Object capture and inserts](notes/capture.md) |
| What is available locally through CAD, slicers, parameter controls and libraries? | [CAD and slicer survey](notes/cad.md) |
| What happened in real drawers? What did the other surveys miss or disagree on? | [Field reports, mobile apps and evidence checks](notes/field-notes.md) |

## A map of the approaches

The rows describe independent possibilities that coexist in published examples. They are neither a sequence nor a ranking.

| Approach | What the person supplies | What does the work | What still has to be maintained or checked |
|---|---|---|---|
| Buy stock or made-to-order parts | Sizes, assortment or a project | [A kit supplier](https://www.plycreations.com/workshop-products/p/gridfini-complete-kit) or [printing service](https://3dprintsfast.com/systems/gridfinity) | Physical fit, reordering and whether files accompany a purchase |
| Reuse published parts | A matching item, footprint or category | [Cross-site catalog](https://github.com/jeffbarr/gridfinity-catalog), [Thangs](https://thangs.com/category/Tools%20%26%20Organizers/Gridfinity), other libraries | Variant selection, clearances and continued access to the files |
| Reuse generic modules | A capacity, group or contact dimension | Cups, divided trays, [repeated slots](https://www.reddit.com/r/gridfinity/comments/1ieoasb), inserts, adapters | Labels, changing quantities, stability and reach |
| Plan the space visually | Drawer geometry, existing parts, desired positions | [Gridmint](https://gridmint.net/), [Layout Tool](https://gridfinitylayouttool.com/), [GridfinityStudio](https://gridfinitystudio.com/) | Bed splits, collisions, actual heights, saved projects and any account |
| Specify what goes in the bin | A list of hardware, hole sizes or selected object family | [StoreForge](https://github.com/jaak0b/StoreForge), [Gridfinity Creator](https://github.com/jeroen94704/gridfinitycreator), [Extended](https://docs.ostat.com/docs/openscad/gridfinity-extended/) | Coverage of the item family and correct dimensions |
| Capture a custom outline | Scaled photo, flatbed scan or closed drawing | [Tooltrace](https://www.tooltrace.ai/how-to), [Tracefinity](https://github.com/tracefinity/tracefinity), [Pocketry](https://github.com/wcscr/pocketry) | Camera error, pocket depth, grip, multiple poses, privacy and export limits |
| Use three-dimensional geometry | Supplier model, measured solid or scanner mesh | [Slicer subtraction](https://raspberry.tips/en/3d-druck/scan-tool-gridfinity-insert), CAD or a [hosted cutout generator](https://gridfinitygenerator.com/llms.txt) | Scale, undercuts, clearance, contact surfaces and removal direction |
| Adjust an existing parametric model | Dimensions or a preset | [Perplexing Labs](https://gridfinity.perplexinglabs.com/), OpenSCAD Customizer, [FreeCAD](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench), [Fusion](https://github.com/Le0Michine/FusionGridfinityGenerator) or [Onshape](https://github.com/igalarzab/gridfinity-generator-onshape) | App and add-on compatibility, feature limits and project versions |
| Drive upstream software with data | A preset, command, configuration or natural-language request | [cq-gridfinity](https://github.com/michaelgale/cq-gridfinity), [gfty](https://github.com/rkana-org/gfty), [published agent skill](https://github.com/LucaKaufmann/gridfinity-generator-skill) | Dependencies, interfaces, service access and checking the result |
| Maintain custom logic | A special geometry rule, integration or generator change | A script, library extension, plug-in or fork | The behavior and its tests become an ongoing personal dependency if future changes require it |

The last row is included for comparison. The survey did not establish a need for it.

## Findings that affect how to interpret the catalog

**The thing that needs to move may be a bin, a tool, a kit or an entire case.** In [one lab](https://bradleygannon.com/blog/2023/lab-upgrade/) the same modules move between active projects on a desk and reserves in drawers. [Robotics teams](https://www.chiefdelphi.com/t/gridfinity/476797) describe visual accountability and travel. A mobile kit raises the question of parts migrating between compartments under a closed lid. A static drawer raises different questions.

**The grid solves only one part of fit.** Feet can seat correctly while the contents rock, the drawer catches on a handle, or the tool cannot be withdrawn past its neighbor. [One laser-cut comparison](https://maihde.github.io/projects/laser_vs_3dprint_gridfinity/) even found that compatible bases and boxes did not stack interchangeably in both directions. [The earlier holder examples](notes/field-notes.md#how-these-relate-to-the-earlier-holders) illustrate the difference between a stored shape and a usable part.

**There are many more websites than independent model families.** A designer can publish OpenSCAD geometry that others offer through different web interfaces. A site may also implement its own geometry. The [lineage notes](notes/web-tools.md#lineage-originals-forks-and-wrappers) distinguish those situations. A website disappearing, a model changing and a runtime becoming incompatible are separate risks.

**A photo can mean several different inputs.** A photograph can supply a scale and outline, identify an item for a dimension lookup or record where an item lives. A depth sensor is another category. [Reports from actual prints](notes/field-notes.md) describe errors even with apparently clean outlines. No independent comparison in this survey quantified end-to-end fit across the leading capture tools.

**Avoiding personal code leaves other kinds of work.** Paid services, browser-only tools, locally installed add-ons, self-hosted apps and manual CAD all have examples requiring no personal source changes. A [documented change to magnet pockets](https://gridfinitystudio.com/whats-new) altered future exports of saved projects. Retaining the geometry that was actually printed and retaining the ability to redesign it are distinct capabilities. [File and maintenance comparison](portability.md).

## Evidence and scope

The starting point was the [unofficial wiki](https://gridfinity.xyz/), supplemented by project documentation and repositories, product listings, maker reports, discussion forums, app stores, fabrication experiments and adjacent foam and shadow-board systems. Three Fable 5.2 researchers independently covered browser tools, capture and CAD. The remaining notes expand that coverage and reconcile claims across sources. Source links and intermediate findings are kept beside the claims rather than in a separate undifferentiated bibliography.

- **Browser checks.** Six default STL downloads and one fit-test ZIP were obtained from seven services without signing in. The checks concerned file structure, approximate dimensions or archive contents. [Test log and limits](notes/web-tools.md#test-log).
- **Local checks.** The [CAD survey](notes/cad.md) includes a headless FreeCAD property edit and regeneration, command-line STEP output, a successful OpenSCAD render and version-specific failures. The results apply to the combinations recorded there.
- **Reported experience.** Other people's builds are attributed. Listings, creator claims, untested integrations and blocked pages are identified separately. Prices, available features and release status are snapshots. The catalog is broad but not exhaustive.
- **Unmeasured.** Nothing was sliced or physically printed for this survey. No comparable measurements of long-term retention, whole-drawer labor, total cost or future service availability were established. No paid plans or private data uploads were needed.

The remaining questions concern what should move together, what must remain interchangeable, what sort of change is likely, and how much manual, hosted or local operational work is acceptable in exchange for maintaining less code. No answers are assumed here.
