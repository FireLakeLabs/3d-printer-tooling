# Joints and mechanisms

Read after the [design rules](design-rules.md) when a part has these features. Also adapted from [Rahix's article](https://blog.rahix.de/design-for-3d-printing/), with evidence in the [research](../../../../docs/research/design-for-printing/README.md). Nothing here has been printed on our machine unless it says so. The [measured fits](../../../../docs/measured-fits.md) list what has.

## Screws, nuts and inserts

Ask which hardware and tools are on hand first. Published M3 sizes vary widely, so print a coupon in the production material and wall count.

| Need | Use | M3 starting size |
| --- | --- | --- |
| Screw passes through | Clearance hole | 3.4 mm |
| A few assemblies | Screw driven straight into plastic | 2.6 mm pilot, tried beside 2.5 and 2.7 |
| A few assemblies, easier to start | Screw into three ribs in a slightly oversized hole (R5.4) | No reliable size found |
| A few assemblies, clean thread | Tapped hole (R5.3) | The tap's own drill size |
| Repeated assembly | Heat-set insert (R5.5) | The maker's hole size, up to 0.2 mm larger. About 1 mm deeper than the insert, with 2 mm of wall |
| Screw from the far side | Captured nut (R5.6) | Across flats plus 0.2 mm in total |

- Inserts mainly buy tightening torque and reuse, not pull-out strength.
- A nut in a pocket underneath held about twice as much as one in a side slot. Both far exceed what an organiser needs, so there choose by access.
- Lengthen the clamped stack, not only the screw (R5.2). Check blind depth, engagement and driver access. Spread the load with a washer on solid material. Use a metal sleeve where the clamp must last.
- Use a lock nut against vibration (R5.1). Loctite 243 is not normally recommended on plastics, because thermoplastics can stress-crack.

## Press fits

- A round hole works for small hardware once tested. For an untested small fit, a hexagonal or square hole in a wall thin enough to flex is more forgiving (R2.8).
- Crush ribs suit one assembly (R2.9). For a shaft of diameter D the article uses D − 0.2 mm across the rib tips and a D + 0.4 mm bore. Our 6.4 baseplate pockets have those dimensions, and they hold 6 × 2 mm magnets without glue.
- Grip fins suit repeated assembly (R2.10). They are thin, so use Arachne and inspect them.
- If a dimension must be exact, make it adjustable: a slot, opposed screws or a shim (R2.7).

## Clips and flexures

- Keep arms long and thin, taper them, and fillet the root (R4.2, R4.3, R4.5).
- Place the stop before the arm takes a permanent bend (R4.4). Leave the closed clip unstrained, with access to release it (R4.6).
- Test the real material over its expected cycles. Use a pin for a hinge that opens often. PLA living hinges lasted tens to a couple of hundred folds in the tests we found.

## Printed in place

Try 0.3 mm between faces sideways (R4.8) and two clear layers vertically, as separate parameters. Hold floating pieces with a break-away surface (R4.7). Untested here.

## Hardware enclosed during the print

- Prefer a pocket that stays open. Enclosed hardware cannot be replaced (R5.7).
- Print by layer, not by object. Seat the hardware fully below the next layer. Press-fit or glue magnets so the nozzle cannot lift them, and check polarity.
- Confirm the pause in the final G-code, after the last open layer and before the roof. Edits can remove it.

## Second material

- PLA and PETG release from each other easily. That helps as a support interface under a broad, flat face. It makes a poor joint, so interlock bodies of different materials.
- Interface settings are in the [Snapmaker note](../../../../docs/research/design-for-printing/notes/snapmaker-u1.md#second-material-as-support-interface). Never use a zero gap with the same material on both sides, since it fuses. Allow plate space for the prime tower.

## Other features

- **Bridges on bridges:** span the void with a slot, then a square, then the round hole (R3.6).
- **Zip ties:** print the channel so walls, not a bridge, run over the tie (R4.1).
- **Visible seams between parts:** leave an even gap with a lip behind it (R6.2).
