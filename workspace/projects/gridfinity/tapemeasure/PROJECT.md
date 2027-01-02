# Stanley FatMax Classic 16' tape measure

A published 2 × 2 Gridfinity bin holds the tape upright, used unchanged. The download has been inspected and sliced offline. Nothing has been printed, and the tape itself has not been measured.

## Parts and files

| Part and quantity | Editable source | Print file and plate | Material, hardware or finish |
| --- | --- | --- | --- |
| Tape holder, 1 | None published. Mesh only | `Tape+Measure+Gridfinity.3mf`, plate 1, kept in `workspace/library/downloads/fatmax-16-tape/makerworld-785596/` | PLA, no supports. Optional 6 × 2 mm magnets, up to 16 |

Source: [Stanley Fatmax 16' Tape Measure Holder Gridfinity](https://makerworld.com/en/models/785596-stanley-fatmax-16-tape-measure-holder-gridfinity) by Dead Beat Scooter on MakerWorld, marked as an original design. The file's metadata gives the licence as CC BY-NC and a modification date of 2025-03-19. The licence on the web page was not read, because the site refuses automated requests. SHA-256 of the download: `999d14bfa8dd5fefe6504883ac498ffc99c28bce72c951ae9791bbe6460a57f8`.

The file is not stored in this repository. It carries the author's photos, account identifiers and Bambu A1 settings. Fetch it again from the link above.

The author's photos show the yellow Classic 16' labelled 33-716 in the holder. The author describes the fit as snug and recommends magnets so the bin stays down when the tape is pulled out. Cutouts on both sides let the belt clip face either way.

## Reproduce

Download the 3MF in a browser, save it in the folder above and run the check from the repository root.

```sh
python3 -I workspace/projects/gridfinity/tapemeasure/inspect_download.py \
  "workspace/library/downloads/fatmax-16-tape/makerworld-785596/Tape+Measure+Gridfinity.3mf"
```

Measured from the mesh, in millimetres, with heights taken from the bottom of the feet:

| Feature | Value |
| --- | --- |
| Outside | 83.5 × 83.5 × 39.65, a standard 2 × 2 footprint with a stacking lip |
| Pocket floor | 7.0 |
| Pocket for the case | 48.5 across the thickness, 71.5 along the length |
| Belt clip relief | Widens the pocket to 62.5 over the middle 42.4 of its length, on both sides |
| Side cutouts | Sill about 18 high, under the faces of the tape |
| Magnet holes | 16, each 6.0 diameter and 2.0 deep, at 8.25 and 33.75 from the centre lines |

The magnet holes sit 25.5 apart within each cell. The usual spacing is 26, so each hole is 0.25 off. That should not matter for magnets. The holes are drawn at the nominal magnet diameter, so expect a press fit or a drop of glue. The [fit kit](../Fit-kit/README.md) has a magnet ladder for checking the actual hardware. There are no screw holes.

Print it as it sits in the file, feet down. The project was saved for a Bambu A1 at 0.24 mm layers, 2 walls and 5% infill. Open it in the slicer for the printer in use and choose that printer's own profile.

## Evidence

[Sections](views/sections.svg) show the plan at 12 mm and three vertical cuts.

Digital checks, 20 December 2026:

- The mesh is one closed shell with no open or non-manifold edges. Units are millimetres. Volume is 112 cm³.
- Snapmaker Orca 2.4.2 sliced plate 1 offline for a Snapmaker U1 with a 0.4 mm nozzle, using the helper's default profile. Settings were 0.20 mm layers, 2 walls, 15% infill, generic PLA, no supports and Textured PEI at 65 °C. It reported 51 g and 1 h 28 min with no plate warnings. This is an estimate from default settings.
- The author's own slice for the A1 recorded 43 g and about 1 h 16 min.

Not yet checked:

- **Loaded height.** The tape stands on a floor 7 mm above the feet, so it tops out at 7 mm plus the height of the case. Under a 95 mm drawer ceiling the case can be at most 88 mm tall, less whatever the drawer needs to move. Measure the case standing on its base.
- **Fit.** The pocket has not been compared with a measured tape. Check case thickness against 48.5 and length near the base against 71.5.
- **Magnets.** Confirm the hole size against the magnets on hand before pressing in all sixteen.
