# PSI 8.8L Open Intake

**An open-source modular intake manifold development project by The Driveway Engineer.**

I'm developing a printable, modular intake manifold for the PSI 8.8L V8. This repository is the permanent home for the design files, fit checks, and development notes. Downloads are free; no payment or account is required.

**[🍺 Buy me a beer on Ko-fi](https://ko-fi.com/thedrivewayengineer)** — optional support helps fund materials, prototypes, and testing.

## 8.8L reference scans

[Preview and download the four full-resolution scans](scans/8.8/) of the intake valley, the valley with fuel rails, the intake manifold and the Holley lid. You can restore each scan separately. Use these meshes for reference and verify dimensions on your hardware.

## Download the current prototype

**R08 Interlock — PA12-CF20 fit prototype (December 2026)**

**Download all three print ZIPs** for the complete seven-piece intake. Each includes the same fit coupons and inspection notes. You only need one set of coupons.

- [Runner modules A1 and A2](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R08_A.zip)
- [Runner modules B1 and B2](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R08_B.zip)
- [Front and rear plenum halves and center spline](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R08_Plenum.zip)

[Assembly model (zipped GLB)](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R08_Assembly.zip) · [Assembly view](docs/R08/Assembly.png) · [Runner tongue](docs/R08/Tongue.png) · [Center spline](docs/R08/Center.png)

R08 uses a continuous oval tongue around each runner opening and a separate U-shaped spline between the plenum halves. The joints retain the bolts and allow room for adhesive. The removable lid keeps its own seal.

![R08 runner tongue and exploded center spline](docs/R08_Interlock_View.png)

1. Start with the small samples in `Fit_test`. Print one tongue, two grooves and one spline to check the nominal 0.30 mm clearance per side.
2. Print one of each of the seven STLs in `Print` at 100% scale in millimeters. Use the matching R08 parts together.
3. Dry-fit the entire assembly before bonding. Check the ports, mating faces and tool access. See `README.txt` and `Checks.txt` inside the ZIP for details. The separate GLB shows the parts assembled.

**R08 has been checked digitally only.** Physical fit, adhesive strength, heat resistance and sealing still need testing.

## Previous prototype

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

[R07 development and fitment notes](docs/FITMENT.md) · [File checksums](downloads/SHA256SUMS.txt) · [License](LICENSE)

## R07 assembly preview and airflow study

- [Download the R07 assembly model (.glb)](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/R07_Assembly.glb) — six intake prototype components in assembly position. A visual model, not parametric CAD.
- [Download OpenFOAM inputs and selected results (.zip)](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/PSI88_R07_OpenFOAM_Inputs_and_Results.zip) — geometry, mesh/solver setup scripts, results CSVs, and static plots. The larger archive of solved case fields and logs is not included in this public package.
- [Read the CFD summary and limitations](docs/CFD.md).

![R07 OpenFOAM comparative screening results](docs/R07_tests.png)

## Project status and safety

This is an experimental design. R07 is intended only for ambient-temperature, unpressurized physical mock-up. **Do not run an engine with these prototype parts or apply manifold pressure.** Material, seals, fasteners, heat, vibration, fuel compatibility, pressure resistance, and operational durability require validation before any functional use. CFD or dimensional fit checks alone do not establish operating safety.

The repository contains STL and DXF geometry. Editable CAD/source files and further validation documentation will be added as they become available and can be redistributed. Do not assume future revisions are interchangeable.

## Follow the build or support the project

- [🍺 Buy me a beer on Ko-fi](https://ko-fi.com/thedrivewayengineer)
- [The Driveway Engineer on YouTube](https://www.youtube.com/channel/UCOOxs8eWBHbih7Hxv-NmOQA)
- [The Driveway Engineer merch store](https://the-driveway-engineer-shop.fourthwall.com/)
- [Share test-fit feedback or report a problem](https://github.com/TheDrivewayEngineer/PSI88-Open-Intake/issues)

If you find the files useful, watching the videos, sharing your experience, buying merchandise, or leaving a voluntary tip helps keep development going. Financial support is optional and never a prerequisite for downloading the files.

## License

Copyright © 2026 The Driveway Engineer. Original project design materials in this repository are licensed under the **CERN Open Hardware Licence Version 2 — Strongly Reciprocal (CERN-OHL-S-2.0)**. See [LICENSE](LICENSE) for the terms. Third-party components, trademarks, and reference geometry are not being relicensed.

Source location: https://github.com/TheDrivewayEngineer/PSI88-Open-Intake
