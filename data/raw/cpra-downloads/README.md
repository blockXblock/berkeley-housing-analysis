# Berkeley CPRA Building Permit fulfillment files

This directory contains the two XLSX files Berkeley released to satisfy two California Public Records Act (CPRA) requests for the city's internal "BP Annual Permit Report" extract. Together they cover Berkeley building permit activity finaled from 2018 through 2025.

## Files

| file | size | rows | fulfillment date | fulfillment channel |
|---|---|---|---|---|
| `BP_Annual Permit Report-2018-2022.xlsx` | 3.5 MB | 18,053 data rows | 2026-05-20 | NextRequest 26-1368 |
| `BP_Annual Permit Report-2023-2025.xlsx` | 2.7 MB | 14,149 data rows | ~2026-04-20 (earlier fulfillment) | (see `notes/cpra_source_inventory_2026-05-22.md`) |

**Joint coverage:** 32,202 total rows; **30,764 unique PermitNumbers**; **1,430 overlapping permits** (permits with Finaled events in both windows, typically issued in one window and finaled in another).

## File-naming note

Berkeley's original fulfillments were both named `BP_Annual Permit Report.xlsx`. The date-range suffixes (`-2018-2022`, `-2023-2025`) were added locally to disambiguate. If you need to verify against the original source, the Google Drive copy at `~/Library/CloudStorage/GoogleDrive-[redacted-email]/My Drive/Corridors/BP-downloads/` carries the canonical (suffixed) name.

## Schema (identical across both files)

Both XLSXs share the same workbook shape:

- Single sheet: `'BP_Annual Permit Report'`
- 6 banner rows + 1 blank + **header row at row 8**; data rows begin at row 9
- 26 columns total

### Columns

| col | header | type | notes |
|---|---|---|---|
| 0 | `PermitNumber` | str | primary key (some duplicates for -REV rows) |
| 1 | `Submittal Date` | datetime | extends back to ~2003-2004 in both files |
| 2 | `Issuance Status` | str | single value: `Issued` |
| 3 | _(spacer)_ | — | |
| 4 | `Issuance Date` | str (MM/DD/YYYY) | stored as text |
| 5 | `Finaled Status` | str | single value: `Finaled` |
| 6 | `Finaled Date` | datetime | **the column the file is scoped by** |
| 7 | `Completed` | str | mostly blank |
| 8 | `Completed Date` | str/datetime | very sparse |
| 9 | `Parcel Number` | str | APN, format `055 183700100` (matches v2 APN format) |
| 10 | `StreetNumber` | int | |
| 11 | `StreetName` | str | |
| 12 | _(spacer)_ | — | |
| 13 | `StreetType` | str | St, Ave, Rd, Way, ... |
| 14 | `JobValuation` | str (numeric) | |
| 15 | `WorkDescription` | str | rich description; matches the description text the CO derivation rule operates on |
| 16 | _(spacer)_ | — | |
| 17 | `ADU` | str | "Yes" / "No" / "No data available" |
| 18 | `Detached` | str | "Yes" / "No" (sparse) |
| 19 | `Work Type` | str | 6 values: Alteration, Addition/Alteration, New, Addition, Demolition, Sign |
| 20 | `OccType` | str | granular occupancy type (R-3, R-2, B, U, A-2, etc.) |
| 21 | `SubType` | str | 2 values: Residential, Mixed Use |
| 22 | `NumberUnits` | str (numeric) | |
| 23 | `UnitsAdded` | str (numeric) | |
| 24 | `UnitsRemoved` | str (numeric) | |
| 25 | `CO Required` | str | "Yes" / blank |

## Critical detail — date scoping

**These files are scoped by `Finaled Date`, NOT by `Submittal Date`.**

The 2018-2022 file's title banner reads `For Post Date: 1/1/2018 to 12/...`. The `Finaled Date` column ranges 2018-01-02 → 2022-12-30 in that file, and 2023-01-03 → 2025-12-31 in the other file. The `Submittal Date` column extends back to 2003 (2018-22 file) or 2004 (2023-25 file) — meaning a permit filed in 2014 that finaled in 2025 appears in the 2023-2025 file, not in 2018-2022.

**Implication:** the prior assumption that pre-2018 BP filings were "out of window" was wrong. They are captured here if they finaled later. The 2026-05-25 ingest-gap diagnostic (see `notes/` from that date) initially classified 3 missing-from-v2 cases as "missed by scrape window"; all 3 are actually present in these CPRA files.

## Distribution highlights (joint across both files)

- **Work Type "New" = 1,773 permits** (873 in 2023-25 + 900 in 2018-22) — these are the housing-pipeline-relevant new-construction permits
- **Alteration dominates** (~26K of ~32K rows) — most permits are tenant improvement / remodel
- **OccType:** R-3 (1-2 unit dwellings, often ADUs) ~25,500; R-2 (3+ unit multifamily) ~4,800
- **SubType:** Residential ~31,600; Mixed Use ~545

## Why these files matter

These XLSXs are the **authoritative source of Berkeley building permit history** for the housing pipeline. Compared to the existing `databases/berkeley_housing_v2.db.permits` table:

1. **Coverage is far broader** — 30,764 unique permits vs. v2's 244. v2 was scoped to project-linked permits matching specific addresses; CPRA delivers Berkeley's full permit registry over the 8-year window.

2. **Schema is richer** — CPRA includes `ADU`, `Work Type`, granular `OccType`, `SubType`, `NumberUnits`, `UnitsAdded`, `UnitsRemoved`, `CO Required`. v2 lacks all of these directly.

