# Data Quality & Preview Validation Report

**Product:** Global Logistics Performance & Supply Chain Benchmark Dataset  
**Release artifact:** 50-row public buyer preview  
**Prepared by:** IT Altitudes Inc.

## Scope

This report covers the four preview files supplied for this repository. It does **not** validate the 1,079-record full buyer dataset. Full-dataset totals described below are publisher-provided figures recorded in the supplied workbook overview; they were not recalculated from the public preview.

## File-level checks

| Format | File | Result | Validation details |
|---|---|---|---|
| CSV | `Global_Logistics_50_Row_Buyer_Preview.csv` | PASS | Read successfully; 50 rows × 29 fields. |
| JSON | `Global_Logistics_50_Row_Buyer_Preview.json` | PASS | Read successfully; 50 objects × 29 fields; ordered values and fields match CSV exactly. |
| Excel | `Global_Logistics_50_Row_Buyer_Preview.xlsx` | PASS | Rebuilt by GitHub Actions from the repository CSV; `50-Row Preview` sheet was read back and compared against all 50 × 29 CSV values. Workbook includes `Preview Overview`, `50-Row Preview`, `Data Dictionary`, and `License & Sources` sheets. |
| Parquet | `Global_Logistics_50_Row_Buyer_Preview.parquet` | PASS | Rebuilt from the repository CSV using `pyarrow`; read back with `pandas.read_parquet` and compared against all 50 × 29 source CSV values in the successful GitHub Actions build. |

## Preview structure checks

| Check | Result |
|---|---:|
| Preview rows | 50 |
| Columns | 29 |
| Unique countries / economies | 40 |
| Unique ISO3 codes | 40 |
| Duplicate complete rows | 0 |
| Duplicate Country + Edition_Year keys | 0 |
| Minimum overall LPI score in preview | 1.211669 |
| Maximum overall LPI score in preview | 4.300000 |
| Minimum overall rank in preview | 1 |
| Maximum overall rank in preview | 160 |
| Metadata match status | All 50 rows show `Matched to supplied Country metadata sheet`. |

## Edition-year sample counts

- 2007: 7 rows
- 2010: 7 rows
- 2012: 7 rows
- 2014: 7 rows
- 2016: 7 rows
- 2018: 7 rows
- 2023: 8 rows

These counts describe the curated 50-row sample only. They are not counts of all economies or the complete World Bank dataset.

## Missing values observed in preview

- `Percent_of_Highest_Performer`: 8 blank values
- `Overall_Rank_Lower_Bound`: 15 blank values
- `Overall_Rank_Upper_Bound` | 15 blank values
- `Overall_Score_Lower_Bound` | 15 blank values
- `Overall_Score_Upper_Bound` | 15 blank values

The supplied data dictionary states that confidence bounds are included where supplied. Missing bound or percentage fields are therefore reported as missing and have not been filled with estimates or zeros.

## Notes and limitations

- The preview has one row per sampled Country + Edition_Year pair; no duplicate keys were found.
- CSV and JSON were compared field-by-field after normalizing null values; they matched exactly.
- The Excel preview data sheet was compared against the CSV; field names, row order, and values matched.
- The original Parquet upload was signature-checked during staging, but the published repository Parquet artifact is regenerated from the CSV by GitHub Actions and passed a read-back value comparison.
- These checks assess file structure and consistency, not the underlying survey validity, country ranking methodology, or fitness for a particular business decision.
- The complete buyer kit was not supplied here, so its 1,079 master rows, 19,205 indicator rows, and associated documentation were not independently validated in this report.


## Published repository build verification

GitHub Actions workflow **Build preview workbook, Parquet and charts** completed successfully on 4 December 2026. The workflow regenerated the Excel workbook, Parquet file, and preview chart assets from the committed 50-row CSV. The second build run also completed round-trip checks for the generated Excel, Parquet, and JSON outputs against the CSV source.

Workflow run: https://github.com/ITAltitudesDataset/global-logistics-performance-dataset-preview/actions/runs/47278867854
