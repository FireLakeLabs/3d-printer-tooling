# Producing Gridfinity parts: CAD, parameter GUIs, slicers, libraries

[Research index](../README.md) · 20 December 2026 · [Browser tests](web-tools.md#test-log) · [File types](../portability.md)

Tests in this note refer to the CAD survey. The separate browser survey examined some of the same projects.

## How to read this

Each claim carries one evidence tag:

- **[doc]** the project's own README, docs or site says so. Not checked further.
- **[test]** the project's own repository tests or CI cover it. Says what upstream checks, not that it passed here.
- **[ran]** run in the test environment on 2026-12-20 (Fedora, OpenSCAD 2021.01 flatpak, FreeCAD 26.3.0 flatpak, Python 3.14 and 3.15 via uv).
- **[api]** GitHub or PyPI API metadata read on 2026-12-20.
- **[2nd]** a third party says so. Not verified against a primary source.

Terms: _zero-code_ means the user only sets parameters in something upstream ships. _Own script_ means the user writes and keeps code that calls a library. _B-rep_ means boundary representations of solids, commonly exchanged as STEP. Meshes such as STL describe surfaces with triangles. Editing operations vary by host.

## Snapshot of projects

Stars, last push, latest release and licence are [api] unless noted. "none" under release means no GitHub release exists.

| Project | Host / engine | Stars | Last push | Latest release | Licence |
| --- | --- | ---: | --- | --- | --- |
| [kennetek/gridfinity-rebuilt-openscad](https://github.com/kennetek/gridfinity-rebuilt-openscad) | OpenSCAD | 2334 | 2025-08-31 | 2.0.0 (2025-09-01) | MIT per [LICENSE](https://github.com/kennetek/gridfinity-rebuilt-openscad/blob/main/LICENSE) [doc] |
| [ostat/gridfinity_extended_openscad](https://github.com/ostat/gridfinity_extended_openscad) | OpenSCAD | 954 | 2026-09-25 | none | GPL-3.0 |
| [vector76/gridfinity_openscad](https://github.com/vector76/gridfinity_openscad) | OpenSCAD | 408 | 2024-02-16 | none | MIT |
| [yawkat/GridFlock](https://github.com/yawkat/GridFlock) | OpenSCAD, web page | 136 | 2026-12-11 | none | not read |
| [wromijn/openscad-gridfinity-block](https://github.com/wromijn/openscad-gridfinity-block) | OpenSCAD | 43 | 2026-02-16 | none | Apache-2.0 |
| [Stu142/FreeCAD-Gridfinity-Workbench](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench) | FreeCAD | 557 | 2026-03-04 | v0.12.4 (2026-03-04) | LGPL-2.1 |
| [pgroon/gridfinity-freecad](https://github.com/pgroon/gridfinity-freecad) | FreeCAD file | 28 | 2026-01-21 | none | none stated |
| [Le0Michine/FusionGridfinityGenerator](https://github.com/Le0Michine/FusionGridfinityGenerator) | Fusion add-in | 1190 | 2026-12-09 | v2.7.0.0 (2026-12-02) | CC BY-NC-SA 4.0 [doc] |
| [igalarzab/gridfinity-generator-onshape](https://github.com/igalarzab/gridfinity-generator-onshape) | Onshape FeatureScript | 18 | 2026-12-12 | v3.0.0 (2026-12-01) | CC BY-SA 4.0 |
| [rugbymauri/onshape-gridfinity](https://github.com/rugbymauri/onshape-gridfinity) | Onshape configurations | 19 | 2024-05-09 | none | none stated |
| [rkana-org/gfty](https://github.com/rkana-org/gfty) | Onshape via API, Rust CLI | 49 | 2026-08-10 | none | MIT |
| [michaelgale/cq-gridfinity](https://github.com/michaelgale/cq-gridfinity) | CadQuery | 209 | 2025-04-08 | 0.5.7 (2024-11-21) | MIT |
| [kmeisthax/gridfinity-cadquery](https://github.com/kmeisthax/gridfinity-cadquery) | CadQuery | 38 | 2024-01-29 | none | MIT [doc] |
| [Ruudjhuu/gridfinity_build123d](https://github.com/Ruudjhuu/gridfinity_build123d) | build123d | 101 | 2026-02-27 | none | MIT |
| [PaulBone/gfthings](https://github.com/PaulBone/gfthings) | build123d | 87 | 2026-09-12 | PyPI 0.9.0 (2026-09-12) | CC BY-NC-SA 4.0 [doc] |
| [moritzmhmk/gridfinity-build123d](https://github.com/moritzmhmk/gridfinity-build123d) | build123d | 16 | 2026-10-18 | none | not read |
| [jeroen94704/gridfinitycreator](https://github.com/jeroen94704/gridfinitycreator) | CadQuery web app | 54 | 2026-12-10 | v0.4.5 (2025-12-02) | CC BY-NC-SA 4.0 [doc] |
| [sitnikov/gridfinity-bin-generator](https://github.com/sitnikov/gridfinity-bin-generator) | manifold mesh, web | 6 | 2026-05-17 | none | CC BY-NC-SA 4.0 [doc] |
| [tunelko/gridfinity-BambuLab-3D](https://github.com/tunelko/gridfinity-BambuLab-3D) | manifold mesh, web | 2 | 2026-12-17 | none | none stated |
| [SyntaxBlitz/gridfinity-rebase](https://github.com/SyntaxBlitz/gridfinity-rebase) | OpenSCAD WASM, web | 40 | 2025-01-13 | none | GPL-3.0 |
| [andymai/gridfinity-layout-tool](https://github.com/andymai/gridfinity-layout-tool) | OpenCascade WASM, web | 689 | 2026-12-20 | v4.591.0 (2026-12-20) | AGPL-3.0 |
| [tharje/gridfinity-solidcraft](https://github.com/tharje/gridfinity-solidcraft) | SolidCraft plugin | 62 | 2026-12-13 | v1.7.6 (2026-12-13) | MIT |
| [LokibeatsThor/Gridfinity-Blender-Add-On](https://github.com/LokibeatsThor/Gridfinity-Blender-Add-On) | Blender | 14 | 2025-03-30 | V1.0.0 (2025-03-30) | MIT [doc] |

## OpenSCAD families

The reviewed OpenSCAD routes target printable meshes. No direct STEP export was verified.

**OpenSCAD version is the main portability fact.** The stable OpenSCAD release identified in this survey was 2021.01 (2021-02-07); 2026.11-RC1 was tagged 2026-12-15 as a pre-release ([releases](https://github.com/openscad/openscad/releases)) [api].

### kennetek/gridfinity-rebuilt-openscad

- Zero-code: open a top-level script and use OpenSCAD's customizer; "most files will come ready-to-run" ([docs](https://kennetek.github.io/gridfinity-rebuilt-openscad/)) [doc].
- Own script: "all modules are packed up nicely, so any module can be imported into other files" ([docs](https://kennetek.github.io/gridfinity-rebuilt-openscad/)); manual compartment construction is a listed feature ([README](https://github.com/kennetek/gridfinity-rebuilt-openscad#features)) [doc].
- Features listed: any size, compartments on X and Y, scoop, tabs, magnet and screw holes with supportless variants, optional lip, fractional bases, vase mode ([README](https://github.com/kennetek/gridfinity-rebuilt-openscad#features)) [doc].
- Fidelity caveat from the author: "some of the geometry is slightly incorrect (mainly fillets)" ([README](https://github.com/kennetek/gridfinity-rebuilt-openscad#gridfinity-rebuilt-in-openscad)) [doc].
- Version claim: development snapshots are for speed and "it is not a requirement" ([README](https://github.com/kennetek/gridfinity-rebuilt-openscad#recommendations)) [doc].
- **Contradicted here**: tag 2.0.0, the bins script, on OpenSCAD 2021.01 stops with "Parser error: syntax error ... line 125" (a trailing comma in a call) and writes nothing [ran].
- Tests: Python tests that drive OpenSCAD exist under [tests/](https://github.com/kennetek/gridfinity-rebuilt-openscad/tree/main/tests), but the only CI workflow runs pre-commit hooks ([ci.yml](https://github.com/kennetek/gridfinity-rebuilt-openscad/blob/main/.github/workflows/ci.yml)); the hook list read here was formatting and file checks [test].
- Reuse by others: GridFlock uses it for the baseplate cutter ([GridFlock README](https://github.com/yawkat/GridFlock#gridflock)) [doc]. MakerWorld's customizer is reported to bundle it, with no pinned revision ([unofficial PMM reference](https://nelsonjchen.github.io/unofficial-makerworld-parametric-model-maker-openscad-docs/pmm-openscad-api/)) [2nd].

### ostat/gridfinity_extended_openscad (Gridfinity Extended)

- Lineage: based on vector76's library ([docs](https://docs.ostat.com/docs/openscad/gridfinity-extended)) [doc].
- Zero-code, two ways: the author's hosted customizer on MakerWorld, "fully featured and supported" and kept updated from GitHub, or the scripts run locally ([README](https://github.com/ostat/gridfinity_extended_openscad#getting-started)) [doc].
- Hosted limits: "You do lose a couple of features, most notably the preview option"; the author prefers it not be hosted elsewhere ([docs](https://docs.ostat.com/docs/openscad/gridfinity-extended)) [doc].
- Local requirement: "relies on features available in the OpenSCAD Developer Version", with the manifold backend and the textmetrics feature enabled ([README](https://github.com/ostat/gridfinity_extended_openscad#option-2-running-locally)) [doc].
- **Confirmed here**: the basic cup script on OpenSCAD 2021.01 gives parser errors in a module file and an "unknown module" warning, with no geometry [ran].
- Breadth: cup, baseplate, drawers, item holder with built-in dimensions for cards, batteries and tools, tray, lids, sliding lid, socket holder and more ([README](https://github.com/ostat/gridfinity_extended_openscad#scripts-overview)) [doc].
- Saved parameter sets ship as customizer JSON beside each script, for example [gridfinity_basic_cup.json](https://github.com/ostat/gridfinity_extended_openscad/blob/main/gridfinity_basic_cup.json) [doc].
- Tests: a pull-request workflow downloads a pinned snapshot, OpenSCAD-2026.02.13, and renders ([pr-test.yml](https://github.com/ostat/gridfinity_extended_openscad/blob/main/.github/workflows/pr-test.yml)); last run 2026-09-23 succeeded [test][api].
- Versioning: no tagged releases [api].

### vector76/gridfinity_openscad

- Aimed at both customizer users and people who extend the code ([README](https://github.com/vector76/gridfinity_openscad#gridfinity-openscad-model)) [doc].
- Limits stated: "only X subdivisions are implemented" ([README](https://github.com/vector76/gridfinity_openscad#gridfinity-openscad-model)) [doc].
- **Works on stable OpenSCAD**: the basic cup script with width 2, depth 1, height 3 rendered on 2021.01 in about 4 s to an STL measuring 83.5 x 41.5 x 24.75 mm [ran].
- No tests, no CI, no releases; last push 2024-02-16 [api].

### Smaller OpenSCAD pieces

- wromijn/openscad-gridfinity-block: a solid block module whose child shapes are subtracted; the quick start is five lines ([README](https://github.com/wromijn/openscad-gridfinity-block#quickstart)) [doc]. Own-script route by design.
- yawkat/GridFlock: baseplates cut into bed-sized pieces with puzzle connectors; has its own [online generator](https://gridflock.yawk.at/) with a "Save STL" button and settings kept in the URL, and the README calls the Perplexing Labs hosting "a bit more stable" ([README](https://github.com/yawkat/GridFlock#gridflock)) [doc].
- tkubic/GridfinityShadowMaker: Python traces a photo, writes an OpenSCAD file, the user tunes it in the customizer, then text, colour painting and cutting are done in OrcaSlicer or Bambu Studio ([README](https://github.com/tkubic/GridfinityShadowMaker#step-by-step-guide)) [doc].

### MakerWorld Parametric Model Maker (hosted OpenSCAD customizer)

- No formal Bambu specification was located in this survey ([unofficial reference](https://nelsonjchen.github.io/unofficial-makerworld-parametric-model-maker-openscad-docs/pmm-openscad-api/), which states it was AI-assisted and may be wrong) [2nd].
- Same source: only bundled libraries can be included, the inventory lists gridfinity-rebuilt-openscad without a pinned commit, and output is 3MF through MakerWorld's own backend [2nd].
- The MakerWorld model pages and Bambu wiki refused automated fetches, so nothing here was read from Bambu directly.

## FreeCAD

### Stu142/FreeCAD-Gridfinity-Workbench

- Zero-code: installed from FreeCAD's addon manager; each bin or baseplate is a parametric object edited in the Property view ([README](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench#how-to-use)) [doc].
- Object types: bin blank, simple storage bin, eco bin, parts bin, bin base, three baseplates, plus custom-shape variants ([README](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench#bins), [features.py](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench/blob/master/freecad/gridfinity_workbench/features.py)) [doc].
- Compatibility statement stops at FreeCAD 1.0: "version 0.8.0 and up has been verified as working on FreeCAD 1.0" ([README](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench#compatibility)) [doc].
- **Ran on a newer FreeCAD**: v0.12.4 loaded from a checkout into headless FreeCAD 26.3.0; a simple storage bin built as one valid solid, 83.5 x 83.5 x 46.0 mm by default; setting the X units to 3 and height units to 4 recomputed it to 125.5 x 83.5 x 32.0 mm; STEP and FCStd files were written [ran]. The GUI path and the addon manager were not exercised.
- Editability: output is a FreeCAD B-rep object, attached to a PartDesign body or Part group when one is active ([utils.py](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench/blob/master/freecad/gridfinity_workbench/utils.py)) [doc].
- Tests: unit tests plus GUI tests run under xvfb in a FreeCAD 1.0.0 container ([test.yml](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench/blob/master/.github/workflows/test.yml)) [test]. The workflow notes FreeCAD swallows command exceptions, so it greps the log for tracebacks.

### pgroon/gridfinity-freecad

- A single FreeCAD document driven by an annotated spreadsheet; no addon ([README](https://github.com/pgroon/gridfinity-freecad#readme)) [doc].
- Made in FreeCAD 0.21.2; dividers are listed as not done; the stacking lip deliberately drops one chamfer from the spec ([README](https://github.com/pgroon/gridfinity-freecad#readme)) [doc].
- Warning from the author: change values only in the spreadsheet, not in sketches ([README](https://github.com/pgroon/gridfinity-freecad#readme)) [doc]. Not opened here.

## Fusion

### Le0Michine/FusionGridfinityGenerator

- Zero-code: installer from the [Autodesk App Store](https://apps.autodesk.com/FUSION/en/Detail/Index?id=7197558650811789) (free listing, read here) or a checkout added under Scripts and Add-Ins ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#installation)) [doc].
- Result is native: "The created bodies are parametric and can be easily edited" ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#description)) [doc].
- Rebuild in place with changed settings; label text and height live in user parameters ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#features)) [doc].
- Features listed: half grid, custom cell shapes such as L and T, hollow, shelled or solid bodies, irregular compartments, scoop, label tabs with text, baseplates that fill a drawer and split to a printer bed ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#features)) [doc].
- Export: 3MF packed on plates with label text painted for the slicer, or STL or STEP per body ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#export)) [doc].
- Settings portability: saved as dialog defaults, JSON file or clipboard ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#features)) [doc].
- Scripting hook: other Fusion scripts can import its builders while the add-in runs ([api.py](https://github.com/Le0Michine/FusionGridfinityGenerator/blob/master/api.py)) [doc].
- Licence is non-commercial, CC BY-NC-SA 4.0 ([README](https://github.com/Le0Michine/FusionGridfinityGenerator#credits)) [doc].
- Tests: shape-snapshot cases that only run inside Fusion, each built in a mm and an inch document ([tests/e2e/README.md](https://github.com/Le0Michine/FusionGridfinityGenerator/blob/master/tests/e2e/README.md)) [test]. CI only handles releases and the wiki [api]. No Fusion here, so nothing was run.

### Other Fusion material

- benlaurie/gfdb, divider boxes in Fusion: last push 2023-06-27, no licence ([repo](https://github.com/benlaurie/gfdb)) [api].
- Kennetek describes the original Gridfinity as "Fusion 360 files" that struggle with parametric patterns ([docs](https://kennetek.github.io/gridfinity-rebuilt-openscad/)) [doc].

## Onshape

- igalarzab/gridfinity-generator-onshape: a "Gridfinity Bin" custom feature added to the user's toolbar from a public document ([README](https://github.com/igalarzab/gridfinity-generator-onshape#make-your-first-bin)) [doc]. Zero-code inside Onshape; the result is an editable feature in a Part Studio.
  - Released v3.0.0 lacks dividers, partial labels, hardware placement, adjustable clearance and notches; the README documents the main branch, with those planned for v3.1.0 ([README](https://github.com/igalarzab/gridfinity-generator-onshape#make-your-first-bin)) [doc].
  - The feature can also be called from FeatureScript with a definition map ([README](https://github.com/igalarzab/gridfinity-generator-onshape#featurescript)) [doc].
  - Tests: offline Node tests check dialog keys, defaults and request signing with simulated responses and make no Onshape calls; geometry is measured only by a manual suite that needs an Onshape API key ([TESTING.md](https://github.com/igalarzab/gridfinity-generator-onshape/blob/main/TESTING.md)) [test]. Last CI run 2026-12-12 succeeded [api].
  - Author's motive for writing it: an earlier Onshape generator had "some of its dimensions ... off" and stacking issues ([forum thread](https://forum.onshape.com/discussion/27807/custom-feature-gridfinity-parametric-generator)) [doc].
- seishin's bin and base generators: two public FeatureScript documents announced June 2024, with user reports of label and scoop trouble at some sizes ([forum thread](https://forum.onshape.com/discussion/24405/custom-feature-gridfinity-bin-base-generators)) [doc]. No repository found.
- rugbymauri/onshape-gridfinity: no FeatureScript; the user inserts a derived link to a tagged version of a public document and sets configuration values. Options include filled bins for custom inserts and a 0 to 0.5 mm shrink ([README](https://github.com/rugbymauri/onshape-gridfinity#how-to-use)) [doc]. Last push 2024-05-09 [api].
- rkana-org/gfty: a CLI that reads TOML or Nix, configures "pinned immutable Onshape models" through the Onshape API and downloads STEP files; also a browser designer that opens a configuration in Onshape ([README](https://github.com/rkana-org/gfty#gfty)) [doc]. The model lives in Onshape, so generation needs the Onshape service.
- Two further Onshape generators exist on Printables ([892812](https://printables.com/model/892812-onshape-gridfinity-bin-and-base-generator-features), [712641](https://www.printables.com/model/712641-gridfinity-builder-onshape-configurations)) [2nd]. Pages not read.
- No Onshape account was used; nothing in this section was run.

## Python CAD libraries (CadQuery, build123d)

All of these produce B-rep and can write STEP.

### michaelgale/cq-gridfinity (PyPI name cqgridfinity)

- Zero-code route exists: console commands gridfinitybox, gridfinitybase and ruggedbox are installed with the package ([README](https://github.com/michaelgale/cq-gridfinity#shell-command-scripts)) [doc].
- Own-script route: classes for baseplate, box, drawer spacer and rugged box ([README](https://github.com/michaelgale/cq-gridfinity#classes)) [doc].
- Output formats from the command: STEP (default), STL, SVG ([README](https://github.com/michaelgale/cq-gridfinity#gridfinitybox)) [doc].
- **Ran**: on Python 3.14 with CadQuery, the box command for 2 x 1 x 3 with magnet holes, scoops and labels reported "84.0 mm x 42.0 mm x 24.8 mm, 1.00 mm walls" and wrote a 209 kB STEP with one solid [ran].
- **Install friction**: on Python 3.15 the package installed but failed at import with "No module named 'OCP'"; the OpenCascade wheels found covered Python 3.11 to 3.14 only [ran].
- Release cadence: 0.5.7 on 2024-11-21, the previous one 2024-02-17 ([PyPI](https://pypi.org/project/cqgridfinity/)) [api].
- Tests: pytest files for baseplate, box, rugged box and spacer under [tests/](https://github.com/michaelgale/cq-gridfinity/tree/main/tests) with a [CI workflow](https://github.com/michaelgale/cq-gridfinity/blob/main/.github/workflows/checks.yaml) [test]. Not run here.

### Ruudjhuu/gridfinity_build123d

- Library only; composable pieces (base, bin, compartments) with [documentation](https://gridfinity-build123d.readthedocs.io/) and a README example that exports STL and STEP ([README](https://github.com/Ruudjhuu/gridfinity_build123d#usage)) [doc].
- Not on PyPI; installed from git. The package declares an unpinned build123d dependency and Python 3.10 or later ([pyproject.toml](https://github.com/Ruudjhuu/gridfinity_build123d/blob/main/pyproject.toml)); the lock file pins build123d 0.10.0 ([uv.lock](https://github.com/Ruudjhuu/gridfinity_build123d/blob/main/uv.lock)) [doc].
- **README example did not run here**: with the README's install line on Python 3.14, import failed against current build123d and against 0.11.0 ("cannot import name 'ShapePredicate'"); 0.10.0 has no Python 3.14 wheels; on Python 3.10 import failed on a typing feature added in 3.12 [ran]. Python 3.12 and 3.13 were not available, so the pinned combination was not tried.
- build123d itself moved from 0.10.0 (2025-11-05) to 0.15.0 (2026-12-18) in that period ([PyPI](https://pypi.org/project/build123d/)) [api].
- Tests: unit and integration tests with a 100 % coverage gate ([test.yml](https://github.com/Ruudjhuu/gridfinity_build123d/blob/main/.github/workflows/test.yml)) [test]. The most recent test run, 2026-08-27, failed [api].

### PaulBone/gfthings

- Zero-code commands gfbin, gfbase and gfedge; odd-shaped bins from a grid of booleans, half-grid, side-insert magnet holes ([README](https://github.com/PaulBone/gfthings#readme)) [doc].
- Stated limits: half-grid bins have no magnet holes; odd-shaped bins get a finer stacking lip, "currently a build123d limitation" ([README](https://github.com/PaulBone/gfthings#readme)) [doc].
- Pins: Python 3.12 only, build123d 0.10.x, plus a pin on an indirect dependency because "later versions break" ([pyproject.toml](https://github.com/PaulBone/gfthings/blob/main/pyproject.toml)) [doc].
- Non-commercial licence, CC BY-NC-SA 4.0 ([README](https://github.com/PaulBone/gfthings#readme)) [doc].
- Not verified: Python 3.12 was not available here. Forcing 3.14 made the installer fall back to an older release that failed at import, which says nothing about the supported setup [ran].

### Others

- moritzmhmk/gridfinity-build123d: grid-of-booleans shapes, compartments given as a negative volume. Its README argues holes for screws and magnets belong in the slicer as a reusable negative volume, and says in-design screw holes are "not actively supported" ([README](https://github.com/moritzmhmk/gridfinity-build123d#screw-holes)) [doc]. Not on PyPI.
- kmeisthax/gridfinity-cadquery: usage is "see the block_test.py for now"; last push 2024-01-29 ([README](https://github.com/kmeisthax/gridfinity-cadquery#usage)) [doc][api].

## Browser and hosted generators (zero-code)

| Tool | Engine | Runs where | Exports | Source |
| --- | --- | --- | --- | --- |
| [Gridfinity Creator](https://gridfinity.bouwens.co) | CadQuery | author's server, or self-host in Docker | STL, STEP | [open](https://github.com/jeroen94704/gridfinitycreator), CC BY-NC-SA |
| [gridfinitygenerator.com](https://gridfinitygenerator.com/en) | not stated | hosted | STL, STEP, GLB; "3MF is not supported" | none found |
| [Perplexing Labs](https://gridfinity.perplexinglabs.com/) | Hosted OpenSCAD models | hosted | [STL observed](web-tools.md#test-log) | model-dependent |
| [GridFlock generator](https://gridflock.yawk.at/) | OpenSCAD | browser | STL | [open](https://github.com/yawkat/GridFlock) |
| [Ultra Light bin generator](https://sitnikov.github.io/gridfinity-bin-generator/) | manifold mesh | browser, or Flask | STL | [open](https://github.com/sitnikov/gridfinity-bin-generator), CC BY-NC-SA |
| [Gridfinity Builder](https://gridfinity.securedev.codes/) | manifold mesh | browser | 3MF, STL | [open](https://github.com/tunelko/gridfinity-BambuLab-3D), no licence file |
| [gridfinitylayouttool.com](https://www.gridfinitylayouttool.com/) | OpenCascade WASM | browser | STL, STEP, 3MF | [open](https://github.com/andymai/gridfinity-layout-tool), AGPL-3.0 |
| [gfty web designer](https://rkana-org.github.io/gfty/) | Onshape | browser plus Onshape | via Onshape | [open](https://github.com/rkana-org/gfty) |

Row evidence is [doc] from each project's README or site text; the CAD survey did not operate hosted tools. The [parallel browser tests](web-tools.md#test-log) verified an STL from Perplexing Labs.

- Gridfinity Creator calls itself "alpha software. It may produce incorrect output, fail inexplicably or cease to exist at any moment" ([site](https://gridfinity.bouwens.co)); the README says "No uptime guarantees" but running since early 2023 ([README](https://github.com/jeroen94704/gridfinitycreator#online-generator)) [doc].
- gridfinitygenerator.com: boxes, connectable baseplates with clips, and cutouts made by subtracting an imported STL; cutouts export only as mesh; editing and export need no account, accounts add cloud saving ([llms.txt](https://gridfinitygenerator.com/llms.txt)) [doc].
- Perplexing Labs: the page is a script-rendered app and returned only its title to a plain fetch. A directory describes it as OpenSCAD-based with STL downloads ([printer.tools](https://printer.tools/tools/perplexing-labs-gridfinity)) [2nd]. It hosts GridFlock ([GridFlock README](https://github.com/yawkat/GridFlock#gridflock)) [doc].
- sitnikov's generator is a port of one Printables design; the browser build is marked experimental and the maintainer "has not yet run physical prints" ([README](https://github.com/sitnikov/gridfinity-bin-generator#print-verification-status)) [doc]. It has scripts that check 24 dimensions against the spec ([README](https://github.com/sitnikov/gridfinity-bin-generator#print-verification-status)) [test].
- Gridfinity Builder says its tests cover dimensions, interference and meshes read back from the exported 3MF, and do not certify a printer ([README](https://github.com/tunelko/gridfinity-BambuLab-3D#export-and-check-the-fit)) [test].

## Slicer-only and mesh-remix routes

- PrusaSlicer negative volume: subtracts a basic shape, a gallery shape or an imported mesh from a model. "The subtraction ... happens during slicing, the actual model geometry is not modified", so the result cannot be exported as an STL ([Prusa knowledge base](https://help.prusa3d.com/article/negative-volume_238503)) [doc].
- The same feature is called "Negative Part" in OrcaSlicer, Bambu Studio and ElegooSlicer; the bin must be a solid blank because the slicer can only remove material that exists ([raspberry.tips article](https://raspberry.tips/en/3d-druck/scan-tool-gridfinity-insert)) [2nd]. Not checked against Orca or Bambu documentation.
- Solid blanks to cut into are offered by: vector76 (filled-in block), cq-gridfinity (solid option with fill ratio), Gridfinity Creator (solid bin), the Fusion add-in (solid body), the FreeCAD workbench (bin blank), both Onshape generators (filled bins) [doc, links above].
- Reusable negative volumes for magnet or screw holes, one per grid layout: proposed in the [moritzmhmk README](https://github.com/moritzmhmk/gridfinity-build123d#screw-holes) [doc]; a ready-made one exists on [Printables 439293](https://www.printables.com/model/439293-perfect-gridfinity-holes) [2nd].
- [Gridfinity Rebase](https://gridfinity.tools/rebase): finds the bases in an existing STL and replaces them with a base the user chooses, to unify magnet strategy across downloaded models. Its own text lists what it cannot handle: non-42 mm grids, STLs not in mm, and bins whose bases differ by position (site text read from its script bundle) [doc]. It ships OpenSCAD compiled to WASM ([README](https://github.com/SyntaxBlitz/gridfinity-rebase#readme)) [doc].
- Text, colour painting and cutting large boards into dovetailed pieces are done in the slicer in the GridfinityShadowMaker workflow ([README](https://github.com/tkubic/GridfinityShadowMaker#step-4-color-add-text-and-print)) [doc].
- OrcaSlicer 2.5.4 and Snapmaker Orca 2.4.2 were present in the test environment. Slicing was tested later in the [workshop trials](../../../../tests/scenarios/README.md).

## Other hosts

- Blender: one add-on found, generating base tiles only with optional magnet holes; bins and export are on its roadmap ([README](https://github.com/LokibeatsThor/Gridfinity-Blender-Add-On#roadmap)) [doc].
- SolidCraft: tharje/gridfinity-solidcraft is a plugin whose README says results are "ordinary SolidCraft features ... editable afterwards, and they keep working without the plugin" ([README](https://github.com/tharje/gridfinity-solidcraft#gridfinity-for-solidcraft)) [doc]. The host application was not examined.
- Tinkercad, SolidWorks: one search each returned no generator. Absence not established.

## Agent-driven and photo-driven routes

- aaldrich29/gridfinity-workshop: a Claude skill that drives Gridfinity Extended from plain-language requests and traces tools from a photo ([README](https://github.com/aaldrich29/gridfinity-workshop#readme)) [doc].
- tracefinity/tracefinity: self-hosted app (Docker) that traces tools from a photo on paper and outputs STL or 3MF bins ([README](https://github.com/tracefinity/tracefinity#how-it-works)) [doc].

## Reference material used by these projects

- [Stu142/Gridfinity-Documentation](https://github.com/Stu142/Gridfinity-Documentation): the spec source cited by the Onshape generator ([README](https://github.com/igalarzab/gridfinity-generator-onshape#credits-and-license)) [doc]; last push 2025-01-18 [api].
- grizzie17's [Gridfinity specification](https://www.printables.com/model/417152-gridfinity-specification) and Gridfinity Refined: cited by gridfinity_build123d and by sitnikov's generator [doc].

## Cross-cutting observations (facts only)

**Output type and what can be edited afterwards**

| Route | Result | Edit after generation |
| --- | --- | --- |
| OpenSCAD libraries, MakerWorld customizer | mesh | re-run with new parameters; mesh edits only |
| FreeCAD workbench | B-rep object with live properties | properties, then normal FreeCAD modelling |
| Fusion add-in | native parametric bodies, timeline entry | rebuild in place; Fusion modelling |
| Onshape custom feature or configuration | native feature or derived part | feature dialog; Onshape modelling |
| CadQuery, build123d libraries | B-rep, STEP | re-run script; STEP for compatible CAD tools |
| Browser generators | STL, 3MF or STEP depending on tool and part | re-enter parameters; STEP where offered |
| Slicer negative volume | slice-time operation | lives only in the slicer project |

**Dependency drift seen first-hand** [ran]

- Two of three OpenSCAD libraries do not parse on the last stable OpenSCAD.
- Both build123d libraries tried are tied to build123d 0.10.x and narrow Python versions; one failed against every newer build123d tried.
- The CadQuery library ran, on the one Python version tried that had OpenCascade wheels.
- The FreeCAD workbench ran on a FreeCAD far newer than its stated compatibility.

**Licences stated by the projects** [doc]: non-commercial terms on the Fusion add-in, Gridfinity Creator, gfthings and sitnikov's generator; GPL-3.0 on Gridfinity Extended; AGPL-3.0 on the layout tool.

**Version pinning available to a user**: tagged releases exist for kennetek, the FreeCAD workbench, the Fusion add-in, the igalarzab Onshape feature and cq-gridfinity; Gridfinity Extended, vector76, GridFlock and gridfinity_build123d have none [api]. Hosted generators expose no version choice in anything read here.

## Not verified

- The CAD survey did not operate hosted generators, Fusion, Onshape, MakerWorld or a slicer GUI.
- kennetek and Gridfinity Extended were not run on a development OpenSCAD, so their output dimensions are unchecked.
- gfthings and gridfinity_build123d were not run in their pinned environments.
- Printables and MakerWorld model pages were not read; items resting on them are tagged [2nd].
- Upstream test suites were read, not executed.
