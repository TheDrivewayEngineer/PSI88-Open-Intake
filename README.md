# PSI 8.8L Open Intake

**An open-source modular intake manifold development project by The Driveway Engineer.**

I'm developing a printable, modular intake manifold for the PSI 8.8L V8. This repository is the permanent home for the design files, fit checks, and development notes. Downloads are free; no payment or account is required.

**[🍺 Buy me a beer on Ko-fi](https://ko-fi.com/thedrivewayengineer)** — optional support helps fund materials, prototypes, and testing.

## Download the current prototype

**R07 — PLA cold-fit prototype (December 2026)**

[**Download the complete R07 printable package (.zip)**](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/PSI88_R07_H2D_ColdFit.zip)

The package includes six STL files (one of each), printing and dry-assembly notes, port geometry checks, and clearance notes. All dimensions are in millimeters. The parts were designed for cold-fit development on the Bambu Lab H2D.

![R07 runner port geometry](docs/R07_Ports.png)

### Head flange drawings

F01 — separate scan-derived 2D cut profiles for 12.7 mm (1/2 inch) material. These are development drawings, not released production parts. Confirm gasket coverage, port location, hole fit, and the actual cylinder heads before authorizing cutting.

| File | Download |
| --- | --- |
| Bank A flange | [DXF](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/flanges/PSI88_F01_A_12p7mm.dxf) |
| Bank B flange | [DXF](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/flanges/PSI88_F01_B_12p7mm.dxf) |

[Development and fitment notes](docs/FITMENT.md) · [File checksums](downloads/SHA256SUMS.txt) · [License](LICENSE)

## Assembly preview and airflow study

- [Download the R07 assembly model (.glb)](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R07_Assembly.glb) — six intake prototype components in assembly position. A visual model, not parametric CAD.
- [Download OpenFOAM inputs and selected results (.zip)](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/PSI88_R07_OpenFOAM_Inputs_and_Results.zip) — geometry, mesh/solver setup scripts, results CSVs, and static plots. The larger archive of solved case fields and logs is not included in this public package.
- [Read the CFD summary and limitations](docs/CFD.md).

![R07 OpenFOAM comparative screening results](docs/R07_tests.png)

## Project status and safety

This is an experimental design. R07 is intended only for ambient-temperature, unpressurized physical mock-up. **Do not run an engine with these prototype parts or apply manifold pressure.** Material, seals, fasteners, heat, vibration, fuel compatibility, pressure resistance, and operational durability require validation before any functional use. CFD or dimensional fit checks alone do not establish operating safety.

This first public release contains STL and DXF geometry; editable CAD/source files and further validation documentation will be added as they become available and can be redistributed. Do not assume future revisions are interchangeable.

## Follow the build or support the project

- [🍺 Buy me a beer on Ko-fi](https://ko-fi.com/thedrivewayengineer)
- [The Driveway Engineer on YouTube](https://www.youtube.com/channel/UCOOxs8eWBHbih7Hxv-NmOQA)
- [The Driveway Engineer merch store](https://the-driveway-engineer-shop.fourthwall.com/)
- [Share test-fit feedback or report a problem](https://github.com/TheDrivewayEngineer/PSI88-Open-Intake/issues)

If you find the files useful, watching the videos, sharing your experience, buying merchandise, or leaving a voluntary tip helps keep development going. Financial support is optional and never a prerequisite for downloading the files.

## License

Copyright © 2026 The Driveway Engineer. Original project design materials in this repository are licensed under the **CERN Open Hardware Licence Version 2 — Strongly Reciprocal (CERN-OHL-S-2.0)**. See [LICENSE](LICENSE) for the terms. Third-party components, trademarks, and reference geometry are not being relicensed.

Source location: https://github.com/TheDrivewayEngineer/PSI88-Open-Intake
