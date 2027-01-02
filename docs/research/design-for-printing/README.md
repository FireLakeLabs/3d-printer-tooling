# Design for printing: findings and recommendations

2 January 2027 · Digital work only. Nothing was printed.

This started with Rahix's article [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/). We adapted it into the [design rules](../../../.agents/skills/3d-printing/references/design-rules.md) and a [joints page](../../../.agents/skills/3d-printing/references/design-rules-joints.md) for the printing skill. Five research passes looked at his sources, the OrcaSlicer and Snapmaker documentation, materials and other guides. Two reviewers on different models, Claude Fable 5.2 and GPT-6.3 Astra, then looked for gaps separately and answered each other. The coordinator, Claude Opus 5.6, checked the claims that mattered most against sources and local slices.

## Verdict

The article is a sound base, and most of its rules stand. It is written for loaded machine parts that anyone can print. Ours are mostly thin-walled holders for a measured object, made on one machine. That difference explains most of the gaps.

## Gaps in the article

| Gap | What we found | Now in the rules |
| --- | --- | --- |
| Overhang and wall limits | It assumes overhangs "print fine" and gives no minimum wall | 45° from vertical, 0.85 mm ribs, 1.2 mm bin walls |
| The slicer's effect on geometry | Wall type, first layer height and supports change what gets printed | Record the profile, inspect the layers |
| Clearance | Gaps are not marked as total or per side. No case for a bought object in a pocket | Always stated, with a starting table |
| Load over time | PLA and PETG relax. Creep and material choice are not discussed | Ledges, unstrained clips, loaded samples |
| Elephant's foot | Never mentioned | Chamfer, except at press-fit mouths and standard feet |
| Several toolheads | Written for one nozzle and one material | Second-material supports, close fits on one toolhead |

## Rules we changed

- **Layer strength (R1.1).** "Roughly 3 times" cites a video we could not review. Other tests put PLA layers at about half to nine tenths of flat strength, and ASA near a third. The direction is right, so the rules give no multiplier.
- **Warping (R2.6).** Long parts lift even when thick. Bulk alone does not prevent it.
- **Round press fits (R2.8).** Not banned. The fit kit's 6.0 mm magnet hole was chosen from a print.
- **Threadlocker (R5.1).** Use a lock nut. Henkel does not normally recommend its 243 on plastics.
- **Inserts and nuts (R5.5, R5.6).** In one PETG test inserts tripled the tightening torque without raising pull-out. A side-slot nut held about half as much as one underneath.
- **Tuning fits by test print.** The article avoids it for portability. On one machine a measured fit is better, if its conditions are recorded.

## What the slices showed

Details and limits are in the [slice tests](slice-tests/README.md).

- Under Snapmaker Orca's stock U1 profile, fins of 0.4 mm and free walls of 0.35 mm vanish. Walls of 0.4 to 0.6 mm get 1.2 to 1.6 times their plastic.
- At 0.28 mm layers, a one-layer cover and the first counterbore step drawn for 0.2 mm disappear.
- Turning on supports fills counterbores in both slicers, and bed-facing magnet holes in Snapmaker Orca.
- A 58° overhang produced no warning and no overhang label.

## Parts to check before printing

| Part | Concern | Next step |
| --- | --- | --- |
| [Flush cutter holder](../../../workspace/projects/gridfinity/toolholders/PROJECT.md) | The hood leans 58° from vertical over about 540 mm², where support is hard to remove | Print that section alone |
| [Magnet pen case](../../../workspace/projects/gridfinity/magnet-pen/PROJECT.md) | Recorded as 0.2 mm under the 95 mm limit. Each of the three parts slices 0.05 mm tall, so the margin could be about 0.05 mm | Measure the drawer opening first |
| [Tape measure bin](../../../workspace/projects/gridfinity/tapemeasure/PROJECT.md) | Sixteen bed-facing magnet holes slice to 6.3 mm on the first layer. The fit test used upward holes | Print one foot |

## Gaps in our own standards, and what changed

All five were made on 2 January 2027.

| Gap | Now |
| --- | --- |
| Print results were not written down anywhere reusable | A [measured fits](../../measured-fits.md) page, starting with the two magnet fits known to work, and linked from the skill and templates |
| Nothing looked for steep undersides | An [underside check](../../../tools/README.md#underside-check). It finds the cutter hood. Some Books parts have 48° to 50° undersides, just past the limit |
| "Checked" could mean only that a file sliced | The [slice helper](../../../tools/README.md#offline-slice-estimate) reports its settings, bed, heights and the plates it skipped. The Gridfinity validation page says a clean slice is not an inspection |
| The tuning guide sent fit results to the slicer | [The guide](../../guides/tuning-prints.md) now sends them to CAD |
| Projects did not record how they were sliced | The project and feedback templates ask for it, along with any rule set aside |

Snapmaker's process and filament presets can also be [used in OrcaSlicer](../../../tools/README.md#snapmaker-presets-in-orcaslicer), so one part can be compared in both.

## Prints that would settle the most

Textured PEI, the stock profile and your usual PLA. The first three are small enough to share one plate.

1. **Magnet foot:** bed-facing holes at several diameters and depths, plus one crush-rib pocket.
2. **Thin features:** walls and fins at 0.45, 0.6, 0.85 and 1.2 mm, with raised and engraved text. Measure the widths.
3. **Sliding pair:** round and flat-sided, at 0.1, 0.2 and 0.3 mm per side.
4. **Overhangs:** 45° to 70°, a few bridges, and a copy of the cutter hood.

## Where the reviewers differed

- **Steep hidden faces.** Fable first allowed 60°. Astra objected that one review of one machine could not support it, and Fable withdrew it.
- **Clearance numbers.** Fable wanted a table and Astra wanted a method without general values. We kept a short table with each basis stated. Astra showed that 0.2 mm per side leaves no running room in the worst case, so sliding parts start at 0.3 mm.
- **Strength figures.** Fable would say "about half" across layers. Astra would give no figure. We followed Astra.
- **Parts we did not draw.** Fable noticed that the skill skipped the rules for downloads and generated bins. They now get a review list.

## How far to trust this

- Most numbers in the rules are starting points from other people's printers. The rules mark them untested.
- None of the article's cited videos could be reviewed, because no captions were available.
- We checked a sample of the quoted figures against their sources, not all of them. For warping we confirmed the trend and not the measurements.
- The stress and strain limits in the materials note are our arithmetic. They were kept out of the rules.

## Research notes

| Note | Covers |
| --- | --- |
| [Article references](notes/article-references.md) | What the article's sources measured |
| [OrcaSlicer](notes/orcaslicer.md) | Settings that replace or clash with modelled features |
| [Snapmaker U1](notes/snapmaker-u1.md) | Profile values, build volume, materials and supports |
| [Materials](notes/materials.md) | Strength, creep, heat, warping, glue |
| [Other guides](notes/other-guides.md) | Published limits side by side |
| [Slice tests](slice-tests/README.md) | Our own toolpath checks |
