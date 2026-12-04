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
| Excel | `Global_Logistics_50_Row_Buyer_Preview.xlsx` | PASS | Supplied workbook opens; `50-Row Preview` sheet has 50 rows × 29 columns and cell values match CSV. Workbook also includes `Preview Overview`, `Data Dictionary`, and `License & Sources` sheets. |
| Parquet | `Global_Logistics_50_Row_Buyer_Preview.parquet` | PARTIAL | File identified as Apache Parquet and both leading/trailing `PAR1` signatures are present. A Parquet reader engine was not available in the validation environment, so row/schema/value parity could not be independently checked. |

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
- Parquet container signatures were checked, but the data rows and schema were not parsed in this environment. Re-validate Parquet with `pyarrow` or another Parquet reader after download.
- These checks assess file structure and consistency, not the underlying survey validity, country ranking methodology, or fitness for a particular business decision.
- The complete buyer kit was not supplied here, so its 1,079 master rows, 19,205 indicator rows, and associated documentation were not independently validated in this report.
