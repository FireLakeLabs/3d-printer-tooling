# Local setup

Commands below describe the tested Linux workstation. Run from the checkout root. Existing installations can stay in place. Record paths and overrides in SETTINGS.local.md. See the [tool choices](toolchain.md) before installing optional components.

## General CAD and mesh export

The [spacer example](../examples/spacer.md) uses FreeCAD 26.3.0 installed as the org.freecad.FreeCAD Flatpak. It runs the bundled Python interpreter through FreeCADCmd. The graphical application can also open native documents and exchange solids. The Gridfinity add-ons below are optional.

## Offline slicing

The [slice check](../tools/README.md) uses Python 3 and Snapmaker Orca 2.4.2 Flatpak io.github.Snapmaker.Snapmaker_Orca with its bundled Snapmaker U1 profiles. OrcaSlicer 2.5.4 was available for manual review. Select the actual bed and material in the application before printing.

## Standard Gridfinity parts

With uv installed, create an isolated environment for [cq-gridfinity](https://github.com/michaelgale/cq-gridfinity). Tested with Python 3.14, CadQuery 2.8.0 and cqkit 0.5.8.

```sh
mkdir -p .local workspace/scratch
uv venv --python 3.14 .local/cq
uv pip install --python .local/cq/bin/python cqgridfinity==0.5.7 cadquery==2.8.0 cqkit==0.5.8
.local/cq/bin/gridfinitybox --help
.local/cq/bin/gridfinitybase --help
```

Try the [bin and two panels](../examples/gridfinity.md). The environment lives inside the ignored .local folder. Run setup once. Use its existing executables on later jobs.

## Gridfinity Workbench

Install [Gridfinity Workbench](https://github.com/Stu142/FreeCAD-Gridfinity-Workbench) with the Addon Manager or put the tagged v0.12.4 package in the user's Mod/Gridfinity directory with package.xml at its root. Locate the application data directory via App.getUserAppDataDir() in FreeCAD. Restart an already open GUI after installation.

Save the [feature example](../.agents/skills/gridfinity/references/design.md) as workspace/scratch/bin.py and run it with the bundled interpreter.

```sh
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$PWD/workspace/scratch/bin.py"
```

The existing holder scripts use FreeCAD Part and MeshPart. Their view scripts use NumPy, Pillow and Matplotlib inside FreeCAD. A running GUI or FreeCAD MCP connection is optional.

## Photo tracing

[Tracefinity](https://github.com/tracefinity/tracefinity) 0.12.0 ran in rootless Podman with local ISNet. Allow time for the first download of model weights. The following setup **allows any user or process on this computer to access the service without a password**. Use it only on a trusted machine. Keep the published port on loopback. Use upstream authentication for shared deployments.

```sh
mkdir -p .local/capture
image=ghcr.io/tracefinity/tracefinity@sha256:88e6afbebb6ba515b5e0d81f0e41c26acfe5ca4e34dfdca606e43983f970f2c3
podman run -d --name gridfinity-trace -e AUTH_MODE=open -e TRACERS=isnet \
  -p 127.0.0.1:13042:3000 -v "$PWD/.local/capture:/app/storage:Z" "$image"
podman port gridfinity-trace
curl -fsS http://127.0.0.1:13042/api/version
```

Open [the local editor](http://127.0.0.1:13042) after startup. Use podman stop gridfinity-trace and podman start gridfinity-trace for later sessions. Data stays in .local/capture. Move important results into the project. The [capture instructions](../.agents/skills/gridfinity/references/capture.md) include the local API, which may change between versions.

## Gridfinity Extended

The older 2021.01 OpenSCAD Flatpak did not cover the Extended workflow. The [2026.11-RC1 release](https://github.com/openscad/openscad/releases/tag/openscad-2026.11-RC1) worked separately. Verify the Linux x86_64 AppImage against its published digest, save as .local/OpenSCAD.AppImage and extract it there.

```sh
(cd .local && chmod +x OpenSCAD.AppImage && ./OpenSCAD.AppImage --appimage-extract)
git clone https://github.com/ostat/gridfinity_extended_openscad.git .local/extended
git -C .local/extended checkout 94d5a3e2d39e0b90894c042a255fc487cfcc9197
```

Use the [Manifold command](../.agents/skills/gridfinity/references/generation.md) for the default cup. Other features may need a different build.

## Optional Gridfinity planning

For optional online planning, configure an HTTP MCP connection named gridfinity to https://gridfinitylayouttool.com/api/mcp using your agent's server settings. [Planner instructions](../.agents/skills/gridfinity/references/planning.md) also cover local calculations. Only send information suitable for that public service.