#!/usr/bin/env python3
"""Build the public 50-row LPI preview workbook, Parquet file and charts.

Every generated output is derived only from the committed preview CSV.
The publisher-described 1,079-row commercial dataset is not included here.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "Global_Logistics_50_Row_Buyer_Preview.csv"
XLSX = ROOT / "Global_Logistics_50_Row_Buyer_Preview.xlsx"
PARQUET = ROOT / "Global_Logistics_50_Row_Buyer_Preview.parquet"
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

df = pd.read_csv(CSV, dtype={
    "Country": "string", "ISO3_Code": "string",
    "ISO2_Code": "string", "World_Bank_2_Code": "string"
})
if df.shape != (50, 29):
    raise ValueError(f"Unexpected preview shape {df.shape}; expected 50 rows × 29 fields")
if df.duplicated().any():
    raise ValueError("Duplicate complete rows found")
if df.duplicated(["Country", "Edition_Year"]).any():
    raise ValueError("Duplicate Country + Edition_Year keys found")

definitions = {
    "Country": "Country or economy name.",
    "ISO3_Code": "Three-character ISO economy code.",
    "ISO2_Code": "Two-character ISO code from supplied country metadata.",
    "Region": "World Bank region label in supplied metadata.",
    "Income_Group": "World Bank income-group label in supplied metadata.",
    "Edition_Year": "Year of the historical LPI survey edition.",
    "Overall_LPI_Score": "Overall LPI score; 1 is low and 5 is high.",
    "Overall_LPI_Rank": "Overall LPI rank; lower numeric rank indicates stronger performance.",
    "Percent_of_Highest_Performer": "Overall score as a percentage of the highest performer in that edition, where supplied.",
    "Overall_Rank_Lower_Bound": "Lower confidence bound for overall rank, where supplied.",
    "Overall_Rank_Upper_Bound": "Upper confidence bound for overall rank, where supplied.",
    "Overall_Score_Lower_Bound": "Lower confidence bound for overall score, where supplied.",
    "Overall_Score_Upper_Bound": "Upper confidence bound for overall score, where supplied.",
    "Customs_Score": "Customs-clearance efficiency score (1–5).",
    "Customs_Rank": "Rank for customs; lower is better.",
    "Infrastructure_Score": "Trade- and transport-related infrastructure score (1–5).",
    "Infrastructure_Rank": "Rank for infrastructure; lower is better.",
    "International_Shipments_Score": "Ease of arranging competitively priced international shipments score (1–5).",
    "International_Shipments_Rank": "Rank for international shipments; lower is better.",
    "Logistics_Competence_Score": "Competence and quality of logistics services score (1–5).",
    "Logistics_Competence_Rank": "Rank for logistics competence; lower is better.",
    "Tracking_Tracing_Score": "Ability to track and trace consignments score (1–5).",
    "Tracking_Tracing_Rank": "Rank for tracking and tracing; lower is better.",
    "Timeliness_Score": "Frequency of shipments reaching consignees on schedule score (1–5).",
    "Timeliness_Rank": "Rank for timeliness; lower is better.",
    "Currency_Unit": "Currency name from supplied country metadata.",
    "Official_Long_Name": "Official long-form country or economy name from metadata.",
    "World_Bank_2_Code": "Two-character World Bank country/economy code.",
    "Metadata_Match_Status": "Indicates metadata match to supplied Country tab or supplement."
}
overview = pd.DataFrame([
    ("Product", "Global Logistics Performance & Supply Chain Benchmark Dataset"),
    ("Underlying source", "World Bank Logistics Performance Index (LPI), historical survey-based series"),
    ("Historical editions", "2007, 2010, 2012, 2014, 2016, 2018, 2023"),
    ("Public preview", "50 sample country-edition records; 29 fields; 40 unique country/economy labels"),
    ("Full-kit specification", "Publisher-provided workbook overview: 1,079 country-edition records, 170 economies, 7 editions, 19 indicator series"),
    ("Use limitation", "Historical country-level benchmark; not live shipment, carrier, route, port, or real-time cargo tracking data"),
    ("Source attribution", "The World Bank: Logistics Performance Index (LPI), historical survey-based dataset (2007–2023). Source: World Bank Data Catalog."),
    ("Source catalog", "https://datacatalog.worldbank.org/search/dataset/0038649/logistics-performance-index"),
    ("License reference", "CC BY 4.0, subject to the World Bank Dataset Terms and source-specific exceptions."),
    ("Publisher", "IT Altitudes Inc."),
    ("Product page", "https://italtitudes.gumroad.com/l/obpwpi"),
])
with pd.ExcelWriter(XLSX, engine="openpyxl") as writer:
    overview.to_excel(writer, index=False, header=["Field", "Details"], sheet_name="Preview Overview")
    df.to_excel(writer, index=False, sheet_name="50-Row Preview")
    pd.DataFrame(
        [(col, "Text" if df[col].dtype == "string" or df[col].dtype == "object" else str(df[col].dtype), definitions.get(col, "Field from supplied preview.")) for col in df.columns],
        columns=["Field", "Data Type", "Description"]
    ).to_excel(writer, index=False, sheet_name="Data Dictionary")
    pd.DataFrame([
        ("Source", "The World Bank: Logistics Performance Index (LPI), historical survey-based data (2007–2023)."),
        ("License", "CC BY 4.0, subject to World Bank Dataset Terms and third-party exceptions."),
        ("Required attribution", "The World Bank: Logistics Performance Index (LPI), historical survey-based dataset (2007–2023). Source: World Bank Data Catalog. Licensed under CC BY 4.0, subject to the World Bank Dataset Terms."),
        ("Publisher changes", "IT Altitudes Inc. extracted and reorganized source information, joined country metadata, prepared country-year and indicator-long structures, summaries, and a selected 50-row preview."),
        ("No endorsement", "The World Bank does not endorse this derived product."),
        ("Scope", "This public workbook contains only the 50-row preview."),
    ], columns=["Topic", "Notes"]).to_excel(writer, index=False, sheet_name="License & Sources")

# Style the workbook after it has been written.
wb = load_workbook(XLSX)
blue = "0759A8"
white = "FFFFFF"
thin_gray = Side(style="thin", color="B7C9D6")
for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    if ws.max_row > 1:
        ws.auto_filter.ref = ws.dimensions
    ws.row_dimensions[1].height = 32
    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor=blue)
        cell.font = Font(name="Aptos Display", size=12, bold=True, color=white)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(bottom=thin_gray)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(name="Aptos", size=10, color="111111")
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            cell.border = Border(bottom=thin_gray)
        ws.row_dimensions[row[0].row].height = 24
    for col_idx in range(1, ws.max_column + 1):
        sample_lengths = [
            len(str(ws.cell(r, col_idx).value or ""))
            for r in range(1, min(ws.max_row, 40) + 1)
        ]
        ws.column_dimensions[get_column_letter(col_idx)].width = min(
            max(max(sample_lengths, default=12) + 2, 14), 42
        )
wb.save(XLSX)

# Rebuild Parquet from the same validated preview CSV.
df.to_parquet(PARQUET, index=False, engine="pyarrow")

# Round-trip checks: generated machine-readable and spreadsheet formats must
# retain the same 50 rows and 29 fields as the source CSV.
parquet_back = pd.read_parquet(PARQUET, engine="pyarrow")
pd.testing.assert_frame_equal(
    df.reset_index(drop=True),
    parquet_back[df.columns].reset_index(drop=True),
    check_dtype=False, check_exact=False, rtol=1e-12, atol=1e-12
)

xlsx_back = pd.read_excel(
    XLSX, sheet_name="50-Row Preview",
    dtype={"Country": "string", "ISO3_Code": "string", "ISO2_Code": "string", "World_Bank_2_Code": "string"}
)
pd.testing.assert_frame_equal(
    df.reset_index(drop=True),
    xlsx_back[df.columns].reset_index(drop=True),
    check_dtype=False, check_exact=False, rtol=1e-10, atol=1e-10
)

json_back = pd.read_json(
    ROOT / "Global_Logistics_50_Row_Buyer_Preview.json",
    orient="records",
    dtype={"Country": "string", "ISO3_Code": "string", "ISO2_Code": "string", "World_Bank_2_Code": "string"}
)
pd.testing.assert_frame_equal(
    df.reset_index(drop=True),
    json_back[df.columns].reset_index(drop=True),
    check_dtype=False, check_exact=False, rtol=1e-12, atol=1e-12
)

# Preview-only charts; these are not complete population rankings.
edition_counts = df["Edition_Year"].value_counts().sort_index()
region_counts = df["Region"].fillna("Not supplied").value_counts().sort_values()
sample_2023 = df.loc[df["Edition_Year"].eq(2023)].sort_values("Overall_LPI_Score")

def save_chart(fig, stem):
    fig.savefig(ASSETS / f"{stem}.png", dpi=180, bbox_inches="tight")
    fig.savefig(ASSETS / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(edition_counts.index.astype(str), edition_counts.values)
ax.set_title("Historical LPI Edition Rows — 50-row Preview")
ax.set_xlabel("Edition year"); ax.set_ylabel("Preview rows")
ax.grid(axis="y", alpha=.25)
fig.text(.01, .01, "Selected sample only; not complete edition coverage.", fontsize=8)
fig.tight_layout(rect=(0, .04, 1, 1))
save_chart(fig, "preview_records_by_edition")

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(region_counts.index, region_counts.values)
ax.set_title("Region Mix — 50-row Preview")
ax.set_xlabel("Preview rows"); ax.set_ylabel("Region label")
ax.grid(axis="x", alpha=.25)
fig.tight_layout()
save_chart(fig, "preview_region_distribution")

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(sample_2023["Country"], sample_2023["Overall_LPI_Score"])
ax.set_xlim(0, 5)
ax.set_title("Overall LPI Score — Selected 2023 Preview Rows")
ax.set_xlabel("Overall LPI score (1 = low, 5 = high)"); ax.set_ylabel("Country / economy")
ax.grid(axis="x", alpha=.25)
fig.text(.01, .01, "Selected preview records only; not a complete 2023 ranking.", fontsize=8)
fig.tight_layout(rect=(0, .04, 1, 1))
save_chart(fig, "preview_2023_sample_scores")

print(f"Built {XLSX.name} and {PARQUET.name} from {len(df)} CSV preview rows.")
print("Built preview PNG and SVG charts in assets/.")
