# Robot controller hardware

[![The controller boards in 3D. Click to open.](https://j-mosco.github.io/controller-hardware-dev/preview.png)](https://j-mosco.github.io/controller-hardware-dev/)

### 👉 [Open the 3D view](https://j-mosco.github.io/controller-hardware-dev/)

An open source robot controller made of small circuit boards that plug together. Each board has its own folder.

| | Board | What it does | Layout |
|---|---|---|---|
| <a href="boards/main-backplane"><img src="boards/main-backplane/preview.png" width="110" alt=""></a> | [Main backplane](boards/main-backplane) | Signal hub. Every other board connects through it. | Finished |
| <a href="boards/miyr-interface"><img src="boards/miyr-interface/preview.png" width="110" alt=""></a> | [MiYR interface](boards/miyr-interface) | Powers the controller and holds the Z-Turn computer. | Finished |
| <a href="boards/serial-card"><img src="boards/serial-card/preview.png" width="110" alt=""></a> | [Serial card](boards/serial-card) | Plug-in card with 8 encoder ports. | Finished |
| <a href="boards/16x-card"><img src="boards/16x-card/preview.png" width="110" alt=""></a> | [16x card](boards/16x-card) | Starting point for making your own plug-in card. | Finished |
| <a href="boards/stepper-card"><img src="boards/stepper-card/preview.png" width="110" alt=""></a> | [Stepper card](boards/stepper-card) | Plug-in card for 8 stepper motors. | Draft |
| <a href="boards/backplane-15mm"><img src="boards/backplane-15mm/preview.png" width="110" alt=""></a> | [Backplane, 15 mm](boards/backplane-15mm) | Holds one plug-in card. Narrow version. | Draft |
| <a href="boards/backplane-30mm"><img src="boards/backplane-30mm/preview.png" width="110" alt=""></a> | [Backplane, 30 mm](boards/backplane-30mm) | Holds one plug-in card. Wide version. | Draft |
| <a href="boards/jumper-16mm"><img src="boards/jumper-16mm/preview.png" width="110" alt=""></a> | [Jumper, 16 mm](boards/jumper-16mm) | Links one board to the next. | Draft |
| <a href="boards/jumper-up16"><img src="boards/jumper-up16/preview.png" width="110" alt=""></a> | [Jumper, up 16](boards/jumper-up16) | Links one board to the next and shifts the signals by 16. | Finished |

The brake / e-stop board has [its own repo](https://github.com/ExcessiveOverkill/brake-module-hardware-dev).

## Folders

- `boards/`: one folder per circuit board
- `shared/`: symbols, footprints and 3D models the boards use
- `docs/`: datasheets and Z-Turn manuals
- `archive/`: older boards, case and gerbers

Designed by [Excessive Overkill](https://github.com/ExcessiveOverkill/controller-hardware-dev). [License](license.md): CERN-OHL-W v2.
