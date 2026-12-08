# Data exports

These compressed UTF-8 CSV files were exported directly from the Hyper extracts inside the published workbook. They preserve the dashboard-ready tables, including repeated scope rows, helper fields and map vertices. They are not fresh downloads of the original statistical publications.

Do not sum every row: state/national copies, traffic categories, repeated map vertices and multiple periods can repeat an observation. Read the dates, units, scope and identifiers before aggregation. Empty CSV cells represent null values; they do not establish zero.

`data_dictionary.json` lists the exported tables, row counts, columns and Hyper types. `source-links.csv` indexes URLs found in source-related fields; it is not a current availability audit or a replacement for row-level source context. Source publications and map data retain their original rights and attribution.

Read a table with Python: `pandas.read_csv("data/annual.csv.gz")`. For a standard-library verification of all file hashes and row counts, run `python3 scripts/verify_release.py` from the repository root.
