<p align="center">
  <img src="assets/global-logistics-performance-banner.svg" alt="IT Altitudes — Global Logistics Performance Dataset" width="100%" />
</p>

# Global Logistics Performance & Supply Chain Benchmark Dataset

**Historical World Bank Logistics Performance Index (LPI 1.0) | 2007–2023**  
**Prepared and curated by IT Altitudes Inc.**

A structured, country-level reference dataset for comparing historical national logistics performance across customs, infrastructure, international shipments, logistics competence, tracking and tracing, and timeliness.

<p align="center">
  <a href="https://italtitudes.gumroad.com/l/obpwpi"><strong>GET THE COMPLETE BUYER KIT</strong></a>
</p>

> **Important scope note:** This is historical survey-based country-level logistics benchmarking. It is not live shipment, carrier, port, route, or real-time cargo tracking data.

## At a glance

| Full buyer kit (publisher-provided specifications) | Public GitHub preview |
|---|---|
| **1,079** country-edition records | **50** sample records |
| **170** economies | **40** unique country/economy labels represented in this sample |
| **7** editions: 2007, 2010, 2012, 2014, 2016, 2018, 2023 | All 7 historical editions represented |
| **19** indicator series | **29** Master Dataset fields included |
| **19,205** non-null indicator values | CSV, JSON, Parquet and Excel preview files |

The full-kit figures and package contents above are transcribed from the supplied workbook's `Preview Overview` sheet. They have not been recalculated from the 50-row sample.

## What the dataset measures

The historical World Bank LPI describes country-level logistics performance through six dimensions:

1. **Customs** — efficiency of customs clearance.
2. **Infrastructure** — quality of trade- and transport-related infrastructure.
3. **International shipments** — ease of arranging competitively priced international shipments.
4. **Logistics competence** — competence and quality of logistics services.
5. **Tracking and tracing** — ability to track and trace consignments.
6. **Timeliness** — frequency with which shipments reach consignees on schedule.

Scores range from **1 (low) to 5 (high)**. Lower numerical ranks indicate stronger performance. The overall LPI score is constructed using principal component analysis (PCA) across the six component scores; it is not a simple arithmetic average.

## Preview downloads

The four uploaded 50-row preview formats are included below. They represent the same 50 country-edition rows.

| Format | File | Suggested use |
|---|---|---|
| Excel | [Download workbook](Global_Logistics_50_Row_Buyer_Preview.xlsx) | Spreadsheet review; includes Overview, 50-Row Preview, Data Dictionary and License & Sources sheets |
| CSV | [Download CSV](Global_Logistics_50_Row_Buyer_Preview.csv) | Python, R, SQL and ETL workflows |
| JSON | [Download JSON](Global_Logistics_50_Row_Buyer_Preview.json) | Application integration and structured data workflows |
| Parquet | [Download Parquet](Global_Logistics_50_Row_Buyer_Preview.parquet) | Columnar analytics and data pipelines |

## Visual preview

### Historical edition coverage in the 50-row sample

![Preview rows by edition](assets/preview_records_by_edition.svg)

### Region distribution in the 50-row sample

![Preview region distribution](assets/preview_region_distribution.svg)

### Selected 2023 sample scores

![Selected 2023 sample scores](assets/preview_2023_sample_scores.svg)

All three charts describe only the selected 50-row buyer preview. They are not complete World Bank rankings or full-population estimates.

## Included buyer-facing resources

- [Data Dictionary](DATA_DICTIONARY.md) — definitions for the 29 preview fields.
- [Data Quality Report](DATA_QUALITY_REPORT.md) — checks performed on the four preview files and their limitations.
- [Source & Methodology](SOURCE_AND_METHODOLOGY.md) — source attribution, historical scope and preparation notes.
- [License & Attribution](LICENSE.md) — CC BY 4.0 source attribution and publisher contribution notes.
- [Disclaimer](DISCLAIMER.md) — scope and use limitations.
- [Python Notebook](notebooks/Global_Logistics_LPI_Preview_Exploration.ipynb) — reproducible exploration of the preview.
- [Visual Generation Script](scripts/build_preview_outputs.py) — recreate preview charts.

## Full buyer kit contents

The supplied workbook overview describes the complete buyer-facing package as a 13-sheet workbook containing:

- Complete **1,079-row Master Dataset**;
- **19,205-row Indicator Long** table;
- 2023 rankings;
- 2018–2023 comparison;
- Regional and income-group benchmark summaries;
- Country metadata;
- Data dictionary, license, and quality documentation.

The public repository contains only the 50-row sample. The complete files are available via the product page:

**[Purchase the Global Logistics Performance & Supply Chain Benchmark Dataset](https://italtitudes.gumroad.com/l/obpwpi)**

## Who may find it useful

- Global trade and supply-chain researchers;
- Logistics and transport analysts;
- Market intelligence and consulting teams;
- Academic and policy research groups;
- Business intelligence and data engineering teams;
- Analysts comparing country-level customs, infrastructure and logistics-service dimensions.

These are illustrative research applications, not guarantees of suitability for a particular business decision.

## Source and attribution

**The World Bank: Logistics Performance Index (LPI), historical survey-based dataset (2007–2023).** Source: [World Bank Data Catalog](https://datacatalog.worldbank.org/search/dataset/0038649/logistics-performance-index). The catalog lists the dataset under **Creative Commons Attribution 4.0 International (CC BY 4.0)**, subject to the [World Bank Dataset Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets).

**Changes made by IT Altitudes Inc.:** extracted and reorganized source data, joined and supplemented country metadata as described in the source workbook, prepared country-year and indicator-long structures and benchmark summaries, and selected this 50-row preview.

The World Bank is not affiliated with, sponsored by, or endorsing this derivative product. Do not imply World Bank approval or endorsement. See [LICENSE.md](LICENSE.md) for details.

## Historical LPI 1.0 vs. LPI 2.0

This dataset covers the historical survey-based LPI editions through 2023. The World Bank now describes a redesigned LPI 2.0 framework using a different, more granular data approach. LPI 2.0 is not included in this preview and should not be merged with historical LPI 1.0 figures without explicit methodological treatment. The World Bank states that the historical survey-based series is not updated beyond the 2023 edition.

## Repository layout

```text
.
├── assets/
│   ├── global-logistics-performance-banner.webp
│   ├── preview_records_by_edition.png
│   ├── preview_region_distribution.png
│   └── preview_2023_sample_scores.png
├── notebooks/
│   └── Global_Logistics_LPI_Preview_Exploration.ipynb
├── scripts/
│   └── build_preview_outputs.py
├── Global_Logistics_50_Row_Buyer_Preview.csv
├── Global_Logistics_50_Row_Buyer_Preview.json
├── Global_Logistics_50_Row_Buyer_Preview.parquet
├── Global_Logistics_50_Row_Buyer_Preview.xlsx
├── DATA_DICTIONARY.md
├── DATA_QUALITY_REPORT.md
├── SOURCE_AND_METHODOLOGY.md
├── LICENSE.md
└── DISCLAIMER.md
```

## About IT Altitudes Inc.

IT Altitudes Inc. prepares structured reference datasets and supporting documentation for research, analytics, benchmarking, and data workflows.

**Product page:** https://italtitudes.gumroad.com/l/obpwpi  
**Support:** support@italtitudesdataset.zohodesk.in

---

*© 2026 IT Altitudes Inc. This is an independent derivative data product. Underlying World Bank source data remains subject to its CC BY 4.0 license and World Bank Dataset Terms.*
