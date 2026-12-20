# Generate

Run from the checkout root. Make output directories first. Example commands use the local Python environment in the installation notes.

```sh
mkdir -p workspace/scratch
.local/cq/bin/gridfinitybox 2 3 4 -wd 1 -o workspace/scratch/divided.step
.local/cq/bin/gridfinitybox 1 2 3 -n -o workspace/scratch/plain.stl
.local/cq/bin/gridfinitybase 2 3 -o workspace/scratch/panel.stl
```

For cqgridfinity 0.5.7 dimensions are in grid units, -wd and -ld count divider walls, -s on a box enables scoops, -l adds labels, -d fills a box, -n removes its lip, -m includes holes. Base flags differ. Confirm with --help. Choose STEP for further CAD and STL for a direct mesh. Run a short shell loop over a schedule of sizes for batches. Save the exact options and quantity. Measure output geometry because CLI summaries can report nominal pitch.

For a feature missing there, try the upstream [Extended configurator](https://docs.ostat.com/docs/openscad/gridfinity-extended/). Save its Customizer JSON and revision, or keep a concise command. Example for a default cup with the isolated release candidate:

```sh
.local/squashfs-root/AppRun --backend Manifold -o workspace/scratch/extended.stl .local/extended/gridfinity_basic_cup.scad
```

Inspect stderr for omitted features as well as errors. A default cup rendering says nothing about every script. For a graphical alternative use the public planner or the FreeCAD workbench.

In the 2 × 3 × 4 example, -wd 1 divides front from back. See the [worked layout](../../../../examples/gridfinity.md) for the height above the plate.
