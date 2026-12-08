# Release verification

Repository snapshot: 7 December 2026.

The TWBX and preview were downloaded from the published original dashboard selected by the author. The workbook was not rebuilt or modified for this repository. The original worksheet URL actions remain present. The author confirmed that source links work after allowing pop-ups for Tableau Public in Safari.

Checks performed for this release:
- Packaged workbook ZIP integrity and XML parsing.
- Export of the packaged Hyper tables, with recorded schemas and row counts.
- SHA-256 hashes for delivered files.
- Published dashboard preview downloaded and visually inspected.
- Original source-action counts retained.

Run `python3 scripts/verify_release.py` from the repository root. The check uses Python’s standard library and requires no Tableau installation. It verifies hashes, table headers and row counts; it does not rerun the research or certify every number, interaction or external source page.

The research/build scripts used in the original workspace are not represented here as a portable pipeline. Use the editable TWBX to explore and revise the dashboard. No new Desktop interaction test was performed during GitHub packaging.
