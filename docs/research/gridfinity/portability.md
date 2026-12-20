# What survives if a tool changes?

[Research index](README.md) · 20 December 2026

“Can I reprint it?”, “Can I change the jaw clearance?” and “Can I move the whole drawer into a different editor?” are three different questions. These distinctions come from file-format and application documentation. No round-trip imports or restoration tests were run.

## What is in the saved result?

| Result | What can survive | Missing or dependent information |
|---|---|---|
| Purchased component or existing case on an [adapter](https://thangs.com/designer/atucom/3d-model/Gridfinity%20Adapters-61462) | The physical arrangement and any measurements or order details kept separately | The supplier or original part may be necessary to duplicate it. No digital design is implied. |
| [STL](https://help.prusa3d.com/article/saving-projects-as-3mf_1773?product=sl1) | Surface triangles for a finished part | The dimension names, tool model, layout and design operations do not travel with it. A mesh can still be remixed. |
| [3MF model](https://3mf.io/spec/) | A manufacturing package supporting units, multiple objects and optional extensions | The extension alone does not tell us whether an editor can restore the generator's controls. |
| [PrusaSlicer project 3MF](https://help.prusa3d.com/article/saving-projects-as-3mf_1773?product=sl1) | Objects, parameters, modifiers and slicer settings in a project | Reopening in the originating slicer differs from importing the geometry elsewhere. [Prusa's negative volume documentation](https://help.prusa3d.com/article/negative-volume_238503) describes a subtraction evaluated during slicing. A base STL alone can be missing the cavity. |
| [STEP imported in Fusion](https://help.autodesk.com/view/fusion360/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FImported-files-do-not-contain-timeline-features-in-Fusion-360.html) | Geometry that can serve as a starting point for further CAD operations | The originating parametric timeline does not come across. [PrusaSlicer](https://help.prusa3d.com/article/supported-file-formats_1772?product=prusaslicer) triangulates STEP on import. Different recipients use the same file differently. |
| [SVG outline](https://docs.ostat.com/docs/openscad/gridfinity-extended/custom-cutout/) or [Pocketry SVG/DXF](https://github.com/wcscr/pocketry) | A contour independent of a particular bin. Some tools also export offsets or notches. | Scale conventions, closed paths, pocket depth and which outline represents the real object. A clearance-adjusted contour can accidentally receive another offset. |
| [Native FreeCAD workbench object](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench) | Parameters for supported features within a CAD document | Recomputing custom objects can depend on the add-on. An FCStd containing only a script-generated final solid need not expose the script's dimensions as editable properties. |
| [OpenSCAD Customizer presets](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Customizer) | Named parameter sets in JSON. [OpenSCAD’s command reference](https://github.com/openscad/openscad/blob/master/doc/openscad.1.in) also exposes parameter-file and set selection. | The preset needs compatible SCAD code, its dependencies and the right parameter names. Storing settings requires no personal generator code. |
| [Bin design JSON](https://gridfinitylayouttool.com/docs/designer/save-and-reuse), [DrawerForge design](https://github.com/Oliver-Johnson/DrawerForge), [Pocketry backup](https://github.com/wcscr/pocketry) | Different projects preserve different units of work, from a single bin's settings to a drawer or a library of outlines. | A readable file is not evidence of a shared schema. No general cross-import among these projects was established. |
| [Binforge state in URL](https://binforge.app/features/) or [Layout Tool shared layout](https://www.gridfinitylayouttool.com/docs/sharing/share-links) | The former documents encoded design state. The latter describes a link to a shared copy that can update after edits. | A link can represent stored data or a pointer to a service. Both require something that understands the data. A live link may cease to represent the original version. |
| [Gridfinity Organizer CSV or SQL](https://github.com/simonpetermaier/Gridfinity-Organizer) | Inventory or database state, depending on export | Records of contents and positions cannot reproduce the holders. CSV import and full database restore have different scope. |

## How much code belongs to the user?

These are ways projects are distributed, not ratings. The same project can occur in several rows.

| Mode | Example | Personal source code required for the described use | Other continuing dependencies |
|---|---|---|---|
| Finished goods or files | [Kit](https://www.plycreations.com/workshop-products/p/gridfini-complete-kit), [published models](https://github.com/jeffbarr/gridfinity-catalog) | None | Finding the right variant, availability, physical fit, print settings where applicable |
| Browser application | [Binforge](https://binforge.app/features/), [Pocketry](https://github.com/wcscr/pocketry) | None for exposed features | Browser storage, backups, application availability, feature limits |
| Hosted service | [Tracefinity](https://tracefinity.net/), [Tooltrace](https://www.tooltrace.ai/pricing) | None for exposed features | Plan limits, account continuity, data handling, export access |
| Locally installed editor or add-on | [FreeCAD workbench](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench), [PrusaSlicer](https://help.prusa3d.com/article/negative-volume_238503) | None for documented GUI operations | Application and add-on compatibility, editable project files, manual modeling |
| Upstream program with controls | [Modular Drawers](https://github.com/smkent/modular-drawers-gridfinity), [GFLabel](https://pypi.org/project/gflabel/) | None for existing options, even if the upstream program is SCAD or Python | Local runtimes, options, versions and sometimes command syntax |
| Locally operated application | [Tracefinity](https://github.com/tracefinity/tracefinity), [Gridfinity Organizer](https://github.com/simonpetermaier/Gridfinity-Organizer) | No application source changes required for the documented deployments | Installation, model downloads or a database, upgrades, backups and any remote providers selected |
| Agent or CLI wrapping an existing generator | [Gridfinity generator skill](https://github.com/LucaKaufmann/gridfinity-generator-skill), [photo bin skill](https://github.com/davideellis/gridfinity-bin-skill) | None if the published actions suffice | The first needs Python, OpenSCAD and Gridfinity Extended. The second has a specific reference plate and print assumptions. Natural language does not remove those dependencies. |
| Custom calls, modified generator or fork | [cq-gridfinity](https://github.com/michaelgale/cq-gridfinity) custom class usage, [Extended's custom plate pattern](https://docs.ostat.com/docs/openscad/gridfinity-extended/base-plate/) | Whatever custom logic, edits or integration must be retained to regenerate the result | Remembering intent, testing changes, reconciling upgrades. A one-off generated solid can be kept independently, with less editability. |

An upstream maintainer's source, a user's saved dimensions, and a user's fork have different maintenance implications. A GUI can leave substantial recurring work per object. A local executable can use upstream code unchanged. A self-hosted application introduces operational work even when it needs no private patches.

[Web applications](notes/web-tools.md) · [CAD and slicers](notes/cad.md) · [Object capture](notes/capture.md)
