---
name: gridfinity
description: Plan Gridfinity drawers and create, adapt, inspect or revise bins, baseplates, cases and tool holders from existing models, dimensions or photos. Use when the project needs Gridfinity-compatible geometry, layout or fit.
---

# Gridfinity workshop

Follow the [general printing workflow](../3d-printing/SKILL.md) and open the [project directory](../../../workspace/README.md#gridfinity). Resolve workspace paths from this checkout. Keep each design with its reproduction narrative. Use an existing README or [project template](../../../templates/project.md). Read only the references needed.

## Choose the least work that fits

1. Establish what moves together, loaded height from a named reference surface, available footprint and retrieval direction. Check the actual printer bed. Ask for a measurement only when its uncertainty changes the result. Distinguish hard constraints from estimates.
2. [Discover](references/discovery.md) local and published parts before drawing a new one. An exact product match still needs a clearance check. Consider generic slots, adjustable or flexible inserts and case adapters.
3. [Plan](references/planning.md) arrangements for one or several drawers. Compare orientations and check motion in context.
4. Use [generation](references/generation.md) for regular parts and repeated dimensions, [capture](references/capture.md) for measured outlines, [adaptation](references/adaptation.md) for a near match, or [design](references/design.md) for selective supports, multiple states, ramps and positive stops. Combine modes where useful. A matching local file can skip generation.
5. [Validate](references/validation.md) the actual export. Use [slicing](../../../tools/README.md) when print preparation is requested or feasible. Recheck the changed feature on revisions. Report the weakest assumption and the highest demonstrated validation for each part.

Save useful intermediate dimensions, provenance, decisions, rebuild steps and results beside the files under workspace/projects/gridfinity. A short narrative is sufficient when another agent can repeat it. A one-off project does not need a universal template or a new dependency. Use workspace/scratch for disposable scripts and derived diagnostics. Keep original downloads separate. Do not run scripts from arbitrary model archives.

Present linked output and review views. Identify alternatives that violate a constraint. A watertight solid can still let a tool slide out. Do not describe physical fit as confirmed from a simulation. No printer or external upload actions without authorization.
