# A divided bin and a split drawer

> Fit a two-compartment 2 × 3 bin in a 275 × 142 mm drawer. I have 65 mm above the installed grid and a 200 mm square bed. Show the layout and check the empty height.

![Top, angled, front and side views of the divided bin on the grid](layout.png)

Six by three cells occupy 252 × 126 mm. Centre two identical 3 × 3 panels at the same depth. From the front left, their near-left corners sit at (11.5, 8) and (137.5, 8) mm. Butt their edges together and add spacers if needed. There are no integral joins. Use the leftmost two columns for the bin.

Run these [cqgridfinity](../docs/installation.md) commands from the checkout root. Make two copies of the panel and one bin.

```sh
out=workspace/scratch/example
mkdir -p "$out"
for ext in step stl; do
  .local/cq/bin/gridfinitybase 3 3 -o "$out/panel.$ext"
  .local/cq/bin/gridfinitybox 2 3 4 -wd 1 -o "$out/divided.$ext"
done
```

One 1.2 mm wall separates the front and rear compartments. The lip reaches 31.8 mm above the drawer floor. These feet nest into the open 4.75 mm grid, so the bin rises 27.05 mm above the grid. That leaves **37.95 mm** above the empty rim. A solid-bottom grid or different lip requires a fresh check. See [test results](../tests/scenarios/README.md).

## For a fitted tool

The [needle files](../workspace/projects/gridfinity/fileholder/PROJECT.md) show how to select an angle from the loaded height. The [caliper](../workspace/projects/gridfinity/caliperholder/PROJECT.md) uses selective support to keep weight off the tips. The [cutters](../workspace/projects/gridfinity/toolholders/PROJECT.md) show why a physical failure can change the model even when its static fit check passes.
