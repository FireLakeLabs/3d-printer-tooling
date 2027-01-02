---
name: 3d-printing
description: Start or resume a 3D printing project, review CAD and mesh exports, prepare parts for an offline slice, or revise a design from print feedback. Use for individual parts and assemblies across the workshop.
---

# 3D printing projects

Read the [repository instructions](../../../AGENTS.md), local settings if present and [project directory](../../../workspace/README.md). Use the [Gridfinity skill](../gridfinity/SKILL.md) for organizers that use that interface. Apply the following steps as needed for the requested result.

## Establish the job

Identify the intended use, mating surfaces, units, critical dimensions and quantities. For assemblies determine how parts join, which faces need access, what moves and which hardware is supplied. For appearance pieces check scale, visible faces, color boundaries and finish. Ask for missing measurements when they change the choice of design or process.

## Choose and preserve the source

Look for an existing solution, including earlier revisions. Record the source, author and reuse terms for outside designs. Keep the original download intact. Avoid executing unknown scripts or macros. Identify which native document, exchange solid, mesh or slicer project contains the intended revision. Timestamps and filenames alone cannot establish this.

Prefer a direct edit, an upstream generator or a simple CAD operation when it meets the need. Keep project-specific code alongside the part when it materially helps reproduction. Use a fresh directory under workspace/scratch for experimental changes.

## Design the geometry

Read the [design rules](references/design-rules.md) before modelling a functional part, and the [joints page](references/design-rules-joints.md) when it has screws, press fits, clips, hinges or moving pieces. Settle the print orientation first, since strength, supports and hole shapes depend on it. Use the [fits measured here](../../../docs/measured-fits.md) ahead of the general numbers.

For a download or a generated part, use sections 3 to 6 as a review list before slicing. Undersides, thin features and bed-facing holes fail the same way whoever drew them.

## Verify the actual deliverable

- Inspect units, bounds, expected solid count, contact and clearance. Show views or sections that answer the fit question. Keep reference bodies, jigs and print parts distinct.
- Reopen the exported file. Check mesh integrity, print orientation, support access and the occupied bed area. For assemblies check insertion order and the clearance needed to install fasteners. Confirm quantities across [3MF plates](../../../docs/research/3mf-projects.md).
- Run the [underside check](../../../tools/README.md#underside-check) on the exported file, in its print orientation. The slicer does not reliably warn about steep undersides.
- When useful, run the [offline slice check](../../../tools/README.md). Report the printer, material, surface, plates checked, warnings and estimates. Never submit a print as part of a check.
- Report what was measured, assumed, digitally verified or physically tried. Suggest the smallest useful test for unresolved fit or finish.

## Leave the next revision easy to start

For a public project use workspace/projects/<name> or an existing collection. Keep a [short recipe](../../../templates/project.md), selected outputs and [print feedback](../../../templates/print-feedback.md) with it. Link the note from the directory. Copy any fit a print settled to the [measured fits](../../../docs/measured-fits.md). For a private project keep files and identifying details local. Return links to the relevant files and state the open questions.
