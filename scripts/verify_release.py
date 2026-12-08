from pathlib import Path
import csv, gzip, hashlib, json, zipfile
import xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "docs/evidence/files.json").read_text())
for name, expected in manifest.items():
    path = ROOT / name
    assert path.is_file(), name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
release = json.loads((ROOT / "docs/evidence/release.json").read_text())
with zipfile.ZipFile(ROOT / release["workbook"]) as package:
    assert package.testzip() is None
    ET.fromstring(package.read(next(n for n in package.namelist() if n.endswith(".twb"))))
for table in release["datasets"]:
    with gzip.open(ROOT / table["file"], "rt", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        assert next(reader) == [c["name"] for c in table["columns"]]
        assert sum(1 for _ in reader) == table["rows"], table["file"]
print(f"Verified {len(manifest)} files and {len(release['datasets'])} exported tables.")
print("These checks verify package integrity and export counts, not statistical correctness or Tableau interactions.")
