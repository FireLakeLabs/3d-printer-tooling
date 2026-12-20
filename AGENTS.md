# Working in this repository

For 3D printing tasks use the [general skill](.agents/skills/3d-printing/SKILL.md). For Gridfinity jobs also use the [Gridfinity skill](.agents/skills/gridfinity/SKILL.md). Keep drawer constraints, grid dimensions and organizer preferences specific to those jobs.

Read SETTINGS.local.md if present. Find the project in the [directory](workspace/README.md), then read its PROJECT.md or README and recent print feedback. Prefer the current request, project instructions and measurements, local preferences, then repository defaults. A missing settings file is fine.

- Work from this checkout. Keep sources, measurements, selected exports, review views and a short reproduction narrative together. Update the directory when adding, moving or retiring a public project, or when a recorded limitation changes.
- Treat workspace/ as public. Use workspace/scratch/ for experiments, private/ for sensitive files and workspace/library/downloads/ for external downloads while rights are unresolved. Inspect staged paths and embedded metadata before publishing. Never stage local settings, credentials, caches or raw machine output.
- Prefer established tools. Keep one-off builders beside the part, reusable utilities in tools/, topic research under docs/research/ and additional skills under .agents/skills/. Connect new skills to the relevant task here. Run changed helpers on representative inputs.
- Separate digital checks from physical print results. Stop at review unless the user explicitly authorizes printer submission or an external upload.
