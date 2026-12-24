# Controller setup in 3D

Interactive view: https://j-mosco.github.io/controller-hardware-dev/

The page was generated on 24 December 2026 from the KiCad files in:

- [ExcessiveOverkill/controller-hardware-dev](https://github.com/ExcessiveOverkill/controller-hardware-dev/tree/2eaa63a) at commit `2eaa63a`, CERN-OHL-W v2 (see `license.md`)
- [ExcessiveOverkill/brake-module-hardware-dev](https://github.com/ExcessiveOverkill/brake-module-hardware-dev/tree/83cc5ce) at commit `83cc5ce`

The board geometry was converted to simplified 3D meshes and arranged into an assembly. Card order and cable paths are illustrative. The Z-Turn board model is MYiR's own CAD.

## Downloads

`downloads/` holds unmodified KiCad source files, gerbers and drill files exported from those commits with zone fills refreshed, and parts lists with LCSC prices looked up on 24 December 2026. The designs are by Excessive Overkill, licensed CERN-OHL-W v2.

`boards/` holds the viewer data: PCB layers as vector shapes and parts as 3D meshes, compressed.

`sch/` holds the schematics, one file per sheet. The Z-Turn schematic is MYiR's own.

## Source

`source/` holds the page's code. To rebuild `index.html`: `cd source && npm install && npm run build`. `nets.py`, `board-data.mjs` and `schematics.mjs` made the files in `boards/` and `sch/` from KiCad; they are included for reference.
