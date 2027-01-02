# Magnet pens

Two hand tools for pressing in magnets, one per polarity, with a 2 × 3 Gridfinity case. A Bambu project rebuilt for the Snapmaker U1. Sliced offline, not printed.

## Parts and files

Each project has four plates. Outputs stay in the ignored `workspace/library/downloads/magnet-pen/u1/` because the source's reuse terms are not recorded in the file.

| Plate | Parts | Toolheads | OrcaSlicer estimate, 6x2 |
| --- | --- | --- | --- |
| 1 pens | Two bodies and two shuttles, 0.12 mm layers | 4 black | 17 g, 1 h 53 min |
| 2 magenta knob | Knob and slider, cream label | 1 magenta, 2 cream | 3 g, 35 min |
| 3 blue knob | Knob and slider, cream label | 3 dark blue, 2 cream | 3 g, 35 min |
| 4 case | 83.5 × 125.5 × 27 mm bin, black label | 2 cream, 4 black | 65 g, 1 h 40 min |

Source: `Magnet+Pen.zip`, SHA-256 `0c2be341e01736ffd21cfa03c5e39af4713cff1602f2ce5f749fefa5cb2c2a11`. It holds one project for the X1C, P2S and A1 and one for the H2 series, each with 22 plates named by magnet size. The files name no author or licence. The likely origin is [Magnet Pen](https://makerworld.com/en/models/663160-magnet-pen) on MakerWorld, not confirmed.

The 6x2 and 6x3 tools are the same. Bodies and shuttles match, and the knobs and cases differ only in the label. One pair serves both magnets.

## Two-pair case

An original 2 × 3 case that replaces plate 4. It holds two pairs of pens lying down, 6x2 and 6x3, under a stacking tray and a shallow top bin.

![Holder, pens, tray, section and top view](case/views/overview.png)

| Part, one of each | Editable source | Print file | Outside, mm | Snapmaker Orca estimate |
| --- | --- | --- | --- | --- |
| Pen holder, 4 units | `case/pen_holder_2x3x4.step` | `case/pen_holder_2x3x4.stl` | 83.5 × 125.5 × 31.8 | 64 g, 1 h 47 min |
| Tray, 6 units | `case/tray_2x3x6.step` | `case/tray_2x3x6.stl` | 83.5 × 125.5 × 45.8 | 67 g, 1 h 50 min |
| Top bin, 3 units, flat base | `case/top_flat_2x3x3.step` | `case/top_flat_2x3x3.stl` | 83.5 × 125.5 × 24.8 | 31 g, 45 min |

The holder and tray stack to 73.8 mm, the same as the [tall bins](../tall-bins/PROJECT.md). The tray is an ordinary Gridfinity bin with two scooped compartments. Pens rest with 1.35 mm between the knobs and the tray. Press the tip of a pen down into the front well and the knob rises above the rim. None of the parts has magnet holes. Print all of them feet down without supports.

The top bin replaces an earlier flush lid. It has no dividers and one flat 1.2 mm base in place of separate feet, so it closes both tray compartments like a lid. It is about 20 mm deep inside to the underside of the next bin, and 81.1 × 123.1 mm between the walls. With it the stack is 94.8 mm, within the 25 mm allowed above the tall bins and 0.2 mm under the 95 mm drawer figure. It has a standard rim. Because of the flat base it sits on 2 × 3 rims only, not on a baseplate.

Rebuild with `.local/cq/bin/python workspace/projects/gridfinity/magnet-pen/case/build_case.py`. The unit split, pen size and spacing are constants at the top.

Digital checks, 28 December 2026: each STEP file is one valid solid, each mesh is closed, and nothing overlaps with the pens at rest, stacked, or tipped for removal, or with the top bin seated and lifted. The pens were modelled as plain cylinders at the source's largest diameters, 95 mm long. Slices used default 0.20 mm PLA settings and Cool Plate, so select Textured PEI and slice again. Not printed. The pen's assembled length and the tipping action still need a physical check.

## Reproduce

Unpack the zip, then from the repository root:

```sh
python3 -I workspace/projects/gridfinity/magnet-pen/build_u1.py \
  "workspace/library/downloads/magnet-pen/original/Magnet Pen AIO X1C P2S A1.3mf" \
  workspace/library/downloads/magnet-pen/u1/magnet-pen-6x2-u1.3mf --size 6x2
```

Any plate name from the source works for `--size`. Only 6x2 and 6x3 have been sliced. Open the result in OrcaSlicer. Snapmaker Orca 2.4.2 rejects its start G-code.

- Printer and filament settings come from the [Wago base](../Books/Wago/1-book-base.3mf). The author's 3 walls, Arachne, wall order, infill and 0.2 mm first layer are kept.
- The source prints its four objects one after another. The U1 needs more room around tall parts, so each group has its own plate and prints by layer. Colour changes are then limited to the label layers.
- An outer brim was added because the parts are 82 to 90 mm tall on small feet. Trim it fully from the shuttles and body ends.
- Colours follow the filaments the printer reported on 28 December 2026: magenta, cream, dark blue and black in toolheads 1 to 4, all Generic PLA. The author's red is magenta and white is cream. After changing filament, edit `COLOURS` and `TOOL` in the script.

## Evidence

Digital checks, 28 December 2026: OrcaSlicer 2.5.4 sliced all four plates of both sizes without warnings, on Textured PEI. Toolpaths for 6x2 stay inside the bed and the 0.12 mm layers survive on plate 1. The source meshes for both sizes are closed.

Not checked: sliding fit, magnet fit, and assembly. Print plates 1 and 2 first and try one pen before the rest. Keep the two pens' captive magnets in opposite polarity.
