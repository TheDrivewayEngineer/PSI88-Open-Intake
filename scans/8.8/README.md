# PSI 8.8L reference scans

These are full-resolution scan exports from The Driveway Engineer's 8.8 intake build. Each row is a separate capture. The geometry includes gaps, stray surfaces and surrounding objects. Align the scans to your own datums and verify dimensions against physical parts before making a flange or checking clearance.

| Scan | Restored file | Triangles | Download | Restored |
| --- | --- | ---: | ---: | ---: |
| Intake valley and head faces | `88intakevalley.ply` | 3,975,013 | 28 MB | 151 MB |
| Valley with fuel rails and crossover | `88 test w rails.ply` | 4,639,936 | 42 MB | 178 MB |
| Intake manifold | `8.8 intake.stl` | 7,425,714 | 184 MB | 371 MB |
| Holley lid | `Holley lid.ply` | 2,498,185 | 22 MB | 93 MB |

![Three views per scan, from top to bottom, Holley lid, valley, valley with rails, intake manifold](preview.png)

## Download a scan

Save [restore.py](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/scans/8.8/restore.py) in an empty folder. Open a terminal in that folder. With Python 3 installed, run one of these commands. On Windows you can use `py` in place of `python3`.

```sh
python3 restore.py valley
python3 restore.py rails
python3 restore.py intake
python3 restore.py lid
python3 restore.py all
```

The script uses only the Python standard library. It reads the numbered XZ parts beside the script when available and fetches any missing parts from this repository. It verifies the SHA-256 of each restored file before saving it in the current directory. Allow 1 GB of free space for all four exports, plus room for the repository if you cloned it.

## Manual extraction

Download every numbered part for the desired scan. Join the parts in numeric order starting at 000 and decompress the resulting XZ stream. For example, on Linux with xz installed, run this in a new directory containing the valley parts.

```sh
cat valley.xz.??? | xz -dc > 88intakevalley.ply
```

The PLY files are ASCII triangle meshes. The STL is binary. The reconstructed files preserve the original export coordinates and resolution. Treat millimeters as the working units and check scale after import. The Holley lid is an accessory reference. No common alignment between files is implied.

[Return to the intake project](../../README.md)
