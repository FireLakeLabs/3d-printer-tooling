# A spacer from three dimensions

Make one flat spacer with a 12 mm outside diameter, a 4.5 mm through-hole and a 3 mm thickness. This example uses FreeCAD alone for modeling and mesh export. The dimensions are illustrative. Check the printed bore against the actual mating part.

## Make the part

Start a fresh job from the checkout root.

```sh
mkdir -p workspace/scratch
job=$(mktemp -d "$PWD/workspace/scratch/spacer-XXXXXX")
```

Save the following as `spacer.py` in that directory. The cutter extends 1 mm past both faces. Reopening the STEP before meshing checks the exchange file.

```python
from pathlib import Path
import Part, MeshPart
from FreeCAD import Vector

folder = Path(__file__).parent
disk = Part.makeCylinder(6, 3)
bore = Part.makeCylinder(2.25, 5, Vector(0, 0, -1))
part = disk.cut(bore)
step = str(folder / "spacer.step")
part.exportStep(step)
solid = Part.read(step)
assert solid.isValid() and len(solid.Solids) == 1
print("STEP", solid.BoundBox, solid.Volume)
mesh = MeshPart.meshFromShape(Shape=solid, LinearDeflection=0.01,
                              AngularDeflection=0.1, Relative=False)
assert mesh.isSolid() and not mesh.hasNonManifolds() and not mesh.hasSelfIntersections()
mesh.write(str(folder / "spacer.stl"))
print("STL", mesh.CountFacets)
```

Run the script, then optionally [slice the mesh offline](../tools/README.md).

```sh
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$job/spacer.py"
python3 tools/slice-check.py "$job/spacer.stl"
```

## Check the result

The STEP reopened as one valid solid, 12 × 12 × 3 mm, volume 291.58 mm³. The STL had 1,008 facets and passed the mesh checks. The Snapmaker U1 estimated 0.33 g and 2m 25s in Generic PLA. Verify the build surface before any print. No physical hole measurement has been made.

To turn this into a project, keep the accepted dimensions, a short recipe and chosen files under workspace/projects, then add a link to the [directory](../workspace/README.md).
