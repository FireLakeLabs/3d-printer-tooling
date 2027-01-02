# Design in FreeCAD

Start with a workbench blank, base or simple bin when useful. Use a temporary Python file and FreeCADCmd. With the workbench installed this creates a native feature:

```python
import FreeCAD as App
from freecad.gridfinity_workbench import features
doc = App.newDocument()
part = doc.addObject("Part::FeaturePython", "Cup")
features.SimpleStorageBin(part)
part.xGridUnits, part.yGridUnits, part.HeightUnits = 3, 2, 4
doc.recompute()
assert part.Shape.isValid() and len(part.Shape.Solids) == 1
print(part.Shape.BoundBox)
```

Use features.BinBlank or features.BinBase for custom work. Measure the returned bounding box before aligning a sketch or solid. The workbench can build below Z zero. Orient the finished part by its actual contact surface. Use doc.saveAs with a fresh absolute FCStd path, and export selected solids only. A saved solid with a coherent reproduction note is sufficient. Prefer editable features where further changes are likely.

Apply the general [design rules](../../3d-printing/references/design-rules.md) to holes, edges, clips and supports. Keep the standard Gridfinity base, lip and wall dimensions where they differ.

For a slanted tool, draw separate side profiles for the ramp, stop and tool. Measure wall height perpendicular to the ramp. Let dividers brace a thin stop. Set rear support independently of tilt to balance base connection and grip. Support the sturdy surfaces and leave relief under measuring faces and moving controls. Test every state individually. Keep the reference solids distinct from manufacturing geometry. A 3MF containing the whole document can accidentally print the tools.

The [tool holders](../../../../workspace/projects/gridfinity/toolholders/PROJECT.md) include working FreeCAD mesh exports and review rendering. Copy scripts to scratch before adapting. Their geometry and camera bounds are specific to those parts. Inspect stdout for exceptions even after a zero exit.
