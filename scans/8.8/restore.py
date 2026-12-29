"""Restore one or all PSI 8.8 scan exports. Python 3, standard library only."""
import argparse
import hashlib
import lzma
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/scans/8.8/"
SCANS = {
    "valley": ("88intakevalley.ply", 3, "304333a7dca5a462fc45e49340456a81ff5f9fa60acd305f2293fec0d3ed0951"),
    "rails": ("88 test w rails.ply", 4, "7fe74f672a3f2fbfb01cc7cfd69dfaa34d271ab319a878fcb45bf0cc24a6c865"),
    "lid": ("Holley lid.ply", 2, "ead536de3f1e64335e4037cfbdba41fbcdb360cc16b0e36829ef3f5dd597cbd3"),
    "intake": ("8.8 intake.stl", 17, "eaa7e7b434b3166e049fd7b6a908caf3d2c740fb71ce0fe976c2cff18e789143"),
}

def restore(key):
    name, count, expected = SCANS[key]
    dest = Path.cwd() / name
    if dest.exists():
        with dest.open('rb') as stream:
            h = hashlib.sha256()
            for block in iter(lambda: stream.read(1048576), b''):
                h.update(block)
        if h.hexdigest() != expected:
            raise SystemExit(f"Different file already exists at {dest}. Choose another output directory.")
        print("Already verified", name)
        return
    dec = lzma.LZMADecompressor(memlimit=128*1024*1024)
    digest = hashlib.sha256()
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
        path = Path(tmp) / name
        with path.open('wb') as output:
            for i in range(count):
                part = f"{key}.xz.{i:03d}"
                local = ROOT / part
                print(name, i+1, "of", count, flush=True)
                with (local.open('rb') if local.exists() else urllib.request.urlopen(URL+part, timeout=120)) as stream:
                    for block in iter(lambda: stream.read(262144), b''):
                        raw = dec.decompress(block)
                        digest.update(raw)
                        output.write(raw)
        if not dec.eof or dec.unused_data or digest.hexdigest() != expected:
            raise SystemExit(f"Integrity check failed for {name}")
        path.rename(dest)
    print("Verified", dest)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scan", choices=["all"] + list(SCANS), default="all", nargs="?")
    selection = parser.parse_args().scan
    for key in (SCANS if selection == "all" else [selection]):
        restore(key)
