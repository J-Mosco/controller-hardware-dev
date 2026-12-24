# Controller setup in 3D

Interactive view: https://j-mosco.github.io/controller-hardware-dev/

`index.html` is a self-contained page generated on 24 December 2026 from the KiCad files in:

- [ExcessiveOverkill/controller-hardware-dev](https://github.com/ExcessiveOverkill/controller-hardware-dev/tree/2eaa63a) at commit `2eaa63a`, CERN-OHL-W v2 (see `license.md`)
- [ExcessiveOverkill/brake-module-hardware-dev](https://github.com/ExcessiveOverkill/brake-module-hardware-dev/tree/83cc5ce) at commit `83cc5ce`

The board geometry was converted to simplified 3D meshes and arranged into an assembly. Card order and cable paths are illustrative. The Z-Turn board model is MYiR's own CAD.

## Downloads

`downloads/` holds unmodified KiCad source files, gerbers and drill files exported from those commits with zone fills refreshed, and parts lists with LCSC prices looked up on 24 December 2026. The designs are by Excessive Overkill, licensed CERN-OHL-W v2.

`boards/` holds the single-board viewer data: PCB layer images, component positions and 3D models made from the same files.
