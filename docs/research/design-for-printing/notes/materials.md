# Material choice and behaviour over time

[Research index](../../README.md) · 2 January 2027 · Web reading only, nothing printed or tested here

Supplements Rahix, [Design for 3D-Printing](https://blog.rahix.de/design-for-3d-printing/), whose rule numbers (R1.1 etc.) are used below. The article does not discuss creep or name PLA.

Evidence tags:

- **[paper]** peer-reviewed or conference paper. **[abstract]** means only its abstract was read.
- **[test]** independent test with a described method, usually few samples on one printer.
- **[doc]** manufacturer data.
- **[opinion]** advice without data.
- **[unread]** seen only in a search result.
- **[derived]** our arithmetic or judgement. Not a published limit.

Numbers are marked _printed_ or _moulded_. Moulded parts have no layers, so treat their values as an upper bound.

## Short version

The stress and strain limits marked [derived] are our arithmetic from unlike sources. Use them to decide what to test, never to pass a design. They also disagree with the 2.4% strain that [OpenFlexure](article-references.md#flexures-clips-hinges-and-bearings) runs in PLA.

1. Design PLA and PETG parts so nothing stays bent or highly stressed at rest.
2. Assume half strength across layers, and much less than half toughness. Do not put a clip's bend across layers.
3. Matte PLA is a cosmetic material. Its bending strength across layers is under half that of the same brand's basic PLA.
4. PLA is unsafe in a parked car. PETG is marginal. Use ASA, ABS or PC.
5. Long parts warp even when they are thick. Shorten or split them.
6. Keep anaerobic threadlocker off plastic.

## Comparison by material

Strengths are _printed_ data sheet values in MPa, XY / Z, from one maker for consistency, all [doc]. HDT is at 0.45 MPa. Strain limits are [derived] below.

| | PLA | Matte PLA | PETG | ASA (ABS similar) | PC | TPU 95A |
| --- | --- | --- | --- | --- | --- | --- |
| Tensile, XY / Z | 39 / 35 | 32 / 25 | 48 / 39 | 52 / 35 | 55 / 34 | 27 / 22 |
| Bending, XY / Z | 76 / 68 | 53 / 32 | 81 / 64 | 74 / 42 | 108 / 55 | n/a |
| Impact, XY / Z (kJ/m²) | 26.6 / 13.8 | 19.2 / 6.6 | 21.6 / 13.6 | 41.0 / 4.9 | not used (1) | 123 / 86 |
| HDT (°C) | 57 | 58 | 69 | 100 | 112 to 117 | n/a |
| Repeated clip strain, in plane | 1% | below 1%, test it | 2% | 1% | 2% | not the limit |
| Sustained load | poor | assume worse | fair, loses screw clamp | no data found | best, moulded data | not researched |
| Shrinkage, _moulded_ | not verified | not verified | 0.4 to 0.5% [unread] | ABS 0.4 to 0.7% | 0.65 to 0.70% | not researched |
| Outdoors | no | no | no, unless UV-stabilised | ASA yes | not researched | not researched |

Sources: Bambu [PLA Basic](https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PLA_Basic_Technical_Data_Sheet.pdf), [PLA Matte (reseller copy)](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/513/product_id/2261), [PETG Basic](https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_PETG_Basic_Technical_Data_Sheet.pdf), [ASA V2.0 (reseller copy)](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/612/product_id/2399), [PC V3.0](https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_PC_Technical_Data_Sheet.pdf), [TPU 95A HF (reseller copy)](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/823/product_id/2584). Shrinkage: [ABS, Terluran GP-35](https://plasticker.de/docs/recybase/40629_1772783736.pdf), [PC, Makrolon 2405](https://solutions.covestro.com/en/products/makrolon/makrolon-2405_00945088-00009643).

(1) The PC sheet lists XY impact below Z and a lower HDT at the lighter load, so entries may be swapped. Its 2% strain is half the _moulded_ one-time limit [derived]. Sheet revisions differ, so none of these are design allowables.

## How much weaker are layers? (R1.1)

The article takes a rough 3x figure from a video, which we could not check. The direction is right. The size depends on what is measured.

| Material | Z as a share of XY, _printed_ |
| --- | --- |
| PLA | 0.90 tensile (Bambu above) [doc]; 0.74 tensile, 37.6 vs 50.8 MPa ([Prusament](https://cdn.shopify.com/s/files/1/1745/6181/files/PRUSA_PLA_TechSheet_ENG.pdf)) [doc]; 0.55 on hooks ([CNC Kitchen](https://www.cnckitchen.com/blog/comparing-pla-petg-amp-asa-feat-prusament)) [test] |
| Matte PLA | 0.78 tensile, 0.60 bending (Bambu above) [doc] |
| PETG | 0.81 (Bambu above) [doc]; 0.64, 30 vs 47 MPa ([Prusament](https://cdn.shopify.com/s/files/1/1745/6181/files/PETG_TechSheet_ENG.pdf)) [doc]; 0.46 on hooks (same test) [test] |
| ABS | 0.43, 18 vs 42 MPa ([CNC Kitchen](https://www.cnckitchen.com/blog/effect-of-disinfectant-70-ipa-on-common-3d-printing-materials)) [test] |
| ASA | 0.67 (Bambu above) [doc]; 0.29 on hooks, no enclosure (same hook test) [test] |
| PC | 0.62 tensile, 0.51 bending (Bambu above) [doc] |

- **Strength:** use 0.5 for PLA and PETG, and 0.3 for ABS or ASA without an enclosure [derived]. Three times is right for the last case and pessimistic for well-printed PLA.
- **Toughness:** here 3x is fair or kind. Unnotched impact across layers was 0.39 of in-plane for Prusament PLA, 0.34 for matte PLA and 0.12 for ASA, _printed_ [doc].
- **Settings move it:** PLA layer strength rose from 20 MPa at 190 °C to 40 MPa near 230 °C, and PETG peaked at 32 MPa near 245 °C, _printed_ ([CNC Kitchen](https://www.cnckitchen.com/blog/the-influence-of-extrusion-temperature-on-layer-adhesion)) [test]. PETG fell from 31 to 19 MPa between 0.16 and 0.28 mm layers, while PLA went the other way, 14 to 18 MPa ([Technikum Wien](https://www.mdpi.com/2504-4494/8/6/295)) [paper].

## Parts that hold a load for months

The article has no rule for this. Add one: **size for the load's duration as well as its peak.**

- **PLA fails late at modest stress.** In _moulded_ amorphous PLA under compression, each 14 MPa reduction bought only ten times more life. At 50 MPa, half its quick-test strength, it lasted little more than a day. At a quarter of its strength the expected life was about three months. PC under the same 50 MPa was good for over three months ([Smit et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2805790/)) [paper]. This is an implant study, with tests at up to 37 °C.
- **_Printed_ PLA agrees in direction.** At a nominal 15 MPa and 25 °C, the best infill settings ruptured at about 2.1 hours ([RSM study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7764475/)) [paper]. Its published creep rates look implausible, so use it only as a warning. _Printed_ tough PLA at 70% infill entered accelerating creep at 20 MPa within one-hour tests ([Gebrehiwot et al.](https://acris.aalto.fi/ws/portalfiles/portal/128779050/s11665-023-08278-6.pdf)) [paper].
- **PETG creeps too.** _Printed_, at 21 °C and half its strength, creep added about 5% to the elastic strain in 5 hours and double that in 20. At 70% of strength it added 25 to 30%. Permanent set became significant above about half strength ([creep study](https://www.mdpi.com/2073-4360/17/15/2075)) [paper].
- **PC is steadier.** _Moulded_ creep modulus falls from 2200 MPa at 1 hour to 1900 MPa at 1000 hours ([Makrolon 2405](https://solutions.covestro.com/en/products/makrolon/makrolon-2405_00945088-00009643)) [doc]. We found no usable creep data for ABS or ASA.

**Starting limit [derived]:** keep sustained nominal tension under about a tenth of quick-test strength. That is 4 to 5 MPa in plane and 2 to 3 MPa across layers for PLA and PETG at room temperature, less if warm. Measure sag on a loaded trial before trusting a shelf.

Geometry that follows:

- Hooks and shelves: deepen the section in the load direction, shorten the reach, add a gusset, and print so the tension side runs along the lines (R1.1, R1.5).
- Prefer bearing and compression over bending. Give a shelf a ledge or a hard stop.

### Clips, press fits, magnets and screws

- **A part held at fixed stretch loses grip.** _Printed_ PLA lost 11 to 14% of its stress in only 500 seconds, and samples given a thermal treatment lost more ([Bertocco et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9147248/)) [paper]. No long-term press-fit data turned up.
- **Clips (R4.3, R4.5):** the closed position should be unstrained. Retain by a hook shape, with no spring force at rest.
- **Press fits (R2.8 to R2.10):** use them to locate. Add glue, a screw or a lip where loss of grip matters.
- **Magnets:** pull is sustained and peels the magnet out. Glue it, or close the pocket over it during the print so plastic bears on its face [derived]. We found no controlled test.
- **Screws (R5.1, R5.2):** M6 bolts clamping _printed_ parts through 12 mm washers at 5.07 N·m loosened at 3.3% lower torque in PLA and 11.5% lower in PETG after 7 days ([UV-B study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659210)) [paper]. Loosening torque is an indirect measure of clamp. It contradicts the common view that PETG always creeps less than PLA. Use wide washers, retighten after a day, and use metal sleeves where clamp must last.

## Clips and flexures: strain budget

For a rectangular cantilever of length _l_ and root thickness _h_, allowable tip deflection is _y_ = 0.67·ε·_l_²/_h_. Tapering the thickness to half at the tip raises 0.67 to 1.09 ([Bayer snap-fit guide](https://fab.cba.mit.edu/classes/S62.12/people/vernelle.noel/Plastic_Snap_fit_design.pdf)) [doc].

- The guide's one-time limits, _moulded_: PC 4%, PC/ABS 2.5%. Use about 60% of that for repeated use. For amorphous plastics it allows up to about 70% of yield strain in a single brief snap [doc]. It gives no PLA or PETG value.
- BASF's manual reportedly lists ABS at 6 to 7% [unread]. _Moulded_ ABS yields at only 2.4% ([Terluran GP-35](https://plasticker.de/docs/recybase/40629_1772783736.pdf)) [doc], so the Bayer method gives far less. Use the lower number.
- _Printed_ yield strain, in plane / across layers: PLA 2.9 / 1.9%, PETG 5.1 / 2.5% (Prusament sheets above) [doc].

Applying 70%, then 60%, to those gives [derived]:

| | One snap, in plane | Repeated, in plane | Repeated, across layers |
| --- | --- | --- | --- |
| PLA | 2% | 1% | 0.8% on paper, avoid |
| PETG | 3.5% | 2% | 1% on paper, avoid |
| ABS or ASA | 1.7% | 1% | avoid |

Example: a 15 mm arm, 1.6 mm thick, allows 0.9 mm in PLA and 1.9 mm in PETG. Tapered, 1.5 and 3.1 mm.

Strain rises with thickness, so **R1.5 is wrong for flexures**: make them longer and thinner, as the article says later. Give the root a fillet near 0.6 of the thickness, where the Bayer guide shows the benefit levelling off. R4.4's end stop should act at the strain limit above.

## Repeated loads and notches (R1.4)

- _Printed_ PLA, flat on the bed: a published design curve puts the endurance limit at 0.1 of tensile strength at 2 million cycles, for at least 90% survival ([Ezeh and Susmel](https://eprints.whiterose.ac.uk/158161/1/PLA_Notch_Fatigue_Accpeted%20Manuscript_LS.pdf)) [paper]. Its slope implies about 0.4 at 1000 cycles [derived].
- Sharper notches lowered fatigue strength in the same tests. Central holes were worse than edge notches in [another study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12787623/) [abstract]. Fillet inside corners and keep holes away from cyclic tension.

## Walls or infill? (R1.3, R1.5, R3.7)

Walls first is a good default for bending. All _printed_:

- PLA tensile strength rose 51% from 1 to 3 perimeters, though top and bottom layers rose too ([PLA study](https://www.mdpi.com/2073-4360/17/13/1797)) [paper]. Hooks went from 20 to 33 kg with 4 perimeters instead of 2 ([CNC Kitchen](https://www.cnckitchen.com/blog/the-effect-of-extrusion-width-on-strength-and-quality-of-3d-prints)) [test].
- Solid is not waste when the outside size is fixed. Against 30% infill with 3 perimeters, solid bars had about 1.5 times the mass. PLA bending strength rose from 61 to 91 MPa, in step with mass. Hook load rose from 71 to 131 kg in PLA and 54 to 110 kg in PETG, faster than mass ([CNC Kitchen](https://www.cnckitchen.com/blog/whats-stronger-3d-prints-or-wood)) [test].

Where the rules fail:

| Case | Do this instead |
| --- | --- |
| Crushing, clamping, bearing | Infill matters. Solid PLA reached 60.9 MPa in compression against 43.9 for the best infill sample, at 88% gyroid, and infill percentage was the strongest factor ([PLA study](https://www.mdpi.com/2073-4360/19/1/71)) [paper]. Use solid columns under bolts |
| Pure tension or a small neck | Strength follows solid area. Make the neck solid |
| Inserts and tapped holes | Pull-out tests used 100% infill, after earlier samples broke before the insert did ([CNC Kitchen](https://www.cnckitchen.com/blog/threaded-inserts-for-3d-prints-cheap-vs-expensive)) [test]. Surround the insert with solid walls. No wall-count comparison found |
| Flexures, and long parts that warp | Thinner or shorter beats fatter |

On R5.5: in solid PETG, an M3 screw straight into plastic held 118 kg against 119 kg for a heat-set insert ([CNC Kitchen](https://www.cnckitchen.com/blog/helicoils-threaded-insets-and-embedded-nuts-in-3d-prints-strength-amp-strength-assessment)) [test]. Choose inserts for reuse and torque, not for pull-out.

## Heat

- _Printed_, lightly loaded in an oven: PLA gave at 60 °C and failed 5 °C later. PETG gave at 80 °C, ASA at about 110 °C ([CNC Kitchen](https://www.cnckitchen.com/blog/comparing-pla-petg-amp-asa-feat-prusament)) [test].
- Cars parked in summer sun averaged 69 °C on the dashboard and 47 °C in the cabin after one hour ([ASU](https://news.asu.edu/20180516-discoveries-asu-study-hot-cars-can-hit-deadly-temperatures-within-one-hour)) [test]. That is above PLA's HDT and level with PETG's.
- Keep PLA out of cars, sunny windows, warm electronics enclosures and dishwashers.
- **Do not plan on annealing PLA to size.** At 100 °C parts changed by up to 10%, shrinking in XY and growing in Z, and layer adhesion did not improve ([CNC Kitchen](https://www.cnckitchen.com/blog/better-performing-3d-prints-with-annealing-but-part-1-pla)) [test]. Anneal only heat-treatable grades, and try a test piece first.

## Warping: is R2.6 right?

Partly. Thick does beat thin, but volume does not prevent warping.

- **Length dominates.** ABS blocks with a 30 × 30 mm section and 20% infill lifted 0.9, 1.6, 2.8 and 4.3 mm at the corners for lengths of 30, 60, 90 and 120 mm. Raising height from 30 to 75 mm did not help, and taller parts cracked more ([ABS cuboids](https://pmc.ncbi.nlm.nih.gov/articles/PMC8620654/), open printer) [paper].
- **Plates about 2 to 4 mm thick are worst.** In ABS, warp grew faster than length, peaked at that thickness, and width had no significant effect ([Armillotta et al.](https://re.public.polimi.it/bitstream/11311/1048317/4/RCIM-2018%20postprint%20%281%29.pdf)) [paper].
- **Thick beats thin in PLA.** Parts 15 mm high had significantly less corner deviation than 3.5 mm ones, at 140 and 170 mm long. Corner fillets of 5 mm had no statistically significant effect on warp, though they may help the corner stay stuck ([Budinoff et al.](https://escholarship.org/uc/item/4hz237sk), eight new prints) [paper].
- **Rounding the outline is weakly supported.** Octagonal ABS sheets warped as much as square ones in simulation at the worst infill angle. Circles were insensitive to infill angle ([sheet study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10049873/)) [paper].
- **Walls and infill conflict.** On a 50 mm ABS plate, size error improved up to 5 perimeters, then worsened as corners curled. Solid infill warped least ([plate study](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/6606926)) [abstract]. We found no direct test of solid against sparse large parts.

Replace R2.6 with: keep the longest bed dimension short, avoid long 2 to 4 mm plates, split or relieve long ABS, ASA and PC parts, use round corners and a brim for adhesion, and keep draughts off. A sphere barely touches the bed, so it is a poor ideal.

## Threadlocker, glue and cleaners (R5.1)

- **Threadlocker:** Henkel says Loctite 243 is not normally recommended on plastics, especially thermoplastics, because of possible stress cracking. It cures between close-fitting metal surfaces ([243 data sheet](https://datasheets.tdx.henkel.com/LOCTITE-243-SG-en_GL.pdf)) [doc]. It may not cure in a plastic thread [derived]. Use a nyloc nut first. [Loctite 425](https://www.farnell.com/datasheets/1926428.pdf), a cyanoacrylate, is sold for plastic fasteners [doc]. Try it on scrap.
- **PLA glue:** epoxy works. With one epoxy the _printed_ PLA broke before the bond at every cure tested, while another let go at the surface unless cured warm ([lap joints](https://www.mdpi.com/2073-4360/17/6/768)) [paper]. Sand first.
- **PETG glue:** sanded with 80 grit, cleaned and bonded with a structural epoxy or polyurethane, _printed_ PETG scarf joints failed in the PETG ([scarf joints](https://mdpi.com/2504-4494/9/4/115)) [paper].
- **Cyanoacrylate:** well ahead of epoxy on _printed_ ASA ([Yap et al.](https://doi.org/10.1016/j.ijadhadh.2020.102602)) [abstract]. We found no equal test on PLA or PETG. It is the quick choice for small parts [opinion].
- **Cleaners:** in 7-day soaks of unstressed _printed_ bars, 99% isopropyl left PLA with 60 to 70% of its tensile strength and PETG with about 85%. Acetone left PLA with about 20% after an hour and PETG with about 50% after a day ([soak study](https://www.mdpi.com/2073-4360/17/12/1637)) [paper]. Keep acetone off both, beyond a brief wipe before gluing. Two days in 70% isopropyl cost PLA only 5% and PETG 13%, but ABS 22% in plane and over half across layers ([CNC Kitchen](https://www.cnckitchen.com/blog/effect-of-disinfectant-70-ipa-on-common-3d-printing-materials)) [test]. A quick wipe is low risk. Keep it off strained clips, for which we found no test.

## Sun, water and food

- **UV:** _printed_ PLA lost 34% of tensile strength in 270 days of continuous UV-A at about 43 °C ([UV-A study](https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2026.1970660/full)) [abstract]. After 24 hours of intense UV-B, unpigmented PETG lost 36% and blue PLA 5% ([UV-B study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659210)) [paper]. PETG is not an outdoor upgrade by default. Use ASA.
- **Wet filament:** ABS printed at 0.75% moisture was 25% weaker and 10% thicker than at 0.17% ([ABS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11084188/)) [abstract]. Dry filament before judging fit or strength.
- **Food:** layer grooves hold residue and brass nozzles shed metal. Prusa suggests certified coatings, or treating items such as cookie cutters as short-lived ([Prusa](https://help.prusa3d.com/article/food-safe-fdm-printing_112313)) [doc]. Use a liner or a bought insert.

## Matte and silk PLA

- **Matte:** against the same maker's basic PLA, _printed_ tensile strength is 18% lower in plane and 29% lower across layers. Bending across layers is 53% lower (table above) [doc]. [Polymaker](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/technical-data-at-a-glance) lists 23.2 MPa for matte against 40.4 for basic [doc]. Use it for bins and covers. For hooks, clips and threaded parts use plain PLA or PETG, or double the cross-layer area.
- **Silk:** Polymaker lists 41.1 MPa in plane, equal to basic [doc]. Claims that it splits along layers are [opinion]. In a [ten-colour PLA test](https://www.cnckitchen.com/blog/how-the-color-of-pla-filament-influences-3d-printed-part-strength), silver had the weakest layers, at 31 MPa or half its flat strength, against 45 to 46 MPa for white and red [test].

## Not settled

- The 3x video behind R1.1, BASF's strain table, and filled PLA.
- Creep beyond about a week in _printed_ PLA, PETG, ABS or ASA at shelf-like stress.
- Measured shrinkage of _printed_ parts by material. The table gives moulding values only.
- Press-fit and magnet retention over months, and stress cracking of strained _printed_ clips by threadlocker or isopropyl.
