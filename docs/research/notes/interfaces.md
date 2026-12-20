# What fits what

[Research index](../README.md) · Sources and design notes · 20 December 2026

Gridfinity defines a relationship between parts. A usable drawer involves several other relationships. The distinction matters because changing one component can leave the others intact.

## What the references establish

[Zack Freedman’s introduction](https://www.youtube.com/watch?v=ra_9zU-mnl8) and [the unofficial wiki](https://gridfinity.xyz/) give the origin and purpose. The [community specification](https://gridfinity.xyz/specification/) calls itself a work in progress. [Stu142’s drawings](https://github.com/Stu142/Gridfinity-Documentation) detail mating profiles. A [dimensioned implementation from Gridfinity Builder](https://gridfinity-docs.securedev.codes/reference/specification.html) separates interface dimensions from that application's defaults. These sources have different authority. A generator default does not establish a universal rule.

| Relationship | What the sources describe | What remains variable |
|---|---|---|
| Drawer to grid | Repeating 42 mm horizontal pitch. [cq-gridfinity](https://github.com/michaelgale/cq-gridfinity#gridfinitydrawerspacer) documents separate spacer pieces for residual space. | Actual drawer width at different heights, rounded corners, stops, taper, seams, access to the back and any intentional ungridded strip. |
| Grid to module | In [Builder’s implementation](https://gridfinity-docs.securedev.codes/reference/specification.html), outside size along an axis is 42 mm × cell count minus **0.5 mm once**. A two-cell bin is 83.5 mm across. Chamfered feet mate with sockets. | Clearance for printing, plate joining method, plain or retained fit. Scaling a finished model in the slicer also scales its mating profile. |
| Module to module | Nominal 7 mm height units. In Builder a 4U body including the feet is 28 mm. Its particular stacking lip takes the total to 31.8 mm. The next foot nests in the lip. | Lip type, lid, whether the underside is supported over gaps, and how each generator reports height. The foot sits down in the plate, so adding full plate height and full bin height can overcount. |
| Module to contents | Straight walls, a scoop, label shelf, dividers, corner fillets and a floor consume different amounts of the outside envelope. [Builder’s worked example](https://gridfinity-docs.securedev.codes/reference/specification.html) separates nominal inner width from the opening. | Object shape, protrusions, moving parts and the points that can bear weight. Horizontal bin clearance is unrelated to tool clearance. |
| Contents to user | [A kitchen collection](https://thangs.com/designer/cogspace/3d-model/Gridfinity%20Kitchen%20Drawer%20Organizers%20%28Collection%29-858196) omits stacking lips for access. The [Gridfinity Eco author](https://github.com/jrymk/gridfinity-eco) reduced the label intrusion to make small parts easier to reach. | Finger space, visibility, tilt or translation needed for removal, reach past other objects and whether the entire bin comes out. |

A project's nominal U value therefore answers only part of a clearance question. A useful distinction for comparing sources is the installed height of the empty hardware, the installed height with contents and the space swept while taking something out.

## Baseplates and restraint

| Family | Evidence | Dependency or limitation |
|---|---|---|
| Open frame | [Freedman’s original baseplates](https://thangs.com/designer/models/3d-model/60925) include a low frame. Its sockets locate the feet with no added hardware. | Little resistance to lifting. The whole grid may still move relative to a drawer. |
| Weighted or mechanically secured | The [same collection](https://thangs.com/designer/models/3d-model/60925) describes rubber feet, weight pockets and M3 attachment. [Gridfinity Extended](https://docs.ostat.com/docs/openscad/gridfinity-extended/base-plate/) distinguishes weighted and magnet variants. | Added parts and thickness. A weighted bench plate addresses tipping or sliding of the assembly. |
| Magnetic | [The community reference](https://gridfinity.xyz/specification/) describes nominal 6 × 2 mm magnets. [Practitioner notes](https://gridfinity.tools/) discuss steel backing, polarity and imperfect press fits. | Magnets are optional. Opposing arrays require consistent placement and orientation. Pocket size can differ from nominal magnet size. |
| Latching | [Clickfinity OpenSCAD](https://github.com/IamMrCupp/clickfinity-openscad) describes flexible tongues, printable test tiles, released STLs and keyed joins. [Gridfinity Eco](https://github.com/jrymk/gridfinity-eco) describes a related ClickPlate. | Printer and material matter. The first author reports PETG tests. The second warns of PLA creep for that spring design. Neither establishes universal pull force or durability. |
| Connected sections | [DrawerForge](https://github.com/Oliver-Johnson/DrawerForge) splits a larger plate into printable pieces and generates connectors. [ClickFinity Refined](https://thangs.com/designer/smittyrn/3d-model/ClickFinity%20Refined%20-%20Integrating%20Gridfinity%20Refined%20with%20Clickfinity.-895807) combines two community designs. | A connector joining plates and a catch holding a bin do different jobs. Two plates can accept the same bins while using incompatible edge connectors. |

**Separate failure modes.** A plate sliding in the drawer, a bin lifting from its socket, a tool bouncing out of its holder and small parts crossing between bins in a closed case are four different events. The [robotics teams’ discussion](https://www.chiefdelphi.com/t/gridfinity/476797) contains examples of filled drawers staying put and separate concerns about parts mixing in transit. The printed cutters in the prior work illustrate the third event. Plate magnets alone would not have changed the shape of that pocket.

## Exceptions to a rectangular grid

- **Subdivide inside the bin.** A divider can put several SKUs in one footprint without changing the interface below. In [Gridfinity Creator](https://github.com/jeroen94704/gridfinitycreator) the compartment counts along the two axes are independently configurable. Small parts then travel together.
- **Change the feet.** [Half-grid mode](https://gridfinitylayouttool.com/docs/designer/size-and-shape) can put half-size feet along a chosen edge. A regular cell with a divider, a half-cell foot, a half-pitch plate and a uniformly scaled print are geometrically distinct. The size label alone doesn't prove a match.
- **Change the upper outline.** The [same designer](https://gridfinitylayouttool.com/docs/designer/size-and-shape) supports nonrectangular footprints. [Binforge](https://binforge.app/features/) lists off-grid extensions. Space above an unused edge can become storage, at the expense of interchangeability at other positions.
- **Change the enclosure.** [Modular Drawers](https://github.com/smkent/modular-drawers-gridfinity) supplies interlocking printable drawer housings with a grid option. The drawer can be designed around the modules. This reverses the dimensional constraint and adds the fabrication of the furniture.
- **Leave part of the drawer conventional.** In [New Screwdriver’s evaluation](https://newscrewdriver.com/2025/03/16/dovetail-storage-grid/), unused edge space and filament drove a different design for a fastener drawer. This is a counterexample to assuming that every surface benefits equally from a grid.

## Cross-system compatibility evidence

A [laser versus FDM experiment](https://maihde.github.io/projects/laser_vs_3dprint_gridfinity/) found that the author's cut and printed boxes seated in the bases but did not stack symmetrically. A cut box could go on either type, while a printed box needed another printed box beneath. That observation applies to those profiles and material thicknesses. It illustrates the difference between mating to a plate and stacking on another module.

The sources report designs and individual experiences. No inter-brand gauge study, certified interchangeability matrix or load rating applicable across designs was found in this survey.
