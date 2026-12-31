# Neural Stack — Community Edition

**Modular, printable, freestanding equipment shelving**  
Created by **GaWDsSHoW** · v0.1.0 · experimental prototype

![Three empty modules stacked on the common base, rendered from the distributed CAD](docs/images/hero.png)

Neural Stack is a modular mechanical concept for organizing compact equipment such as mini computers, network devices and single-board computers. Each shelf is divided into printable halves, joined with removable bow-tie keys, and placed on standardized corner studs. The next module drops onto the same interface. No screws, metal rails or adhesive are needed for the printed assembly itself.

> **Prototype status — assemble unloaded.** Digital geometry checks passed; no physical fit, strength, fatigue, long-term creep, heat, equipment retention or tip-over test has been completed. This is not a load-rated equipment rack. Do not install powered or valuable equipment before appropriate real-world evaluation. Read [Safety and limitations](docs/SAFETY.md).

## Start here

1. Read the [illustrated assembly guide](docs/ASSEMBLY.md).
2. Print the [five fit-test pieces](stl/fit-test/), one of each, and check both joints.
3. Choose a [stock shelf height](#stock-modules) or generate your own from [the OpenSCAD source](cad/neural_stack.scad).
4. Print and assemble one empty module and then the base. Verify the next module seats evenly before considering any further expansion.

## Stock modules

All three heights use the same **280 × 244 mm** tray envelope and the same corner/stud pattern. The clear heights refer to the distance from one tray top to the underside of a tray immediately above it; the top open module has no upper tray. They are not guaranteed equipment-fit dimensions.

| Nominal vertical pitch | Clear height | Printed half envelope (X × Y × Z) |
|---:|---:|---:|
| 100 mm | 86 mm | 244 × 140 × 105.9 mm |
| 114 mm | 100 mm | 244 × 140 × 119.9 mm |
| 118 mm | 104 mm | 244 × 140 × 123.9 mm |

A module consists of one left half, one right half and three identical seam keys. The optional common base consists of four quadrants and four identical keys; it measures 300 × 300 mm when assembled. The base is not an anti-tip restraint. All values are nominal CAD dimensions.

## Customize

The included OpenSCAD model permits blank or recessed custom labels, alternate module heights within geometric export limits, and joint-clearance calibration. Keep the stock footprint, corner locations and all mating dimensions together as one interface family; never scale only one mating part. See [Customization](docs/CUSTOMIZATION.md).

![Optional generic engraved example, rendered from the example STL](docs/images/label-example.png)

## Repository layout

| Path | Contents |
|---|---|
| `cad/` | Editable OpenSCAD design and interference test |
| `stl/modules/` | Three blank module heights, left and right halves |
| `stl/base/` | Four base quadrants and common seam key |
| `stl/fit-test/` | Five test files |
| `stl/examples/` | Optional sample engraving (left half) |
| `docs/` | Assembly, printing, customization, safety, engineering validation and CAD renders |
| `scripts/` | Repeatable export, mesh checks, interference checks, optional Blender renders |
| `.github/` | Proposed CI checks and issue/PR templates |

## Rebuild and validate

Requires Python 3.9+ and OpenSCAD with its command-line executable on PATH. For the supplied engraved example, install the DejaVu Sans Bold font. From the repository root:

```sh
python3 scripts/export_stls.py --jobs 2
python3 scripts/validate_meshes.py
python3 scripts/check_interference.py
```

Windows users may use `py -3` in place of `python3` and supply `--openscad "C:\path\to\openscad.exe"` where needed. See [engineering validation](docs/VALIDATION.md) for scope, exact checked interfaces and known limitations. Optional pictures can be regenerated with Blender 4.3: `blender -b -t 4 -P scripts/render_guides.py`.

## Contribute

Report reproducible fit results, dimensional deviations, assembly observations and proposed improvements. Do not present a single successful print as a safety rating. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## License

Copyright 2026 **GaWDsSHoW**. The Community Edition is provided under the [CERN Open Hardware Licence v2 — Strongly Reciprocal](LICENSE) (SPDX: `CERN-OHL-S-2.0`). It allows use, modification and commercial distribution subject to its conditions; recipients of distributed products must have access to the applicable complete source. Retain notices and provide source when required. Read the full license; this paragraph is not a substitute for its terms.

See [NOTICE](NOTICE). No endorsement by CERN or any equipment or printer vendor is implied.
