# Browser-based Gridfinity planners, generators and configurators

[Research index](../README.md) · [Additional tools and conflicting claims](field-notes.md) · 20 December 2026

This note covers zero-install web tools for drawers,
baseplates, bins and holders. Photo-to-shape tools and CAD plugins are covered by
other notes and appear here only where a web tool bundles them. This note records
what exists and what was observed. It makes no recommendation.

## How to read the evidence

Every claim carries one of three labels.

- **Tested**: I loaded the live site on 2026-12-20 in headless Chromium (1440 × 900,
  no sign-in, default parameters) and recorded what rendered, what the browser
  stored, which hosts it contacted, and whether a file downloaded. Downloaded STL
  files were checked for a consistent binary header and a plausible bounding box.
  Nothing was sliced or printed, so "tested" never means "fits".
- **Docs**: the claim comes from the project's own README, site text, pricing page
  or licence file. It is the author's statement, not a verified fact.
- **Listing**: the claim comes only from a third-party index entry, usually written
  by the tool's author.

"No generation request observed" means the browser sent no non-GET request other
than analytics while producing the file. That is consistent with local generation
but does not prove it.

## Size and churn of the field

The community index [gridfinity-catalog](https://github.com/jeffbarr/gridfinity-catalog#online-generators)
lists more than 60 online generators. About half of the dated entries were added
between October and December 2026, and several are sections of general "3D print
utility" sites rather than Gridfinity projects (Listing). Catalog dates show when a tool appeared in that index. They do not establish its launch date or maintenance outlook.

The following engine families recur in the documented tools. The output column describes these applications, not every capability of the underlying engine.

| Engine | Where it runs | Outputs seen or listed | Tools stating it |
| --- | --- | --- | --- |
| OpenCascade (B-rep) compiled to WebAssembly | Browser | STL, STEP, 3MF | Gridfinity Layout Tool, via [brepjs](https://github.com/andymai/brepjs) |
| manifold-3d (mesh CSG) compiled to WebAssembly | Browser | STL, 3MF (no STEP) | [Gridfinity Builder](https://github.com/tunelko/gridfinity-BambuLab-3D#project-and-acknowledgements), [StoreForge](https://github.com/jaak0b/StoreForge#why-this-exists), [PrintKit](https://github.com/YokiToki/printkit#what-you-get), [Binforge](https://binforge.app/pricing), [sitnikov generator](https://sitnikov.github.io/gridfinity-bin-generator/), [SliceDock](https://slicedock.com/gridfinity-generator/) |
| OpenSCAD scripts | Browser (WebAssembly) or server | STL | [Gridfinity Center](https://github.com/alextac98/gridfinity-center#how-it-works), [GridFlock](https://github.com/yawkat/gridflock), [Web OpenSCAD Customizer](https://github.com/vector76/Web_OpenSCAD_Customizer), Perplexing Labs (server), MakerWorld customiser |
| CadQuery (B-rep, Python) | Server | STL, STEP | [Gridfinity Creator](https://github.com/jeroen94704/gridfinitycreator#gridfinity-creator), [Gridfinity Refinery](https://gridfinity.us/) (as one of three renderers) |

## Main comparison

Tools with a public source repository or a distinct role. "State" means what a
user can save, reopen and edit later.

| Tool | Does | Inputs | Outputs | Editable state | Runs where | Source and licence | Cost and access | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Gridfinity Layout Tool](https://gridfinitylayouttool.com) (upstream) | Drawer planner, bin designer, baseplate generator, print list | Drawer size in units or mm, drag-and-drop bins in layers, bin parameters, pen-drawn or scanned cutouts | STL, STEP, 3MF; layout JSON and archives | Browser storage by default; optional cloud sync and share links | Browser; cloud features include sharing, sync and collaboration | [AGPL-3.0](https://github.com/andymai/gridfinity-layout-tool#license), public repo, PRs not accepted | Free, no account, [Ko-fi funded](https://github.com/andymai/gridfinity-layout-tool#supporters) | Tested + Docs |
| [Perplexing Labs generator](https://gridfinity.perplexinglabs.com/) | Hosted front-end for many community OpenSCAD models | Numeric parameter forms per model | STL | "Save" and "Sign in" exist; storage model not examined | Server-side render | Host source unknown, third-party models | Free to generate; donation link; a US-only print-order cart exists | Tested |
| [Gridfinity Generator (.com)](https://gridfinitygenerator.com/llms.txt) | Box, baseplate, STL-subtraction cutout, collections | Parameters; imported STL for cutouts; space and printer size | STL, STEP, GLB. Cutouts exclude STEP | Cloud library with account; none without | Unknown | No public source located, Flinck Technologies AB | Free export; paid tiers buy saved-model slots | Docs + partly tested |
| [Gridfinity Creator](https://gridfinity.bouwens.co/) | Baseplate, divider, light, solid and holey bins | Web forms | STL, STEP | None | Server (CadQuery, Flask) | [CC BY-NC-SA 4.0](https://github.com/jeroen94704/gridfinitycreator#license) | Free; Docker self-host | Tested + Docs |
| [GridFlock](https://gridflock.yawk.at/) | Segmented baseplates with puzzle connectors | Plate size, bed size, many options | STL | Whole configuration in the URL | Browser | [MIT and CC-BY 4.0](https://github.com/yawkat/gridflock/blob/main/LICENSE) | Free | Tested + Docs |
| [Gridfinity Center](https://gridfinity.alextac.com/bin-generator) | Bin, grid and (alpha) label generators | Parameters in units, mm or inches | STL | Last settings in localStorage | Browser (OpenSCAD WebAssembly) | [GPL-3.0](https://github.com/alextac98/gridfinity-center#license) | Free | Tested + Docs |
| [Gridfinity Extended on MakerWorld](https://makerworld.com/en/models/481168-gridfinity-extended) | Bins, baseplates, drawers, item holders | OpenSCAD customiser parameters | Hosted output unverified | Unknown | MakerWorld servers | [GPL-3.0 scripts](https://github.com/ostat/gridfinity_extended_openscad) on a proprietary platform | Unknown; page blocks scripted access | Docs only |
| [Gridfinity Builder](https://gridfinity.securedev.codes/) | Multi-bin layout editor with 3D inspection | Grid or printer preset, placed bins, bin parameters | ZIP of 3MF + STL; layout JSON | localStorage, JSON import/export, share link, optional Gist | Browser | Public repo, [no licence file](https://github.com/tunelko/gridfinity-BambuLab-3D) | Free | Tested + Docs |
| [StoreForge](https://storeforge.jaak0b.at) | Print-queue planner: bins from a screw list, photo or STL cavities, baseplates, labels | Typed sizes, pasted hardware list, photo, STL | STL per part; 3MF build plate for Orca Slicer | localStorage; backup import/export | Browser | [MIT](https://github.com/jaak0b/StoreForge) | Free | Docs + page load |
| [PrintKit](https://printkit.tamat.dev/) | Box, baseplate, cutout (photo, STL or simple shape) | Parameters in mm or inches | STL, 3MF with Bambu presets | localStorage and IndexedDB | Browser | [MIT](https://github.com/YokiToki/printkit) | Free | Docs + page load |
| [Gridfinity Studio](https://gridfinity.ftdesign.at/) | Drawer-fit planner that hands values to a MakerWorld model | Drawer length and width, drawn bins, optional photo measure | ZIP of prints; text print list; share link | Share link; local save not confirmed | Browser plus own event endpoint | Unknown | Free | Tested (no download) |
| [Extrabold baseplate generator](https://www.extrabold.tools/gridfinity-baseplate) | Baseplates with bed splitting | Dimensions, printer, sketch or path shapes | 3MF | Configuration in the URL | Unknown | Unknown | Free; public MCP endpoint | Docs |

## Notes on each main tool

### Gridfinity Layout Tool (upstream, andymai)

- **Docs.** The README lists a layout planner with stacked layers, a 3D preview, a
  parametric bin designer, a baseplate generator with automatic splitting, a print
  list with filament, time and cost estimates, cloud sharing, cloud sync through
  Google or GitHub sign-in, and offline use as an installable app
  ([README features](https://github.com/andymai/gridfinity-layout-tool#features)).
- **Docs.** Stated non-goals: no slicing, no general CAD beyond the Gridfinity
  spec, no required account
  ([README scope](https://github.com/andymai/gridfinity-layout-tool#scope)).
- **Docs.** Geometry comes from brepjs, the same author's Apache-2.0 wrapper around
  OpenCascade compiled to WebAssembly
  ([README](https://github.com/andymai/gridfinity-layout-tool#built-with),
  [brepjs](https://github.com/andymai/brepjs)).
- **Docs.** A container image serves the planner, designer and every exporter as
  static files. Share links, sign-in, sync, the community showcase, collaboration
  and phone scan are not in the image
  ([self-hosting guide](https://github.com/andymai/gridfinity-layout-tool/blob/main/docs/self-hosting.md)).
  The same guide says browser storage is per origin, and that saved baseplate
  designs have no export of their own outside a layout.
- **Docs.** The repository documents hand-authorable JSON formats for layouts and
  bin designs
  ([docs/schemas](https://github.com/andymai/gridfinity-layout-tool/tree/main/docs/schemas)).
- **Docs.** The API notes describe a public MCP server with tools for drawer fit,
  layout planning, baseplate splitting, bin sizing, print estimates and bin design,
  plus account-scoped tools behind OAuth. Each is gated by a server flag
  ([api/README](https://github.com/andymai/gridfinity-layout-tool/blob/main/api/README.md#mcp-server-mcpts-_libmcp)).
  I did not test whether these are switched on for the public site.
- **Docs.** "Open source but not open contribution": unsolicited pull requests are
  closed
  ([CONTRIBUTING](https://github.com/andymai/gridfinity-layout-tool/blob/main/CONTRIBUTING.md#pull-requests)).
- **Repo facts (GitHub API, 2026-12-20).** 689 stars, 63 forks, created 2026-01-08,
  pushed the same day I looked, latest release tagged 4.591.0 on 2026-12-20.
- **Tested.** The site loaded at version 4.592.0 with no sign-in and showed
  "Working locally". It created four IndexedDB databases and a set of localStorage
  keys, and registered a service worker. On the designer page the default 2 × 2 × 3
  bin exported as a binary STL with consistent size (4,606 triangles, 83.5 × 83.5 × 25.4 mm). The
  baseplate page exposed four connector styles (dovetail, puzzle, puzzle key, snap
  clip), per-side padding and manual split
  lines.
- **Tested.** During that session the browser contacted the app's own domain, a
  feature-flag subdomain, and Google Fonts. The export sent one POST to a
  telemetry endpoint on the app's domain. Plain scripted HTTP requests to the site
  returned 429 with a bot challenge, so that method did not work in this test.

### Perplexing Labs generator

- **Tested.** One site hosts generators for Gridfinity Rebuilt, Gridfinity
  Extended, GridFlock, Anylid lids, Rugged Box, Basket, Cullenect labels, openGrid,
  Underware, Honeycomb Storage Wall and Multiboard
  ([site](https://gridfinity.perplexinglabs.com/)). It is a wrapper: each model
  page links to the third-party OpenSCAD source.
- **Tested.** Generation is server-side. Pressing "Download STL" sent a POST to
  the site's generation endpoint and returned a readable STL (6,860 triangles,
  41.5 × 41.5 × 45.6 mm) with no sign-in.
- **Tested.** The page also offers "Sign in", "Save", an "EasyPrint" button and a
  cart that states purchases are US-only with $7 shipping. I did not examine what
  is sold. The page loaded Google advertising and Reddit tracking scripts.
- **Unknown.** Whether any generator or feature is paid, what "Save" stores, and
  the site's own licence. A third-party listing calls it free
  ([printer.tools](https://printer.tools/tools/perplexing-labs-gridfinity)).
- **Docs (third party).** GridFlock's author describes this host as "a bit more
  stable" than GridFlock's own generator
  ([GridFlock README](https://github.com/yawkat/gridflock#gridflock)).

### Gridfinity Generator (gridfinitygenerator.com)

- **Docs.** Boxes, baseplates with matching connection clips, cutouts made by
  subtracting an imported STL from a solid box, and collections that arrange saved
  models in a space. Exports STL, STEP and GLB; cutouts export STL and GLB only;
  3MF is not supported. Custom unit sizes are allowed
  ([llms.txt](https://gridfinitygenerator.com/llms.txt)).
- **Tested (page read).** The pricing page showed Free at €0 with 20 saved models,
  Standard at €6 a month with 200, and Premium at €20 a month with 1,000. All
  three list unlimited exports
  ([pricing](https://gridfinitygenerator.com/en/pricing)). The editor's collection
  screen says "Sign in or create a free account to save".
- **Unknown.** Geometry engine, where generation runs, and source availability. No
  repository was found.

### Gridfinity Creator (jeroen94704)

- **Docs.** A Flask and CadQuery web app that builds models on the server and
  returns STL or STEP. Components: baseplate, divider bin, light bin, solid bin,
  and a holey bin with a grid of user-defined holes
  ([README](https://github.com/jeroen94704/gridfinitycreator#available-components)).
- **Docs.** The author offers the hosted instance with "no uptime guarantees", and
  the site itself warns it is alpha software that may "cease to exist at any
  moment" ([site](https://gridfinity.bouwens.co/)). Bin width and length are capped
  at 6 units there.
- **Docs.** Licence is CC BY-NC-SA 4.0, which is non-commercial. Self-hosting is a
  Docker build ([README](https://github.com/jeroen94704/gridfinitycreator#installation-and-deployment)).
- **Tested.** A 2 × 2 baseplate generated through the form as a readable STL
  (84 × 84 × 4.7 mm). No preview, no saved state.

### GridFlock (yawkat)

- **Docs.** A baseplate generator for small beds: it cuts a plate into bed-sized
  segments joined by puzzle connectors, with options for magnets, click latches,
  filler cells, edge adjustment and an openGrid adapter. It reuses Gridfinity
  Rebuilt for the baseplate cutter and describes itself as a clean-room alternative
  to GridPlates and GRIPS ([README](https://github.com/yawkat/gridflock#gridflock)).
- **Tested.** The web generator states that every change is saved in the URL. The
  default plate downloaded as a readable STL (30,308 triangles, 381 × 264 × 4.7 mm).
  No generation request was observed.
- **Repo facts.** 136 stars, created 2026-01-20, pushed 2026-12-11.

### Gridfinity Center (alextac98)

- **Docs.** A browser workspace that bundles Gridfinity Extended's OpenSCAD models
  and renders them with the OpenSCAD WebAssembly build. The label generator is
  alpha ([README](https://github.com/alextac98/gridfinity-center#how-it-works)).
  It is a wrapper around Gridfinity Extended with its own interface.
- **Tested.** The default bin downloaded as a readable STL (1,822 triangles,
  41.5 × 83.5 × 24.7 mm). No non-GET request was observed, and all traffic stayed
  on its own domain. Settings were written to localStorage.
- **Repo facts.** 3 stars, pushed 2026-11-16.

### Gridfinity Extended (ostat) and the MakerWorld customiser

- **Docs.** A GPL-3.0 OpenSCAD library, itself derived from vector76's library,
  with scripts for cups, baseplates, drawers and an item holder that has built-in
  dimensions for memory cards, cartridges, batteries and tools
  ([README](https://github.com/ostat/gridfinity_extended_openscad#scripts-overview),
  [author docs](https://docs.ostat.com/docs/openscad/gridfinity-extended)).
- **Docs.** The author names MakerWorld's customiser as the official online
  version, prefers that others do not host it elsewhere, recommends running
  locally because it is faster and lets you save configuration, and notes that the
  online version loses the preview
  ([author docs](https://docs.ostat.com/docs/openscad/gridfinity-extended)).
- **Not tested.** MakerWorld returned a bot challenge to both plain requests and
  the headless browser, so account requirements, output formats and limits on
  MakerWorld are unverified here.
- **Repo facts.** 954 stars, 178 forks, pushed 2026-09-25.

### Gridfinity Builder (tunelko)

- **Docs.** A layout editor on a 42 mm grid with collision detection, per-bin
  dividers, lips, label shelves and magnet or screw recesses, section views, undo,
  JSON import and export, a share link, and optional GitHub Gist publishing. The
  README states the workspace baseplate is not included in normal exports, and
  that tests "do not certify a physical printer, material profile, or slicer
  version" ([README](https://github.com/tunelko/gridfinity-BambuLab-3D#export-and-check-the-fit)).
- **Tested.** The "Fit Test" action downloaded a ZIP holding three STL files, one
  3MF and a README. No non-GET request was observed. A service worker registered.
- **Repo facts.** 2 stars, pushed 2026-12-17. GitHub reports no licence, so reuse
  rights are undefined.

### Gridfinity Studio (FTDesign)

The similarly named [GridfinityStudio.com](field-notes.md#additional-web-tools-and-points-of-disagreement) has a separate offering.

- **Tested.** The interface describes itself as "1. Enter dimensions · 2. Draw bins
  on top · 3. Paste values into MakerWorld" and says it is "built on the parametric
  Gridfinity model by FTDesign on MakerWorld"
  ([site](https://gridfinity.ftdesign.at/)). Its print list offered a ZIP download
  and an "Open grid on MakerWorld" link. I did not download the ZIP.
- It is a planner and funnel in front of another author's model, not an independent
  generator. A listing says a MakerWorld or Printables account is needed for bin
  models ([stack-archive](https://stack-archive.com/stacks/gridfinity-studio-drawer-layout-planner-2026/)).

### StoreForge and PrintKit

- **Docs.** StoreForge keeps a queue of parts: manual bins with free-angle
  dividers, bins parsed from a pasted hardware list such as "m3x20 fhcs", bins
  traced from a tool photo, bins carved from imported STL models, and baseplates
  with a drawer-fill mode. It exports a 3MF build plate for Orca Slicer with the
  label on a second filament slot
  ([README](https://github.com/jaak0b/StoreForge#what-you-get)).
- **Docs.** PrintKit covers box, baseplate and cutout modes and also unrelated
  keychain and rack tools. It states no server and no account, with an analytics
  counter that loads only after consent
  ([README](https://github.com/YokiToki/printkit#privacy)). The repository was
  renamed from YokiToki/gridfinity.
- **Tested (page load only).** Both loaded and showed the described modes.
  StoreForge showed backup import and export buttons. No file was generated.

### Extrabold baseplate generator

- **Docs.** The site publishes agent-facing documentation and a public MCP server
  with nine tools that compute baseplate configurations and return website links
  and a preview image. The server does not return STL files; export happens on the
  website ([llms.txt](https://www.extrabold.tools/llms.txt)).
- **Not tested** beyond a page load, which showed a "Download 3MF" button.

## Other tools seen

One row each. Unless marked, claims are the tool's own page text (Docs) and no
file was generated. "Free" means the page says so.

| Tool | Scope stated | Outputs | Cost and state | Notes |
| --- | --- | --- | --- | --- |
| [Gridmint](https://gridmint.net/en/) | Drawer planner, bin designer, split baseplates, photo inserts, 200+ ready inserts, furniture templates | STL, STEP, 3MF, Bambu Studio project | Free; browser storage; optional email account syncs via servers in Germany | English and German |
| [Binforge](https://binforge.app/) | Bins, baseplates, trays, grid adapters, layout planner, cutouts including photo tracing | STL, 3MF | [Free, no account](https://binforge.app/pricing); [URL sharing advertised](https://binforge.app/features/), pricing FAQ differs | manifold-3d |
| [MakeGridfinity](https://makegridfinity.cc/) | Drawer organizer planner, split baseplates, socket organizer, cutouts from images | STL, 3MF | Individual STL free; US$9.99 one-time for the full ZIP; JSON project export | Saves in browser |
| [Gridfinity Generator (.net)](https://gridfinitygenerator.net/) | Bins, baseplates, drawer layout, photo or SVG holders | STL, 3MF, ZIP | Standard models free; [credit pack $4.99 or lifetime $12.99](https://gridfinitygenerator.net/pricing) for custom holders and full drawers | Unrelated to the .com site |
| [GridfinityPlanner](https://gridfinityplanner.com/) | Bins, lids, drawer-sized baseplates with bed splitting | STL, 3MF, drawer ZIP | Free, no sign-up | **Tested**: default bin STL downloaded (3,528 triangles). Google Analytics and Microsoft Clarity requests observed |
| [Gridpitch](https://gridpitch.io/) | Organizers on any grid pitch; re-bases 42 mm bins to another pitch | STL | Free with one drawer saved in browser; Pro CA$4 a month billed yearly for sync | |
| [GridfinityTool](https://gridfinitytool.com/) | Drawer presets, dovetail-split baseplates, bins | STL, multi-plate 3MF | Free, no login | Share link |
| [SliceDock](https://slicedock.com/gridfinity-generator/) | Drawer planner, split baseplates, edge spacers, bins | STL, 3MF | Free | Part of a file-conversion site |
| [FormSTL](https://formstl.com/gridfinity-generator) | Drawer fit planner, bins, baseplates; separate photo cutout tool | STL, 3MF | Free; cutout tool freemium (Listing) | Page links an MCP entry; not examined |
| [3dfiles](https://3dfiles.app/gridfinity-generator/) | Bins, baseplates, drawer layouts split into tiles | STL, 3MF | Free tool on a site with a Pro plan | One of 145 tools |
| [3D MakerBench](https://3dmakerbench.com/gridfinity-bin-generator) | Bins and drawer-sized, split baseplates | STL | Free, no sign-up | Site advertises use with AI assistants |
| [3D Print Dock](https://3dprintdock.com/gridfinity-planner) | Drawer planner with height check and parts list; generator with pockets for batteries, cards and bits | STL | Free | Catalog entry says "not print-tested by the author" |
| [CadForPrint](https://cadforprint.com/tools/gridfinity-generator) | Drawer layout, baseplates, divided bins, tool pockets | STL | Free without sign-in; JSON save, load, import and export | |
| [ShapeBench](https://shapebench.app/gridfinity-bin-generator) | Bins and baseplates | STL, 3MF | Free; output licensed CC BY 4.0; embeddable | |
| [TypePart](https://typepart.com/parts/gridfinity-bin) | Bins 1 × 1 to 8 × 8, optional magnets | STL, STEP | STL free without account | Listing says no stacking lip yet |
| [Depthue](https://depthue.com/tools/gridfinity-generator/) | Bins and baseplates up to 10 × 10 | STL, 3MF | Free, no account | Site also sells a paid product |
| [STLKit3D](https://stlkit3d.com/) | Basic divided bin | STL | Free | Five parameters |
| [PrintParams](https://printparams.com/gridfinity/) | Bins, baseplates, lids, labels, polygon cutout bins, drawer fit, photo inlay | STL, 3MF | "A model is its link; sign in to keep it" | Models are written in the site's own open language, [PPSCAD](https://printparams.com/docs/) |
| [Gridlab](https://gridlab.es/en/) | Bins, drawer baseplates, cases, baskets; cutouts from photo, SVG or DXF | STL, 3MF | Free; account optional | Interface loaded in Spanish |
| [ReplixGrid](https://grid.replixcast.com/?lang=en) | Free-form organizers, drawer mode, Gridfinity mode | STL, 3MF, OBJ | Free | Footer says "early MVP". Listing calls it open source; I found no repository |
| [Gridfinity Refinery](https://gridfinity.us/) | Bins with painted compartment layouts; baseplates | Unknown | Free | Offers OpenSCAD, hybrid CadQuery and pure CadQuery renderers; credits Gridfinity Rebuilt |
| [Genie Crate](https://geniecrate.com/) | Drawer described in a sentence, returns fitted layouts | Unknown | Unknown | Describes itself as AI-powered |
| [GridPreview](https://www.gridpreview.app/) | Arrange uploaded STL, OBJ, 3MF or STEP models on a grid | None stated | Unknown | Planner for existing models, not a generator |
| [Gridfi.cc](https://gridfi.cc/) | Configurator plus part catalog and a printing service | Printed parts | Configurator free; login offered | Server-rendered app with Google ad scripts |
| [TrayGen](https://www.traygen.ai/) | Drawer setup, fit-test shell, planner, baseplate export | STL | Unknown | |
| [Baseplate Nesting Planner](https://arexey.github.io/public_tools/baseplate-nesting-planner/) | Fewest SnapClip baseplates for an opening, with clip counts | Print list only | Free | Single static page |
| [gridfinity.tools](https://gridfinity.tools/) | Link hub; also hosts a tool that replaces the base of an existing STL | STL | Free | Curated, non-commercial |
| [sitnikov generator](https://sitnikov.github.io/gridfinity-bin-generator/) | Ultra-light bins, half-unit sizes | STL; JSON config | Free; [CC BY-NC-SA 4.0](https://github.com/sitnikov/gridfinity-bin-generator/blob/main/LICENSE) | Port of HuMa_Meng's OpenSCAD model |

Not verified at all: [Meshy's generator](https://www.meshy.ai/3d-tools/gridfinity-generator)
returned 403 to scripted requests; [mvpplaceholder.com](https://mvpplaceholder.com/)
still carries a framework's default page title; the repository
La-Dosette/Ultimate-Gridfinity-Web that search results described now returns 404.

## Lineage: originals, forks and wrappers

- **Gridfinity Rebuilt** (kennetek, MIT per GridFlock's README) is the root of
  several chains. Its repository was last pushed 2025-08-31. GridFlock uses it for
  the baseplate cutter, Gridfinity Refinery credits it, and Perplexing Labs hosts
  it ([repo](https://github.com/kennetek/gridfinity-rebuilt-openscad)).
- **vector76's OpenSCAD library** → **Gridfinity Extended** (ostat) → hosted by
  MakerWorld's customiser, by Perplexing Labs, and bundled by Gridfinity Center.
- **vector76's Web OpenSCAD Customizer** (GPL-2.0, last pushed 2024-10-20) →
  **Hamza-Anver's generator**, which its own README calls a weekend derivative
  ([README](https://github.com/Hamza-Anver/Gridfinity-Generator)); last pushed
  2024-04-21.
- **Perplexing Labs** and **MakerWorld** are hosts. They add a parameter form and
  a render service around other people's scripts. A host's uptime and terms are
  separate from the model's licence.
- **Gridfinity Studio** fronts FTDesign's MakerWorld model.
- **Independent implementations** with their own geometry code: Gridfinity Layout
  Tool, Gridfinity Creator, Gridfinity Builder, StoreForge, PrintKit, and by their
  own account most of the closed sites.
- GitHub reports none of the repositories above as a fork of another. The
  derivations are by copying or bundling, stated in READMEs.

## Machine-facing interfaces found

Relevant to driving a tool without maintaining geometry code. All are Docs-level;
none was called.

- Gridfinity Layout Tool: documented JSON file formats, plus a flag-controlled MCP server and an
  OAuth-gated account API
  ([api/README](https://github.com/andymai/gridfinity-layout-tool/blob/main/api/README.md)).
- Extrabold: public MCP server, no account, returns links rather than files
  ([llms.txt](https://www.extrabold.tools/llms.txt)).
- gridfinitygenerator.com: publishes an [llms.txt](https://gridfinitygenerator.com/llms.txt)
  describing the product, with no API.
- GridFlock and Extrabold encode the full configuration in the URL, so a link is a
  reproducible input. Gridfinity Builder, CadForPrint, MakeGridfinity and the
  sitnikov generator import and export JSON.
- The OpenSCAD projects also expose source outside the websites. Local version constraints matter, as shown by the [CAD survey](cad.md#openscad-families).

## Test log

Headless Chromium build 1254 with software WebGL, 2026-12-20, default parameters.

| Site | Action | Result |
| --- | --- | --- |
| gridfinitylayouttool.com/designer | Export bin as STL, then Download | STL, 230,384 bytes, 4,606 triangles, 83.5 × 83.5 × 25.4 mm |
| gridfinity.perplexinglabs.com | Download STL | STL, 343,084 bytes, 6,860 triangles; server POST observed |
| gridfinity.bouwens.co | Baseplate, Generate | STL, 405,484 bytes, 84 × 84 × 4.7 mm; server POST |
| gridflock.yawk.at | Save STL | STL, 1,515,484 bytes, 381 × 264 × 4.7 mm |
| gridfinity.alextac.com/bin-generator | Download STL | STL, 91,184 bytes, 41.5 × 83.5 × 24.7 mm |
| gridfinity.securedev.codes | Fit Test | ZIP with 3 STL, 1 3MF, README |
| gridfinityplanner.com | Download STL (Free) | STL, 176,484 bytes, 83.5 × 83.5 × 24.8 mm |
| gridfinity.ftdesign.at | Open print list | Rendered; ZIP not downloaded |
| makerworld.com model 481168 | Load page | Bot challenge; nothing readable |

## Limits of this note

- No file was sliced or printed, and no fit against a real baseplate was checked.
  Bounding boxes confirm scale only.
- STEP and 3MF outputs were not opened anywhere. STEP claims are Docs-level for
  every tool.
- Each test used defaults and a single action. Drawer planning, bed splitting,
  cutouts, sign-in, sync and sharing were not exercised on any site.
- Offline and installable-app claims were not tested by going offline.
- Privacy statements ("nothing is uploaded") were checked only against the network
  traffic of one short session.
- Paid tiers were read from pricing pages. Nothing was purchased, so what a paywall
  actually gates is unverified.
- The long tail was sampled from one index and four web searches. Tools not in
  that index, non-English tools, and mobile apps are under-represented.
- Star counts, versions and prices are a snapshot of 2026-12-20.
