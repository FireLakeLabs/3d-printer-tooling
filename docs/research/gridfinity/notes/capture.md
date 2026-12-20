# Capture: physical object to custom Gridfinity storage

[Research index](../README.md) · [Files and editability](../portability.md)
All sources accessed 2026-12-20.

## How to read this

Every claim carries one of these evidence tags. **Nothing here was run or
printed by the capture researcher**. Separate software checks are in the [web](web-tools.md#test-log) and [CAD](cad.md) notes.

| Tag | Meaning |
| --- | --- |
| **[D]** | Read in the project's or vendor's own documentation or README |
| **[V]** | Vendor marketing claim, not independently checked |
| **[S]** | The project's own self-reported test result |
| **[T]** | Third-party report, with testing scope noted in the text |
| **[R]** | Search-result summary only; the primary page was not read |
| **[I]** | Researcher inference, not stated by any source |

"Direct" means the tool itself emits a Gridfinity bin. "Handoff" means it
emits an outline or mesh that some other tool must turn into a bin.

## 1. Recurring findings in the reviewed tools

- The single-photo outline tools below produce **2D silhouettes**. Where a pocket depth control is documented, it is a separate setting. A known height used to correct a photograph is different from a measured 3D surface. [I]
- The dominant scale reference is a **plain sheet of paper of known size**
  (A4/Letter); a smaller group uses a **printed marker sheet** (ArUco-style).
  Picking the wrong paper size silently rescales the output. [D]
  ([Tooltrace how-to](https://www.tooltrace.ai/how-to))
- **Thick objects trace oversize**, because the paper calibrates the table
  plane and the visible edge is nearer the lens. Tracefinity documents the
  perspective effect with examples. A 15 mm edge gives about 5% from 30 cm,
  2.5% from 60 cm, 1% from 1.5 m; 75 mm edge = 33% from 30 cm. [D]
  ([Tracefinity uploading-photos](https://github.com/tracefinity/tracefinity/blob/main/docs/usage/uploading-photos.md))
- Common failure cases across the documentation include: reflective/chrome,
  transparent, very thin, paper-coloured, shadowed, and touching objects. [D]
  ([Tracefinity tracing](https://github.com/tracefinity/tracefinity/blob/main/docs/usage/tracing.md),
  [gridfinity-outline README](https://github.com/ckaerospace/gridfinity-outline),
  [LyraMaker](https://lyramaker.com/products/tool-trace/))
- Several tools ship a cheap **fit check before printing** (1:1 paper PDF, or
  a thin printed ring of each pocket). [D]
  ([Tooltrace how-to](https://www.tooltrace.ai/how-to),
  [gridfinity-outline README](https://github.com/ckaerospace/gridfinity-outline))
- No published, independent accuracy benchmark comparing these tools was found.

## 2. Photo to Gridfinity projects with public repositories

Repo stars, licence and dates are from the GitHub API on the access date.

### Tracefinity — [tracefinity/tracefinity](https://github.com/tracefinity/tracefinity)

- **Status:** MIT, 812 stars, created 2026-02-05, pushed 2026-12-18.
  Covered by Hackaday. [D]
  ([Hackaday 2026-09-04](https://hackaday.com/2026/09/04/take-tool-photo-generate-custom-gridfinity-bin/);
  the article describes the workflow, it does not report a fit test)
- **Input:** JPG/PNG/WebP/HEIC photo, tools on A4, Letter, A3 or Tabloid;
  tools may overflow the sheet; user adjusts the paper corners. Uploads are
  downscaled to 2048 px on the long edge. [D]
- **Tracing:** three interchangeable ways, all producing a black/white mask
  that OpenCV turns into polygons. Local models (IS-Net default, about 0.8 s
  and 2 GB RAM; BiRefNet Lite 13 GB; InSPyReNet 6 GB), a Gemini image model,
  or remote saliency via fal.ai or Replicate. A manual route lets the user
  generate a mask elsewhere and upload it. [D]
- **Output:** STL; 3MF only when the bin has text labels; SVG of individual
  outlines. README lists no DXF. [D]
  ([exporting](https://github.com/tracefinity/tracefinity/blob/main/docs/usage/exporting.md))
- **Editable state:** saved tool library, vertex editing, rotate, scale to a
  typed measurement, smoothing toggle, projects, bin builder with snap to
  grid, bed splitting, interior holes preserved. [D]
- **Platform:** single Docker image (amd64 and arm64), Helm chart, or Python
  3.11+ with Node 24+. Local models need AVX. [D]
- **Privacy:** local models need no network. With a remote provider the
  corrected crop is sent out, and can be re-sent larger when a tool overhangs
  the sheet. Original uploads are deleted after perspective correction. [D]
- **Hosted version:** free 10 traces then 1 a month; EUR 4.99/month for 30;
  EUR 9.99/month for 100. Images are processed on the vendor's servers and
  stored on DigitalOcean Spaces; removed within 30 days of account deletion. [D]
  ([tracefinity.net](https://tracefinity.net/),
  [privacy](https://tracefinity.net/privacy))
- **Documented failure cases:** very thin tools, reflective or transparent
  tools, overlapping tools, thick objects (examples above). [D]
- **Declared scope limits:** the project's constitution records SVG import
  (#134) and free-form non-Gridfinity bins (#72) as out of scope. [D]
  ([CONSTITUTION.md](https://github.com/tracefinity/tracefinity/blob/main/CONSTITUTION.md))
- **Derivatives:** [tfcollins/toolfinity](https://github.com/tfcollins/toolfinity)
  is a fork (MIT, 0 stars). [neilyboy/tracefinity](https://github.com/neilyboy/tracefinity)
  is a separate self-hosted project whose description claims SVG/DXF/STL/3MF/STEP
  export (1 star, no licence detected). [D] Neither was examined further.

### Pocketry — [wcscr/pocketry](https://github.com/wcscr/pocketry)

- **Status:** AGPL-3.0, 29 stars, created 2026-08-27, pushed 2026-12-20. [D]
- **Input:** PNG/JPEG/WebP photos, **or closed SVG outlines**. Optional
  printable A4/Letter calibration sheet with four markers for scale and
  perspective. [D]
- **Output:** STL, 3MF, fit checks; SVG and DXF for shadow boards and CNC.
  Gridfinity bins or standalone flat-bottom bins. [D]
- **Editable state:** projects saved locally, undo, editable backups, optional
  connected project folder with named revisions. [D]
- **Platform and privacy:** runs in the browser; README states photo
  processing, storage and model generation stay on the device. Mobile support
  "still in development"; desktop recommended. [D]
- **Testing:** README says the sample library includes physically printed
  designs with photos. [S] Not checked.

### gridfinity-outline — [ckaerospace/gridfinity-outline](https://github.com/ckaerospace/gridfinity-outline)

- **Status:** 0 stars, no licence detected by GitHub, created 2026-10-10. [D]
- **Input:** phone photo on the project's own printed A4 marker sheet, any
  camera angle. Fallback: tap four corners of any known rectangle, such as a
  cutting mat. [D]
- **Processing:** fully client-side PWA (OpenCV.js, manifold WASM, three.js),
  works offline after first load. Optional MobileSAM "smart select", about
  60 MB downloaded on first use. [D]
- **Height handling:** documents a
  **parallax correction for tall objects**, using a typed height plus camera
  pose from EXIF focal length, sheet perspective, or a printed height tag
  laid on top of the object. [D]
- **Output:** binary STL, a 1.2 mm fit-test STL, SVG and DXF with separate
  layers for outline, pocket, notches and bin. [D]
- **Self-reported tests:** on rendered images with a known camera, corrected
  footprint within 0.5 mm on every side in 43 of 51 cases (median 0.11 mm,
  worst 1.25 mm). [S]
- **Self-declared limits:** not tested on a real iPhone; height correction not
  checked on real photos of measured objects; baseplate fit checked against
  published numbers only, not test-printed; bins are solid blocks; shadow
  model calibrated on one real photo set; one connected region per photo. [D]

### outline-app — [georgslazdans/outline-app](https://github.com/georgslazdans/outline-app)

- **Status:** AGPL-3.0, 314 stars, created 2024-07, pushed 2026-10. Hosted at
  [outline.georgs.lv](https://outline.georgs.lv/). [D]
- **Input:** photo of an object on uniform paper. **Paper detection can be
  skipped for scanned images**, so a flatbed scan is a documented input. [D]
- **Pipeline:** bilateral filter, greyscale, adaptive threshold, Canny; paper
  contour gives scale. [D]
  ([Hackaday 2024-09-14](https://hackaday.com/2024/09/14/create-custom-gridfinity-boxes-using-images-of-tools/))
- **Editable state:** contour point add/remove, offset along normals, contour
  splitting, text, primitives, box splitting. [D]
- **Platform:** Next.js, builds to static files. Export formats are not stated
  in the README. [D]

### gridfinity-bin-skill — [davideellis/gridfinity-bin-skill](https://github.com/davideellis/gridfinity-bin-skill)

- **Status:** 0 stars, no licence detected, created 2026-12-11. [D]
- **What it is:** an agent skill plus three Python scripts, also runnable
  without an agent. Dependencies: OpenCV, shapely, manifold3d. [D]
- **Scale reference:** a **3D-printed 200 x 200 mm plate with inlaid ArUco
  markers**, light and dark variants, with a clip-on extension to about 390 mm. [D]
- **Processing:** marker homography, shadow filter, parallax correction from
  the solved camera position, corner-preserving smoothing, clearance, layout. [D]
- **Output:** two-part 3MF with filaments assigned, STLs, preview, optional
  fit-test rings. Tuned for one specific two-colour printer. [D]
- **Testing:** synthetic renderer plus watertight checks. [S]

### Adjacent approaches to generating geometry

- [monicaslgc/Gridfinity-Cutout-Generator](https://github.com/monicaslgc/Gridfinity-Cutout-Generator)
  (MIT, 0 stars): an LLM names the object from text or a photo, looks up
  published dimensions online, and emits box-shaped proposals. It never
  measures the object in front of the user. [D]
- [zanewebb/gridfinity-mcp](https://github.com/zanewebb/gridfinity-mcp):
  text to parametric bins via CadQuery. No object capture. [D]

## 3. Direct: commercial photo to Gridfinity

| Tool | Scale reference | Processing location | Exports | Price | Evidence |
| --- | --- | --- | --- | --- | --- |
| [Tooltrace](https://www.tooltrace.ai/) | Letter or A4, user clicks the paper | Site says files are "generated securely on your device"; privacy policy not retrieved | Gridfinity: STL, 3MF, STEP. Foam: DXF, SVG | Free with 3 active traces; Pro USD 8/month | [D] [how-to](https://www.tooltrace.ai/how-to), [pricing](https://www.tooltrace.ai/pricing) |
| [TracetoForge](https://tracetoforge.com/) | Plain paper | Browser (OpenCV) | STL, 3MF, SVG, DXF | Trace and preview free; 1 free export; USD 4.99 once for unlimited | [D] |
| [GridPilot](https://gridpilot.us/) | Not stated on pages read | Server-side, hosted in the US | DXF, 3MF; STL on paid plans | 100 sq in/month free; USD 3.99/month for 4,500; USD 16.99/month unlimited | [D] [pricing](https://gridpilot.us/pricing), [privacy](https://gridpilot.us/privacy) |
| [Tracemate](https://tracematehq.com/) (beta) | A4, A5 or Letter | "On-device object detection" | STL only | 3 downloads free; EUR 4.99 for 10; EUR 19 for 50, valid 12 months | [D] |
| [LyraMaker Tool Trace](https://lyramaker.com/products/tool-trace/) | Typed paper width; user must crop the photo to the paper edges | Browser (Potrace + OpenSCAD WASM) | STL, 3MF | Free | [D] |
| [ShapeScan](https://shapescan.pt/) | Printed ArUco sheets, A5 to Tabloid | Server (queues; offline mode is a roadmap item) | SVG, "Fusion SVG", DXF, PNG, STL, STEP; has a Gridfinity bin builder | Free with paid Premium; prices not on the page read | [D] |

Further detail and failure evidence:

- **Tooltrace, independent use.** CNC Kitchen built real bins with it. Findings:
  in that test, the default "medium" offset was usually too loose and "small" fit better;
  multi-coloured tools needed extra click markers or the cutout would not fit;
  the version tested added a 10 mm base, so bin height does not follow the 7 mm
  unit without manual arithmetic; iOS was "a bit buggy". [T]
  ([CNC Kitchen, 2025-08-30](https://www.cnckitchen.com/blog/this-free-ai-tool-auto-generates-gridfinity-bins))
- **Tooltrace, features.** Per-tool pocket depth in Gridfinity mode; a slower
  "Detail mode" taking up to a minute per tool; a 1:1 size-check PDF; vendor
  names wrong paper selection and parallax as the top cause of misfit. [D]
  The [pricing page](https://www.tooltrace.ai/pricing) lists DXF, SVG and STL on Free. The [guide](https://www.tooltrace.ai/how-to) also describes 3MF and STEP without resolving plan eligibility. [D]
- **TracetoForge.** The vendor's own comparison says it has no magnet holes
  and no labels. [D]
  ([comparison post](https://tracetoforge.com/blog/tracetoforge-vs-tooltrace-vs-gridpilot/);
  a competitor-written comparison, treat its claims about others as [V])
- **GridPilot.** Uploaded photos are processed server-side and kept while the
  account is active; deleted project data removed within 7 days. [D]
- **LyraMaker.** Threshold-based, no perspective correction described; touching
  tools merge into one pocket; shiny tools need matte tape. [D]
- **ShapeScan.** States that shadows, reflections and transparent materials may
  still need a better photo or manual editing. API access is a roadmap item,
  not available. [D]
- **customgridfinity.com** returned HTTP 530 on every attempt; only a search
  snippet exists for it. [R]

## 4. Handoff: outline in, Gridfinity out

- **Gridfinity Extended custom cutout (OpenSCAD).** The documented manual
  route: photograph the object beside a ruler, caliper or coin, or scan it on
  a flatbed at known DPI; scale and Trace Bitmap in Inkscape; export plain SVG
  at 96 DPI; load into the cutout script locally or in the MakerWorld
  customiser. The docs call scale "the key challenge". Every step is manual. [D]
  ([ostat docs](https://docs.ostat.com/docs/openscad/gridfinity-extended/custom-cutout/))
- **Pocketry** accepts closed SVG outlines directly (section 2). [D]
- **Tracefinity** does not, by declared policy (section 2). [D]
- **PrusaSlicer SVG tool.** Adds an SVG to an object with a "Cut" operation
  that subtracts it, with depth, size, rotation and mirror, and the SVG stays
  editable. [D]
  ([Prusa help](https://help.prusa3d.com/article/svg-embossing-tool_686167))
  Using it to cut a tool pocket into a solid Gridfinity bin is an inference;
  no source shows it, and how SVG units map to millimetres there was not
  verified. [I]

## 5. Adjacent: foam and shadow-board tools

No direct Gridfinity export was verified for the specific products below. Any route into Gridfinity is a handoff
through their SVG, DXF or STL output, and is **speculative** unless noted. [I]

| Tool | Capture method | Output | Notes | Evidence |
| --- | --- | --- | --- | --- |
| [Shadow Forge](https://shadowforge.tools/) | Phone photo on plain paper, several sizes | DXF, STL of the pocket, PDF drawing | Browser-side geometry; kerf and fillet compensation; 7-day trial, price not captured. Accuracy and review figures on the page are marketing. | [D] / [V] |
| [toolKaiser](https://apps.apple.com/us/app/id1528414619) | iOS app, photos on white paper, Letter to A2 | SVG, DXF, PDF via a web editor | Listed free. Visible reviews date from 2021; maintenance status unknown. | [D] |
| [Trinckle Photo-to-Outline](https://www.trinckle.com/help-center/photo-to-outline-walkthrough) | Printed reference sheet, A4, A3 or Letter | 3D geometry, pushed into Shadow Boards | [Shadow Boards](https://www.trinckle.com/help-center/shadow-boards-walkthrough) also imports STL, STEP or 3MF tool models and exports STL or STEP. Pricing not found. | [D] |
| [CasePro photo trace](https://www.casesbysource.com/blog/how-to-use-the-casepro-designers-photo-trace-tool) | One object per photo, plain contrasting background | An ordered foam insert; no file export described | Scale comes from one typed measurement. | [D] |
| [OPT-I-STORE](https://www.core77.com/posts/145298/OPT-I-STORE-Lets-Users-Easily-Create-Custom-Foam-Inserts) | Mailed paper template with perimeter markings, phone photo | An ordered foam insert | Reported as Europe-only. | [T] |
| [Kaiser Manufacturing](https://ctemag.com/?p=102000) | Rented portable 3D scanner, whole drawer at once | Machined two-colour foam | Claims 0.02 in accuracy over 24 x 48 in. Service, not software. | [V] |
| [Shadow Foam guide](https://shadowfoam.com/blogs/article/making-your-own-custom-foam-inserts) | Manual, calibrated image in a vector editor | DXF | Search summary only. | [R] |

## 6. Outline scanners and hardware

- **Shaper Trace.** A 338 x 248 mm frame (capture area 263 x 173 mm) plus a
  browser app that turns a **drawing** inside the frame into an SVG. USD 99,
  no subscription, one activation code per account, iOS and Android. [D]
  ([Shaper Trace](https://www.shapertools.com/en-us/trace))
  It is documented for dark pen on light paper. Capturing an object's
  silhouette, or a pen line drawn around a tool, is not documented. [I]
- **Flatbed scanner.** Documented as the best-precision option for small
  objects in the Gridfinity Extended guide, and accepted by outline-app
  (sections 4 and 2). Limited to objects that fit the glass. [D]
- **Printed or 3D-printed marker references** replace plain paper in ShapeScan,
  Pocketry, gridfinity-outline, Trinckle and gridfinity-bin-skill. [D]
- The examples here range from reference frames to general-purpose scanners. This sample cannot establish that a dedicated scanner is unavailable.

## 7. 3D and CAD capture

- **Structured-light or laser scan, then slicer subtraction.** One written-up
  build: side cutters scanned on one side with an Elegoo M1 Ultra (a review
  unit), underside closed in the scanner software, mesh added to a solid 5 x 2
  x 3-unit bin as a "Negative Part" in the slicer. No CAD. [T]
  ([raspberry.tips](https://raspberry.tips/en/3d-druck/scan-tool-gridfinity-insert))
  - Failure reported: on the chrome head neither blue laser nor infrared gave
    a usable scan; tape or scanning spray was needed. [T]
  - Constraints reported: the mesh must be closed or the slicer cannot
    subtract it; the bin must be a solid block; the cavity can only go as deep
    as the tool's widest point or it becomes an undercut. [T]
  - [PrusaSlicer documents slice-time subtraction](https://help.prusa3d.com/article/negative-volume_238503). Export behavior in other slicers was not verified. [D]
- **Phone LiDAR.** One study reported roughly ±1 cm for
  objects over roughly 10 cm a side, with detection failing near 5 cm. [R]
  ([Scientific Reports 2021](https://link.springer.com/10.1038/s41598-021-01763-9))
  [FitGrid](https://apps.apple.com/au/app/fitgrid-gridfinity-designer/id6817166019) explicitly advertises LiDAR-based Gridfinity inserts. [V] Independent accuracy on that app was not established. See [phone applications](field-notes.md#phone-and-tablet-applications).
- **Single-image AI 3D generation.** Research abstracts state that single-view
  reconstruction does not recover real-world scale. [D]
  ([arXiv 2601.20051](https://arxiv.org/abs/2601.20051), abstract only)
  No Gridfinity workflow built on such a model was found. [I]
- **CAD-model import.** Trinckle Shadow Boards takes existing STL, STEP or 3MF
  tool models and generates cavities; it is not a Gridfinity tool. [D]

## 8. Gaps and unverified items

- No first-hand testing of any tool. Every accuracy figure is vendor-claimed
  or self-reported unless identified as an external test or study.
- No evidence in the single-photo tools reviewed of a measured 3D profile including obscured surfaces.
- Not retrieved: Tooltrace privacy policy (guessed URLs returned 404),
  ShapeScan and Shadow Forge prices, Trinckle pricing, customgridfinity.com
  (HTTP 530), the MakerWorld custom-cutout page and the Printables Gridfinity
  Extended page (HTTP 403).
- [danieldidla/Gridfinity-Advancet-Cutout-Generator](https://github.com/danieldidla/Gridfinity-Advancet-Cutout-Generator)
  appeared in search (paper-corner detection, homography, GrabCut) but the
  repository returned 404. [R]
- Additional [field reports](field-notes.md#evidence-from-people-using-the-systems) include both successful and loose fits with Tooltrace. They provide no controlled comparison.
- Export formats for outline-app, and DXF/STEP support in Tracefinity, were
  not confirmed beyond what the READMEs list.
- Bambu Studio and OrcaSlicer SVG handling, and Fusion or FreeCAD scaled-image
  workflows fall outside this note. [Autodesk documents manual image calibration and tracing](https://help.autodesk.com/view/fusion360/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FHow-to-Import-an-Image-as-an-Attached-Canvas.html).
- Many projects here are under a year old; licences marked "none detected"
  mean no licence file was recognised, which leaves reuse rights unclear.
