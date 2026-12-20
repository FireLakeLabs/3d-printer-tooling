# Getting physical parts without owning generator code

[Research index](../README.md) · 20 December 2026

These are different ways for a shape to reach the drawer. Each row describes who supplies the geometry and where work remains. Prices are examples from listings, before shipping or local taxes. No purchases, quotations, print trials or independent fit checks were made.

## Download and reuse

| Source | What it exposes | What the listing alone cannot establish |
|---|---|---|
| [Thangs Gridfinity category](https://thangs.com/category/Tools%20%26%20Organizers/Gridfinity) and [Freedman’s baseplates](https://thangs.com/designer/models/3d-model/60925) | Direct model discovery, designer collections, variants, comments and sometimes links to editable originals. | Continued source access. Comments on the baseplates report authorization problems with the Fusion links. |
| [Jeff Barr’s Gridfinity Catalog](https://github.com/jeffbarr/gridfinity-catalog) | Cross-site index with footprints, formats and dates. Includes Printables, MakerWorld, Thingiverse, Thangs and further sources. Entries cover complete cases, furniture-specific bases, adapters and measuring aids as well as bins. | Indexing does not establish dimensional accuracy, license for a particular reuse, or continued availability. |
| [gridfinity.tools](https://gridfinity.tools/) | A practitioner’s selection of designs, tools and build notes on magnets and practical fit. | Individual experience, with different assumptions from an immobile drawer or travelling case. |
| [Clickfinity releases](https://github.com/IamMrCupp/clickfinity-openscad/releases) and [the repository](https://github.com/IamMrCupp/clickfinity-openscad) | The author describes prepared models, keys and test tiles alongside adjustable OpenSCAD source. | A file collection may cover only preset dimensions. Released meshes and the development branch can differ. |
| [Bookfinity launch and discussion](https://www.reddit.com/r/gridfinity/comments/1oswqpp/bookfinity_now_available/) and [model collection](https://makerworld.com/en/models/1978845-bookfinity-complete-collection) | An enclosing system with its own accessories, plus user discussion of lid fit, print-bed limits and variants. | The linked model listing is a discovery lead from the designer's post. The individual downloads were not inspected. |

### How much of the tool must match?

- **Function only.** [A flexible 1×3 insert](https://thangs.com/designer/Hideout%20Hobbyist/3d-model/Gridfinity%20Flexible%20Insert%20Tool%20Holder-1032349) grips a range of small tools with flexible slots. The maker reports the insert can ride up if sized poorly, and top-heavy tools can tip the assembly. [A separate TPU build](https://www.reddit.com/r/gridfinity/comments/1bb6pum) uses compliant inserts against rattling.
- **One or two controlling dimensions.** [Thread spool blocks](https://thangs.com/designer/jrsunday/3d-model/Gridfinity%20Thread%20Storage-196508) are grouped by diameter. [A needle-file rack](https://thangs.com/designer/upaulnight/3d-model/13%20Needle%20File%20Holder%2C%20Gridfinity%201x1-452195) takes 13 roughly 5 mm handles upright in one cell. Its author calls out the high center of gravity. It illustrates why a search hit for the right noun can still be wrong for the available height.
- **Family resemblance.** [A pliers rack](https://www.reddit.com/r/gridfinity/comments/1ieoasb) uses five repeated angled slots and one open side for irregular heads. A [modular socket, wrench and driver system](https://www.reddit.com/r/gridfinity/comments/1i32gh6) offers Gridfinity and dovetail variants. The maker reports the dovetail variant fits poorly with baseplates.
- **Exact product.** Even a [holder for one brand of spice jar](https://thangs.com/designer/mavink/3d-model/Gridfinity%20bin%20for%209%20jars%20of%20Verstegen%20herbs%26spices-1302132?image=2117758) had to accommodate roughly 2 mm of variation in the author's jars. The [Snapmaker tool set listing](https://space.snapmaker.com/en/model/24917-snapmaker-tool-set-holder-magnetic-gridfinity) confirms a named design exists. Its title alone cannot establish a match to a particular U1 cutter revision.
- **Existing case.** [Atucom’s flat adapters](https://thangs.com/designer/atucom/3d-model/Gridfinity%20Adapters-61462) attach a case or fixture to standard feet. An F3D file is listed as well. Here the existing case supplies all the tool-specific geometry. Attachment height, case overhang and access to the latch remain physical questions.

This is a non-exhaustive sample. Some model platforms restricted direct retrieval. A missing search result is weak evidence that no suitable model exists.

## Buy or commission the physical object

| Offer observed | Boundary of service | What remains with the owner |
|---|---|---|
| [PlyCreations kit](https://www.plycreations.com/workshop-products/p/gridfini-complete-kit) | US$56 listing for four connectable 5×5 plates and 21 bins. Described as magnet-ready. | Matching a fixed assortment to contents and furniture. Magnet-ready describes pockets. |
| [Mandarin 3D](https://mandarin3d.com/catalog/gridfinity-bins) | Configurable printed PLA bins sold by footprint and height. | Specifying the size and checking the selected variants. |
| [3D Prints Fast](https://3dprintsfast.com/systems/gridfinity) | Offers US printing of a planned drawer, a single bin, traced tools or a supplied file. | Measurements, service terms, fulfillment and availability of editable files for later changes. |
| [Delta 3D Studios mDOS](https://delta3dstudios.com/mdos-starter-kit-gridfinity-compatible-modular-desktop-organizer/) | Desktop kit and modules. Vendor invites inquiries about custom designs. | Custom work is an inquiry, with availability, cost and file delivery unconfirmed. |

A purchased part, a downloadable model and a modifiable project are three different deliverables. The offers above establish routes to parts. No presumption is made that a purchase includes source geometry or that a marketplace file permits commercial fulfillment.

## Fabrication alternatives and their evidence

| Approach | What has actually been described | Where effort moves |
|---|---|---|
| Ordinary FDM with reduced material | [Gridfinity Extended cup comparisons](https://docs.ostat.com/docs/openscad/gridfinity-extended/cup-optimisations/) illustrate how eliminating attachment features or a flat inner floor changes material use. | A ridged bottom and fewer attachment options may be acceptable for some contents. |
| Spiral vase | [Gridfinity Rebuilt](https://kennetek.github.io/gridfinity-rebuilt-openscad/vase/) separates the bin from its feet so the thin wall can be printed continuously. | Matching slicer settings and gluing components. This is a special design, not a universal slicer switch for ordinary bins. |
| Laser-cut stock | Browser forms in Boxes.py for [bases](https://boxes.hackerspace-bamberg.de/GridfinityBase?language=en) and [trays](https://boxes.hackerspace-bamberg.de/GridfinityTrayLayout?language=en). [Phusck](https://github.com/Phusck/Phusck-Laser-Rhino-Gridfinity) supplies cut-ready PDFs, Rhino files and Grasshopper generation. | Sheet thickness, kerf, joints, material, assembly and differences in stacking profiles. The cut-ready files and source offer different levels of control. |
| Foam in a standard shell | A [community proposal and objections](https://www.reddit.com/r/gridfinity/comments/1hkxxog) describe cutting foam to fit reusable bins. Commercial [foam and shadow board systems](capture.md#5-adjacent-foam-and-shadow-board-tools) provide other forms of capture. | Hand cutting or a separate service. The discussion asks whether the bin adds value over loose foam blocks. This was a proposal, not a demonstrated compatibility test. |
| Folded cardboard | [Andrin Schmid’s MIT course log](https://pub.cba.mit.edu/863.26/andrin.schmid/weeks/week2/) follows a photographed tool through SVG cut and score patterns, folded walls and layered internal cutouts. | The author produced working boxes but explicitly reported that the feet still did **not** seat properly. Experimental evidence only. |

### A rare comparison with measured machine times

[RandomWalking’s side-by-side build](https://maihde.github.io/projects/laser_vs_3dprint_gridfinity/) reports 4 minutes and US$0.10 of plywood for a 2×2 laser-cut base versus 16 minutes and US$0.09 of PLA for the printed base. The author also reports 17 minutes for a divided cut box versus 95 minutes for a printed 2×2×6U one. These are that maker's machines, stock, profiles and geometries. They do not price assembly, labor, equipment or an entire drawer. The same report identifies asymmetric stacking compatibility across the two methods.

[Back to physical interfaces](interfaces.md) · [More examples in use](uses.md)
