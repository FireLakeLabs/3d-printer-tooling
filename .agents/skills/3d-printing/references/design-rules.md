# Design rules for FDM parts

Adapted from [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/) by Rahix (4 May 2025), who has not reviewed this version. Codes such as R2.3 are the article's rule numbers, so look there for the reasoning and drawings. We changed the rules after [further research](../../../../docs/research/design-for-printing/README.md) and [slice tests](../../../../docs/research/design-for-printing/slice-tests/README.md).

These are starting points for functional parts on a 0.4 mm nozzle. **Sliced** means seen in our toolpaths, not in a print. **Untested** means nothing printed here supports the number. Angles are from vertical: 0° is a wall, 90° a flat ceiling.

For screws, inserts, press fits, clips, hinges, moving pieces or a second support material, also read [joints and mechanisms](design-rules-joints.md). For a download or generated part, sections 3 to 6 are a review list.

## 1. Settle the job

- List the loads, how long they stay on, heat, and what happens if the part lets go.
- Measure every state of the object it holds: closed, sprung open, capped, with its clip. Our first cutters holder failed on a handle width, not on printer tolerance.
- Record the slicing profile: slicer and version, layer height, first layer height, line width, wall generator, elephant's foot compensation and supports. Stock U1 0.20 mm Standard has a 0.25 mm first layer and 0.15 mm compensation in both slicers. Snapmaker Orca 2.4.2 uses Classic walls. OrcaSlicer 2.5.5 uses Arachne.

## 2. Choose the orientation

- Run the lines along the tension side of any pull or bend (R1.1). Layers pull apart at clearly lower loads and snap more easily. Never bend a clip or hook across them.
- Look for the orientation that also avoids supports (R3.1, R3.2). If none suits both, compare splitting the part with supporting one broad, flat, reachable face (R1.2, R3.3).
- Keep supports out of pockets and off surfaces that locate something. Export in the print orientation.

## 3. Check every underside

- **Overhangs:** design to 45°. Steeper needs a chamfer, a bridge, a support or a test piece. **The slicer may not warn.** It said nothing about a 58° hood in one of our holders, so run the [underside check](../../../../tools/README.md#underside-check) on the model itself.
- **Bridges:** straight, and anchored at both ends. Test any span over about 20 mm, or any whose sag would touch something (untested). A sloping ceiling between two walls is an overhang.
- **Horizontal holes:** a teardrop with a 90° point, or a flat roof on larger ones (R2.2). The article raises the roof 0.4 mm on a 10 mm hole to allow for sag.
- **Horizontal edges:** chamfer those that face down and fillet vertical ones (R2.1). Keep the fillet at a loaded inside corner. Do not chamfer a standard Gridfinity foot or the mouth of a press-fit hole at the bed.
- **Supports:** turning them on for one feature affects the whole part. Snapmaker Orca then fills bed-facing magnet holes, and both slicers fill counterbores (sliced). Block supports there.

## 4. Draw walls the slicer can print

- Make ribs, fins and raised strokes at least 0.85 mm wide, which gives two full lines. With Classic walls, fins of 0.4 mm and free walls of 0.35 mm vanish, and walls of 0.4 to 0.6 mm get 1.2 to 1.6 times their plastic (sliced). Expect those to print wide.
- For anything thinner use Arachne, record it and inspect it in the preview.
- Walls of 1.2 mm suit bins. Use more where a tool leans. Stiffen thin shells with ribs, folds or dividers.
- On a solid loaded part, thicken the section and add wall loops before infill (R1.3, R1.5). For a plate bent across its face, add top and bottom layers. Go solid under bolt heads and around inserts. An STL carries none of this, so write it in the project.
- Fillet inside corners and the base of posts, stops and bosses (R1.4).

## 5. Allow for fit

Name the clearance as a parameter in the CAD source and say whether it is **per side** or **total**. Total is twice the side gap for a centred pair. Look in the [measured fits](../../../../docs/measured-fits.md) before using this table.

| Fit | Start with | Basis |
| --- | --- | --- |
| Printed part sliding in a printed part | 0.3 mm per side, with a 0.2 mm sample beside it | The article's ±0.1 mm per surface can use up 0.2 mm. Untested |
| Pocket for an object measured with calipers | 0.5 mm per side around every state it takes | Our judgement. Untested |
| 6 × 3 mm magnet in PLA, hole facing **up** | 6.0 mm hole, 3.0 mm deep | Hand press chosen from one print here. Pull not recorded |

- A measured fit holds for the hardware, depth, direction, material and profile it was made with. Start from it, then recheck.
- Magnet holes facing the **bed** slice about 0.3 mm wider on the first layer, and the roof can sag. Print one foot before filling a bin. Check the spacing between magnets as well as the hole.
- Leave the slicer's X-Y compensation at 0 for fits. It moves every opening, and is dropped on colour-painted objects.
- Where a shaft must slide or turn in a round vertical hole, a small 120° corner gives the seam somewhere to go (R2.3). Elsewhere offer a concave corner on a hidden face (R2.4).
- Export fine curves. A 6 mm hole drawn with 12 sides is only 5.8 mm across the flats.
- Give pegs, lids and pockets a lead-in chamfer.
- Check the whole insertion and release path, including anything overhead. Leave more room than the measurement error.

## 6. Heights and one-layer features

- Layer tops fall at the first layer height plus whole layers. In the stock preset our Gridfinity parts slice 0.05 mm taller than drawn, so do not design a stack to its last half millimetre.
- Keep standard interface heights as drawn. Only one-layer features need to follow the layer planes.
- **Counterbore facing down (R3.5):** cut the recess. In the next layer leave a slot as wide as the through hole, right across the recess. In the layer after, leave a square of that width. Then start the round hole. Or cover the recess with one layer and cut it out afterwards (R3.4).
- Give each step exactly one layer. At 0.28 mm layers, the first step and the one-layer cover drawn for 0.2 mm disappeared (sliced). For Gridfinity feet use the generator's printable-hole option.

## 7. Bed contact

- Long parts tend to lift at the ends, whether thick or thin. Shorten or split them, or add a brim or mouse ears (R3.9).
- A tall part on a small foot needs a brim or a wider base.

## 8. Material

- Plain or matte PLA for ordinary workshop parts. Elegoo and Inland matte PLA have both been used here without trouble. Prefer plain PLA for clips, hooks and anything that pulls the layers apart. Other makers' data sheets show matte weaker there, and ours has not been strength tested.
- Keep PLA away from cars, sunny windows and warm electronics. PETG is only marginal in a hot car.
- PLA and PETG relax under constant load. Rest weight on a ledge, let clips close without strain, and do not rely on a press fit alone where letting go matters. Try a loaded sample before trusting a shelf or hook.

## 9. Labels and colour

- Engrave strokes of 0.6 mm or more, 0.5 mm deep, on a vertical face where possible (R6.4, R6.5). Check what remains behind them: 0.7 mm in a 1.2 mm wall.
- Flush two-colour text is an alternative on a top or bed face. Use strokes of 0.8 mm or more (untested).
- Keep each close fit on one toolhead.

## 10. Before calling it done

Look at the sliced layers of every thin feature, bridge, underside and fit, on every plate. A slice without warnings is not that check. Record what was inspected, which rule was set aside and why, and what only a print can settle.
