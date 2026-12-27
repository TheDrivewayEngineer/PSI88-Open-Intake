# R07 development and fitment notes

## Status: PLA cold fit only

R07 is a six-part modular prototype. Use the six matching STLs in the ZIP together, at 100% scale, in millimeters. Do not mix revisions. The package's `READ_ME.txt` contains the detailed design-specific checks.

- Inspect sliced first layers, overhangs, supports, and orientation before printing.
- Fit head modules with plenum removed. Check fuel rail, crossover, injector, tool and washer clearance against the physical engine before assembling the rest.
- Verify actual hardware, thread engagement, insert fit, seal length and compression against the assembly. Geometry checks do not certify fastener strength or seal performance.
- Confirm the ports and mounting interfaces against both heads and gaskets. Scan-derived profiles and printed parts have tolerances.
- Do not operate the engine, apply pressure, or expose PLA prototypes to operating temperatures.

## F01 flange cut profiles

Bank-specific DXF profiles are supplied for nominal 12.7 mm material. Independently verify all features on the engine before cutting. No machining, fastening or operational qualification is implied.

## Feedback

Report the exact revision, material, print orientation, printer, measurements and photos of any fit issue in the repository Issues tab. Avoid sharing proprietary third-party CAD or any personal information.

## History

- R07: first public prototype package, six cold-fit STLs and dimensional/clearance notes.
- F01: initial 12.7 mm head flange DXF profiles.
