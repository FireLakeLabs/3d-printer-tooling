# Storage arrangements and how people find things

[Research index](../README.md) · 20 December 2026

The examples below separate the organization of the space from the geometry of its parts. A project write-up demonstrates what someone built. A model listing describes one design. Software documentation establishes advertised functionality. They carry different evidence about everyday use.

## What moves together?

| Unit of organization | Observed use | Practical distinction |
|---|---|---|
| A quantity of interchangeable items | [Robotics workshop users](https://www.chiefdelphi.com/t/gridfinity/476797) describe open cups for hardware and dedicated silhouettes for tools. [A fastener drawer build](https://m3blog.de/en/posts/gridfinity-killer-app/) combines divided cups, stacked trays and specialist drill holders. | A cup holds a changing quantity. A shaped recess makes a missing individual tool visible. |
| A family of similar objects | [Thread spools](https://thangs.com/designer/jrsunday/3d-model/Gridfinity%20Thread%20Storage-196508), [spice jars](https://thangs.com/designer/mavink/3d-model/Gridfinity%20bin%20for%209%20jars%20of%20Verstegen%20herbs%26spices-1302132?image=2117758), or a [field of holes for batteries, pens or bits](https://github.com/TechnikWeber/Genstrio). | Diameter, pitch and count can describe a whole family. Product variation and finger space remain. |
| A particular object | [Kitchen utensils](https://thangs.com/designer/cogspace/3d-model/Gridfinity%20Kitchen%20Drawer%20Organizers%20%28Collection%29-858196) combine generic open troughs with shapes for a masher, measuring cups and other specific tools. | The model author omitted lips to ease retrieval. Exact contours make substitutions harder. |
| A task or session | [Game Master Essentials](https://thangs.com/designer/dsypher/3d-model/Gridfinity%20Game%20Master%20Essentials-673943) groups dice, miniatures, cards and other play aids as modules for the same activity. | Proximity reflects use together even where objects share no dimensions. |
| A rotating working set | [Bradley Gannon’s lab](https://bradleygannon.com/blog/2023/lab-upgrade/) uses matching desk and drawer bases, exchanging bins as projects change. Cords and some tools live on pegboard. | A bin’s location can change frequently. This is a different problem from assigning every item a permanent address. |
| A team kit | [FIRST Robotics teams](https://www.chiefdelphi.com/t/gridfinity/476797) discuss HDX organizers, tool chests, CNC tooling, matching hardware to tools with colors and concern about travel. | Visual completeness, multiple users, transport and return to the right spot matter together. |

## Different ways to use height

The word *angled* describes several distinct geometries.

| What changes | Example | Consequence |
|---|---|---|
| Tool orientation within a repeated slot | [45° pliers rack](https://www.reddit.com/r/gridfinity/comments/1ieoasb) | An everyday build between edge-on and flat. One side accommodates wider heads. |
| Axis of a cutout | [Binforge features](https://binforge.app/features/) list individually tilted inserts. | A tilted hole is useful for simple tool shanks. The feature description alone does not establish an open trough, a shaped bearing surface or a retaining hood. |
| Walls of the bin | [Slanted Gridfinity](https://github.com/cdslug/slanted-gridfinity) tilts walls on a horizontal base and provides an end support. | In the described row the bins lean together. Upper space can extend past a base edge. The whole row matters. |
| Whole bin or mounting surface | [Related designs listed by the slanted-bin author](https://github.com/cdslug/slanted-gridfinity) include TiltFinity and an angled plate. | These are leads from a second author. Compatible angles, print files and retention were not independently established. |
| Number of levels | [Stacked shallow trays](https://m3blog.de/en/posts/gridfinity-killer-app/) or a [case with a removable intermediate tray](https://github.com/zazaulola/gridfinity-case-system). | A lower level may require lifting out a whole upper group. More volume can mean more handling. |

## Enclosures and interfaces beyond the drawer

- **Individual lids.** [Tabbed multi-compartment lids](https://www.mystoopidstuff.com/blog/new-version-20-gridfinity-bins-with-tabbed-lids) address the contents of a single bin. The design notes describe different hinge variants. The page is not a spill-test report.
- **A portable case.** [cq-gridfinity’s rugged box](https://github.com/michaelgale/cq-gridfinity#gridfinityruggedbox) offers a grid lid or a clear window. [Gridfinity Case System](https://github.com/zazaulola/gridfinity-case-system) combines latches, case stacking and trays. One lid closing over the case is different from closing each compartment. No transport or load claims were independently checked.
- **A shelf of project cases.** The [Bookfinity designer’s post](https://www.reddit.com/r/gridfinity/comments/1oswqpp/bookfinity_now_available/) and [linked collection](https://makerworld.com/en/models/1978845-bookfinity-complete-collection) illustrate upright storage. Case thickness, spine identity and internal retention become relevant alongside the grid footprint.
- **A wall interface.** A [Bookfinity shelf designer](https://www.reddit.com/r/gridfinity/comments/1pbno8m/bridging_gridfinity_and_wall_systems_with/) describes versions for Multiboard, openGrid, SKÅDIS and Honeycomb Storage Wall. [GRoG](https://www.reddit.com/r/openGrid/comments/1rhrtx5/introducing_grog/) reverses the relationship by carrying a vertical openGrid panel on a Gridfinity base. These are adapters between systems, not claims that their fasteners are interchangeable.
- **Furniture built around the grid.** [Modular Drawers](https://github.com/smkent/modular-drawers-gridfinity) interlocks housings directly. This changes what has to be printed and assembled, independent of bin design.

## Identification, retrieval and stock

A visual label, a location record and a stock count answer different questions. The last column is an inference about ongoing work, even when no personal code is involved.

| Approach and source | What is recorded | Ongoing dependency |
|---|---|---|
| Color and empty profiles in the [robotics examples](https://www.chiefdelphi.com/t/gridfinity/476797) | Equipment group or which item is missing | A shared, legible convention. No separate inventory required. |
| [Label tabs or replaceable plates](https://www.gridfinitylayouttool.com/docs/designer/labels-and-text) | Direct text, adhesive paper or interchangeable markers | Integral text ties identity to the part. Removable media can change with contents. |
| [Gridfinity Labels](https://gridfinitylabels.com/) | Browser-generated PNG with batch and QR options | Physical print, scale and label placement. A code containing text differs from a link to a record. |
| [CNC Kitchen label generator](https://github.com/CNCKitchen/gridfinityLabelGenerator) and [GFLabel](https://pypi.org/project/gflabel/) | In-browser embossed STL labels or locally generated labels for multiple physical formats | Matching the receiver geometry. GFLabel is a Python package usable at the command line. |
| A named location and quantity, as in [Kowal’s workshop](https://aleksander-kowal.pl/en/blog/workshop-inventory-check-first-buy-later) | Drawer code, item photos, approximate count and QR labels | The author had an inventory before the proposed Gridfinity conversion. A spreadsheet could represent these fields too, an inference without a software integration claim. |
| [Troves](https://github.com/romland/Troves) | A grid over a drawer photograph with manual assignment or machine-assisted recognition | Mapping and correcting entries after moves. Automated recognition is a project claim. |
| [Gridfinity Organizer](https://github.com/simonpetermaier/Gridfinity-Organizer) | Cabinets, drawers, grid positions, QR-labelled bins and contents. Documents backups and CSV/SQL export. | Self-hosted Docker and database, reachable QR destinations, backup and restoration. |
| [PCB Parts Client](https://github.com/vincent-uden/pcb-parts-client) | Components, bin locations, quantities and project bills of material | Stock transactions and component data, alongside a desktop GUI or CLI. |
| [Litfinity](https://www.youtube.com/watch?v=7WAhquGQq3o) and [Smart Gridfinity](https://www.youtube.com/watch?v=y0jUn3OTQTg) | Search linked to physical light cues | Demonstration leads from the creators’ video descriptions. Hardware, address mapping and controller support remain. No code or video build was reproduced. |

**An important difference when bins move.** A label attached to a bin follows it. A coordinate on a drawer photograph stays behind. A QR code carrying a stable bin ID can continue to identify the contents after a move, but it cannot tell someone where the bin went without an updated location. This distinction follows from the data each system records.

[Parts and materials](sourcing.md) · [Compatibility notes](interfaces.md)