3. **Date completeness is better** — `Submittal Date` is universally populated (vs. v2 where most B-permits have NULL `filed_date`).

4. **Classification is correct** — CPRA's `Work Type='New'` correctly identifies new-construction permits that v2 occasionally misclassifies as `'Demolition Permit'` (per the 2026-05-25 audit, ~28% of v2's Demolition Permit rows are mislabeled).

5. **All 8 currently-verified rule-test permits are present** — the 2026-05-25 inventory presence check found 9/9 verified permits in CPRA (the 9th, 1698 University B2014-05752 from 2014, surfaces in 2023-2025 because the file is finaled-date-scoped).

These files are the planned foundation for the D5 (CPRA-first) APR generation workstream. They **supersede `v2.permits` as the authoritative source for housing pipeline analysis**, with v2 continuing to serve as the project-level normalization layer (one project ↔ many permits).

## Verification cross-references

- Schema probe transcript: chat session 2026-05-26
- Prior CPRA source inventory: `notes/cpra_source_inventory_2026-05-22.md`
- 2018-2025 ingest-gap diagnostic: `notes/2026-05-25_apr_workflow_audit.md` (if present) + this session's chat
- CO derivation rule that these files will feed: `notes/2026-05-25_co_derivation_rule_v2.md`

## What this directory is NOT

- Not a database — these are source files. Any database ingest goes elsewhere (planned: a CPRA-sourced table in v2 or a fresh v3 schema for the D5 work).
- Not redacted or summarized — full row-level data as Berkeley released it.
- Not authoritative on Certificate of Occupancy — CPRA reports `Finaled Date`, which is not the same as a Certificate of Occupancy date (Berkeley does not issue traditional COs; see `notes/2026-05-24_apr_workflow_audit.md` §4 for the CO derivation rule that bridges this gap).

## 2026-07-07 production — NextRequest **26-1971** (BP refresh; retrieved 2026-09-21, 11 weeks late)

Request filed 2026-07-03 (the 07-03 note mis-cited it as #26-1972). Granted 2026-07-07 with THREE files;
**all three now retrieved** (the third on 2026-09-22 — it had failed in the browser, but the file was never broken:
the per-document `/download` endpoint served it normally with a signed-in session, 3.63 MB. Document ids 66458673/4/5). **A self-contradiction to watch:** rows with `Finaled Status='Finaled'` but NO Finaled Date grew from **706 to 985**
in the 2023-25 window between the two productions — all 278 newly-"finaled" permits arrived without a date. Do not
treat `Finaled Status` as a completion signal on its own.

**Same 23-column schema; NO status column** — the request's "current permit status (issued,
finaled, expired, cancelled)" item was not honoured (still `Issued`-only) → the all-status ask stays open.

| local file | City name | banner | rows | unique permits | notes |
|---|---|---|---|---|---|
| `BP_Annual Permit Report-2025-2026-07-07.xlsx` | `(2).xlsx` | For Post Date **1/1/2025 to 7/7/2026** | 8,039 | 8,035 | **THE NEW WINDOW.** 2,133 permits in no prior production; 2,097 issued in 2026, 1,946 finaled in 2026. Issuance through 2026-07-07, finaled through 2026-07-06. Overlaps 2025 with the 2023-25 file (deliberate — a status refresh). |
| `BP_Annual Permit Report-2023-2025_rerun-2026-07-07.xlsx` | `(1).xlsx` | For Post Date 1/1/2023 to 12/31/2025 | 14,151 | 14,145 | A **re-run of the 2023-25 report as of 2026-07-07**: +2 REV rows and **278 permits gained `Finaled Status='Finaled'`** vs the ~2026-04-20 production. **Dates did NOT move**: 0 real Finaled-Date changes, 1 Issuance-Date change (an earlier note here said 167 — that was a `NaT != NaT` string-comparison artifact, corrected 2026-09-22 by normalising both sides to dates before comparing). |
| `BP_Annual Permit Report-2018-2022_rerun-2026-07-07.xlsx` | `BP_Annual Permit Report.xlsx` | For Post Date 1/1/2018 to 12/31/2022 | 18,053 | — | **Retrieved 2026-09-22.** The 2018-22 re-run. Identical permit set to the 2026-05-20 production; **0 real date changes**, 6 rows gained Finaled Status. As expected for a closed window — kept for completeness, carries nothing new. |

Neither file has been ingested into v2/v4 (as of 2026-09-21). The 2025-2026 file closes the 2026 gap to July 7;
the Accela date-range census (`data/raw/accela/date_range/`) covers filings July 8 → today.
`2026 Master Permits Log.xlsx` in this dir = the #26-1972 Planning production (also in `scratch/2026-08-09/`).

## Requests outstanding

| request | filed | asks for | status |
|---|---|---|---|
| NextRequest #26-3442 | 2026-11-02 | BP Annual Permit Report, 2026-01-01 to fulfillment, + status, finaled date, CO date, applicant/contractor, fees (`notes/2026-10-30_cpra_bp_refresh_jul_to_date.md`) | open |
| NextRequest #26-3443 | 2026-11-02 | any recurring BP issuance/completion export or policy (incl. the APR's source data), and its latest instance | open |
| Alameda County NextRequest #26-1199 (Assessor) | 2026-11-02 | current secured roll for Berkeley with owner names, mailing, values, exemptions, TRA, last document/ownership change (`notes/2026-11-02_cpra_alameda_assessor_secured_roll.md`) | closed 2026-11-03: roll for sale, $20/yr on CD/USB by mailed check |
