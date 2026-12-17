# Berkeley Housing Pipeline — PROGRESS (current state)

**Purpose:** The live current-state snapshot. Read this first (after `CLAUDE.md`) at session start. Updated at the end of every gated step (see *State-update discipline* in `CLAUDE.md`). This file is canonical; auto-loaded memory is a hint, not ground truth — verify against the DB / `git log`.


---

## 2026-12-16 — M2 synced to the M1's Dec 3–8 work; usage tracking for the public database
- **Found:** this Mac (M2) had been copied before the M1's Dec 3–8 work: local dev 23 behind origin/dev, live v4 still
  b93c51c1. **Synced (John: "You do it"):** my 2 commits rebased onto origin/dev (backup branch
  `backup/dev-pre-sync-2026-12-16`; pre-sync local edits saved to `scratch/2026-12-16_sync/local_tracked_changes.patch`,
  27 untracked copies of files upstream had committed moved to `scratch/2026-12-16_sync/untracked_backup/`). John ran the
  v4 swap: live = **c92ccaf6157f72a0** from `scratch/2026-12-02_rebuild/chain2`, r--r--r--, integrity ok; b93c51c1 kept
  as `databases/keep_snapshot_2026-12-03_pre-accela-refresh.db` (same name as on the M1). **Verified:**
  gen_datasette_dbs from c92ccaf6 reproduces the deployed `docs/data/berkeley_housing_public.db` byte for byte.
  **Before erasing the M1:** check it has nothing else outside git since Dec 3 (other DBs, scratch, T7 work).
- **Usage of the public database:** weekly launchd job `com.berkeleybuild.github-traffic` (Mon 09:00) runs
  `scripts/github_traffic_snapshot.py` (GitHub's 14-day views/clones -> `data/audit/github_traffic/`) and
  `scripts/cloudflare_db_downloads.py` (berkeleybuild.com/data/*.db requests, one query per UTC day, no IPs ->
  `data/audit/cloudflare_db_downloads/`). gh needs the `repo` scope; Cloudflare uses wrangler's login (the
  `.env.cloudflare` token has expired). First numbers: GitHub 286 clones / 115 unique in 14 days; ~6 outside fetches of
  the .db in 31 days, incl. an OpenAI "AI Assistant" fetch on 11-22. Site-wide (31 d): ~5,900 IPs, ≥72% bots,
  ~844 probable people.
- **Next:** reporters page on the new Datasette Lite (pin `ref`, map + charts plugins, metadata). dbshare.town listing
  is John's call (his Bluesky account).

## 2026-12-03 — Corridors vote note at docs/corridors-2026-12.html (dev `86ceef9a`; not deployed)
- John: a note responding to the 2026-12-01 Council vote (opportunity sites 5 / 7 / 7 stories, C-E / C-SO / C-NS):
  zoning changes the business environment for existing shops without changing development economics. Source for the
  vote: artifact "Berkeley Corridors Zoning Vote" (public, from a full recording; final roll call not fully audible).
- Evidence: JN-O pencil-out (results 2026-10-28, pre-vote zoning; best-height columns ignore zoning): 0 of 133 corridor
  parcels pencil at base, any height 2-12; favorable case 25/29 C-E, 17/55 C-SO, 32/49 C-NS. Elmwood's 4 sites:
  negative residual land value at every height; 7-Eleven and Nabolom bound by existing-use value. Pipeline: 6,854
  entitled units not started; 5+ starts 4-11 buildings/yr since 2017, 2026 = 4 bldgs / 155u; filing->BP median 2.4 yr
  (34 bldgs since 2022), build 1.7-1.8 yr; only corridor project 2109 Virginia (131u, entitled 2026-02, not started).
- Forecast (`scripts/v4/corridor_note_forecast.py` -> `data/derived/corridor_note_forecast_2026-12-03.json`):
  expected 610 / 323 / 574 / 556 (2027-30), slow 104 / 542 / 503 / 246; rezoned sites 0. Kept to 2030 (John asked
  about 2035/2040; past 2030 every unit is an unfiled project, so only a labeled conditional scenario on the page).
- Home-page button + site_nav (Housing) + site_meta. Datasette counts committed `110e3b61`.
- **John:** deploy (push main) with the 12-03 site regeneration; `flyctl deploy` for Datasette.

## 2026-12-03 — SWAPPED: live v4 = c92ccaf6 (Accela issuance + inspection refresh); site regenerated (dev `08fa2c91`)
- John ran the swap (my snapshot cp was denied by permissions, as on 10-31). Snapshot
  `databases/keep_snapshot_2026-12-03_pre-accela-refresh.db` (b93c51c1). Live: sha **c92ccaf6157f72a0**, r--r--r--,
  integrity ok; completed 922, under_construction 204, entitled 167, in_review 143, stale 62.
- Regenerated (playbook C: export_explorer_data_v4 -> promote; site_numbers, pipeline_animation, gen_pipeline_state_page
  --accept-anchor-drift (same 29/27, 6/8 as 10-31), gen_players_page, site_nav, gen_datasette_dbs, export_game_data +
  pencil parity PASS, tours sync_status_from_v4 + restyle_by_status + docs/geometry.kml) and committed `08fa2c91`.
  Home page: not yet built 11,291 -> **11,318**; built since 2018 4,613. deploy_gate.py: all checks passed.
- **John:** deploy (push main) and `cd datasette-deploy && flyctl deploy`.
- Permit expiration rules read (for the 61 Closed Expired decision): BMC 19.28.020 §105.5.1 -- a building permit is
  invalid if work isn't commenced within 12 months or no approved inspection for 12 months; extensions of <=180 days,
  unlimited; same rule for electrical/mechanical/plumbing/sign (Form #108). BMC 23.404.060.C -- a zoning permit MAY be
  declared lapsed by the Zoning Officer after 1 year unexercised (14 days' notice; not if a BP was applied for); it never
  lapses on its own, so "entitled" persists until a lapse declaration (v4 has no source for those). 64 entitled
  projects / 461u were approved before 2020. Planning sweep 2026-11-25..28 retried: 0 rows twice (Thanksgiving; likely real).

## 2026-12-02 — Accela refresh + Accela issuance dates; chain rebuilt in scratch (swapped 12-03, above)
- **John: "Use Accela dates."** New declared build input: Accela CapDetail issuance for permits issued after the last
  CPRA production (2026-07-07) and absent from every CPRA file. `stage_methods.load_building_issuance` (JN-C) reads
  `data/raw/accela_capdetail/building_issuance_2026-12-02.jsonl` (133 unissued housing BPs harvested; 37 issued; page
  sha256s in `pages_manifest_2026-12-02_issuance.csv`) and emits `permit_issued` only where CPRA has none (rejections
  conserved). Readings of those permits: `data/derived/permit_effect_evidence_2026-12-02_accela.json` (36, Sonnet, HCD
  definitions), a declared SUPPLEMENT in `housing_rules/permit_effect.py` (adds only; clash asserts; hash unchanged
  with no supplement). JN-F ADDITIONS_DECLARED carries the new locator. "Closed Expired" (61 masters) NOT applied —
  John's call.
- **Inspections re-harvested:** 75 replaced + 23 new files installed (backups in
  `scratch/2026-12-02_refresh/inspections_replaced_backup/`); B2023-02332 kept old (re-scrape lost 323 rows).
- **Rebuild:** `scratch/2026-12-02_rebuild/chain2/berkeley_housing_v4.db` sha256 c92ccaf6…; all JN-F gates PASS.
  bp_issued 5,273 -> 5,373 (+100 = 34 Accela-issued masters; new baseline `reconciliation_baseline_2026-12-02.json`,
  09-30i kept); CO 4,368 unchanged. Diff (`scratch/2026-12-02_refresh/diff.txt`): +26 projects (new ADUs, under
  construction); 2372 Ellsworth 49u + 2800 Telegraph 18u + 3001 Benvenue entitled -> under_construction; 1521 Holly,
  2227 Woolsey in_review -> UC; 1521 Stuart, 2633 Acton, 2740 Prince completed Nov 2026. Under construction 174/801u ->
  202/896u (non-UC). 852 Contra Costa stays UC: record says Finaled but its Building Final was Disapproved 11/25.
  `scratch/2026-12-02_rebuild/chain_halted/` = first run, halted correctly at the old baseline.
- **Next (John):** swap chain2 in (snapshot live first), then regenerate the site (playbook C) and deploy. Code +
  data + baseline uncommitted on dev until reviewed. Open: Planning sweep window 2026-11-25..28 timed out (retry);
  61 Closed Expired masters (decide whether expiry is a build input).

## 2026-11-27 — Scratch chain-build DBs archived to T7; machine swap M1 → M2 in progress
- **Scratch DBs moved (John: "go"):** 26 superseded v4 chain-build `.db` files (5.52 GB) from 14 `scratch/` folders
  (2026-07-02, 09-26_writetest, 09-28_evidence, 09-29_phase1/2/3, 09-30_cycle2/lineage/phase4/phase5/projects/rulings,
  10-13_rebuild, 10-31_rebuild) → `/Volumes/T7-2026/berkeley-data-scratch-archive/<same path>`. sha256 verified before
  each local delete and re-verified from T7 (26/26). Each folder keeps a `MOVED_TO_T7.txt` stub (name, sha, size, dest);
  full list in `MANIFEST.jsonl` on the T7. Notebooks, scripts, JSON and harvests stayed. `09-30_lineage` went too: live
  `parcel_lineage` = 5,352 rows identical to it (checked here and by session 9e). Live v4 untouched (b93c51c1).
  Baselines/PROGRESS paths that name these builds now resolve to the stubs.
- **dev pushed** (John, 18 commits through `d9493aa1`).
- **Machine swap:** John's account moves to Linda's M2 Air (24 GB / 512 GB) by Migration Assistant; Linda's M2 is backed
  up (encrypted TM volume "Linda Backup" on T7-2026). **First session on the M2: verify before the M1 is erased** — v4
  sha b93c51c1 + integrity_check, dev == origin/dev, `.venv`, Datasette, T7 mounts. Plan + checklist: memory
  `mac-swap-m1-to-m2.md`.

## 2026-11-02 — Bond map owner names labelled by vintage; Assessor roll request drafted
- **Finding:** the Measure U bond map's VALUES are current (berkeley.db, Feb-2026 County feed; 1146 Keeler $2,411,800)
  but its OWNER NAMES are the City TaxParcel layer frozen 2017-11-09; nothing newer was thrown away (the County
  publishes no names; gen_ownership_map.py's 2026-09-07 correction). 14,481 / 29,134 parcels recorded a document since.
- **Map (`529df5af`; DEPLOYED main `12189b52`, John pushed 2026-11-02):** a 2025 City rental-licence name leads where present (2,887 parcels); else
  "owner of record in 2017"; "sold in YYYY; this name predates the sale" on 1,135 priced 2023-25 sales. **Latent bug
  fixed:** gen_bond_incidence read only the newest Measure U baseline (2026-10-03_v4), which lacks
  rate_today_avg_100k, so any regeneration since 10-03 would have shown "today avg" $67 (the peak) for $50; baselines
  now layer oldest-first (the served page was generated before 10-03 and is right).
- **Live mailing addresses (`12670506`; John wrote it):** owner_signals' absentee/portfolio signals read the County's
  live Parcels feed (edited 2026-11-01) where present (28,896 of 29,163; 1,517 differ from the 2025-26 roll);
  `mailing_source` per parcel; assessor_roll untouched. parcel_facts.db snapshot
  `keep_snapshot_2026-11-02_pre-owner-signals.db`; absentee 6,317 -> 6,393. No page displays these fields yet.
  Ownership map regenerated `7f1cc694` (39 parcels re-typed by the 10-03 owner_name canon); deploy staged on main
  `68f512c7` (worktree scratch/2026-11-02/deploy-main2), John pushes.
- **Bond map "Where the bill goes" view (`c8f7b16d`; DEPLOYED with the ownership map, John pushed main `ce5f1116`):** owner-occupied
  15,959 / Berkeley-billed not owner-occupied 6,376 / elsewhere in CA 4,482 / out of state 813 / none 31. 31.7% of the
  bond on parcels billed outside Berkeley; 25.6% on non-owner-occupied Berkeley-billed. 1146 Keeler (sold 2025-03)
  now bills to itself; the roll's Los Gatos was the prior owner (the roll oracle in refresh_parcel_owners still holds). No state dataset of private owner names exists.
- **Datasette DEPLOYED 2026-11-02** (flyctl, berkeley-housing.fly.dev): the 10-31 regenerated DBs (people 13,072,
  verified live = local) + the 10-27 robots.txt (datasette-block-robots), which had been committed but not deployed.
- **CPRA filed 2026-11-02: City #26-3442** (BP report 2026-01-01 to date). + **#26-3443** (recurring permit-data export/policy);
  **County #26-1199** (Assessor secured roll with owner names) CLOSED 11-03 with an offer: whole-county roll,
  $20/roll-year, mailed check; John buys BOTH 2025-26 + 2026-27 ($40, mailed check). All three open; cloud routine trig_01G7tKJkK1GwhMi7FqGdB2ti
  checks Gmail Mon+Thu 8am PT and emails John only when something arrives (portal cityofberkeleyca.nextrequest.com; County alamedacountyca.nextrequest.com).
- **Draft:** `notes/2026-11-02_cpra_alameda_assessor_secured_roll.md` — current secured roll with owner names, via the
  County's NextRequest portal to the Assessor (or its paid roll-data product). John submits.

## 2026-10-31 — SWAPPED: live v4 = b93c51c1 (inspection refresh + S007); site regenerated (dev `7cf9eb76`)
- John ran the swap (my cp was denied by permissions). Snapshot `databases/keep_snapshot_2026-10-31_pre-inspection-
  refresh.db` (sha 1591bcbd, integrity ok). Live: sha **b93c51c1853f58cf**, r--r--r--, integrity ok; completed 919,
  under_construction 176, stale 62.
- Regenerated (playbook C) and committed `7cf9eb76`: Explorer export promoted (status Completed 903 -> 919), site
  numbers (not yet built 11,442 -> 11,291), pipeline animation, pipeline-state (`--accept-anchor-drift`: majors
  completed 27 -> 29 = 2538 Durant + 2587 Telegraph, building+stalled 8 -> 6), players, public mirror DB, game data
  (parity PASS), tour geometry: sync_status_from_v4 (90 placemarks) + restyle_by_status, docs/geometry.kml republished.
  deploy_gate.py: all checks passed. Home tab + game `f06bf741`.
- **Yearly table now runs through today (John; `719ee405`):** site_numbers adds, for the unreported year only, the
  structures v4 holds complete without a finaled permit (Building Final / completion ruling): 2026 249 -> 490 (33
  buildings, 241 units; through 2026-10-22), built since 2018 4,368 -> 4,609; 2018-25 unchanged (= Housing Audit).
  Pipeline animation extended the same way (`b537534a`): co_end = latest non-finaled completion (2026-10-22);
  headline 485 to Jun 2026 -> **513 finished in the 12 months to Oct 2026**; headless check: no JS errors, the
  "Can it pencil?" tab opens.
- **DEPLOYED (John pushed main `709a8edb`, 2026-10-31):** the tab + game, v4 b93c51c1 data through today, tour
  geometry, and the pending dev pages (methodology rewrite, audit links, curriculum counts, apr-classroom.html --
  John: "publish everything"). Datasette: `cd datasette-deploy && flyctl deploy` still John's.
- **John:** deploy (push main, playbook E) and `cd datasette-deploy && flyctl deploy`. `scripts/tours/sync_status_from_v4.py`
  carries another session's uncommitted 10-21 edit (Status-line check), used in this run, left uncommitted.
  Tour packages / video renders not rebuilt (the tours step).

## 2026-10-31 — Follow-ups: inspections for the 6 undated finals, CapDetail retries, list sweep 09-22..10-31 (read-only)
- **Inspections** (`scratch/2026-10-31/inspections/`, NOT yet copied over `data/raw/accela_inspections/`): approved
  Building Final for all 6: 2853 Stanton B2023-03761 10/20, 1220 Spruce B2024-04255 10/21 (2nd run; 1st broke at
  page 5), 2231 Roosevelt B2024-04685 10/21, 2721 Belrose B2025-01220 10/16, 835 Contra Costa B2025-05874 10/22
  (1 unit each) -> **149 units finaled since the CPRA cutoff**. 1145 Amador B2018-01376 (v4 2 units, under_construction):
  building final **2019-11-22** — an old completion v4 misses, like 1415 Fifth.
- **CapDetail retries** (`scratch/2026-10-31/capdetail_retry/`): B2022-02109 2523 Tenth **Closed Expired** (now 15
  projects / 16 units); B2022-02547 1657 Chestnut and B2022-02628 1707 Rose Issued; B2022-00339, B2023-02996 blank
  again at 30 s. discover_url found none of B2017-03768, B2022-01079, B2023-01529, B2023-05510 (one try; retry due).
- **Sweep** `sweep_recent_permits.py --start 2026-09-22 --end 2026-10-31`: all windows ok; Building 936 rows (592 B-
  permits), Planning ~55. **The list `Date` is the record's OPENED date** (B2025-05635 shows 12/08/2025), so the sweep
  catches new applications, not new issuances of older applications; issuance needs a status re-pull of open BPs.
  New housing applications: 1899 Oxford Phase II B2026-04461 (7 storeys, six of modular units over a podium; v4
  entitled 222), 2812 Eighth (4 residences, 3 BPs), 1917 Tenth (3 BPs), 1922 Francisco duplex (SB 684 split), ~8
  ADU/JADU; ZP2026-0103 (40-unit 6-storey ownership, address blank in the list). 2800 Telegraph's temp-power permit
  cites B2025-05618 as "6 story, 18 unit" (v4 proposed 16).
- **The 15 expired masters are a v4 RULE gap, not missing data:** all 15 already read "Closed Expired" in the list
  dumps v4 is built from. `build_projects.py` DEAD_STATUS matches by `startswith(("Denied","Withdrawn","Void",
  "Expired"))` (and build_views.py:102 `IN ('Void','Expired')`), so "Closed Expired" never matches. A machinery fix.
- **CORRECTION (same day):** that DEAD_STATUS rule is for PLANNING records. Building structures never read a permit's
  current list status (the list dumps are not a build input); structure status = master finaled / approved Building
  Final, else NOT_YET_COMPLETE (permit 2022+) / STALE_NEEDS_SOURCE. Counting "Closed Expired" masters as not-building
  needs a declared building-status input + a structure rule: a DESIGN step for John, not a one-line fix.
- **Preview chain rebuild** `scratch/2026-10-31_rebuild/chain/berkeley_housing_v4.db` (working tree: the 10-20
  inspection refresh, 278 files, + the 6 files copied in today; replaced originals backed up in
  `scratch/2026-10-31/inspections_replaced_backup/`). **JN-F's structural gate HALTED, correctly:** inspection events
  49,454 vs live 47,411 (+2,043); completion set identical. ADDITIONS_DECLARED covers a NEW locator only; a REFRESHED
  file at the same locator has no declaration. JN-F committed before the gate, so structures/projects/views were run
  by hand on the scratch DB (preview only). Diff (`scratch/2026-10-31/diff_status.py`): 16 projects -> completed
  (+150 units: 2538 Durant 83, 2587 Telegraph 52, 14 small incl. 34 Oak Ridge CO 2023-07-14 and 1516 Alcatraz from
  stale); **1752 Shattuck completed -> under_construction (72u)**: the City changed inspection 1091141 (Building Final
  05/26/2026) from Approved (June capture) to **Disapproved** (10-20 capture; both full 116-page scrapes); permit still
  Issued; floors on "Partially Approved" finals = occupied before a final. 2026 completed units 342 -> 420.
  1145 Amador / 1415 Fifth stay under_construction: each has a 2nd structure that is STALE (B2018-02352 Closed
  Expired; B2017-03768 = "Building B", removed from scope by B2017-03769 REV-01) -> same design step as expired.
- **John's three decisions (2026-10-31), done:** (1) gate declaration `REFRESHES_DECLARED` in build_jn_f.py; (2) S007
  `completion_ruling` (new structure-ruling action in build_structures.completion_for, after the City's own
  completions) counts 1752 Shattuck complete 2026-05-26; (3) inspection files committed `4533f3ba` (237 refreshed +
  42 new). Code + ledger `fb0ce6da`. **Swap candidate `scratch/2026-10-31_rebuild/chain2/berkeley_housing_v4.db`, sha
  b93c51c1**, integrity ok, gate PASS (207 re-harvested + 38 new files; 999 unchanged identical): completed 903 -> 919,
  under_construction 191 -> 176, 2026 completed units 342 -> 492. **Awaiting John's go-ahead to swap** (snapshot
  live 1591bcbd first). Then: Explorer export / Datasette / tours from the new v4; regenerate the game's data.
- **Site:** home page tab "🧮 Can it pencil?" -> `play/`, with the game session's record-first brief + value/cost line,
  committed `f06bf741` on dev. Deploy (push main, deploy_gate.py) is John's.

## 2026-10-30 — Live CapDetail harvest of under-construction permits; 2712 Telegraph; CPRA draft (read-only)
- **Why:** v4's permit issued/finaled dates stop at the #26-1971 CPRA production (issued 2026-07-07, finaled
  2026-07-06); no NextRequest mail since 2026-09-20. A real-time APR needs completions since July.
- **Harvest:** `harvest_capdetail.py` on the 202 master permits behind v4's 191 under_construction projects ->
  `scratch/2026-10-30/capdetail_under_construction/` (195 ok, 2 empty after retry, 3 failed; 4 not in the list dumps:
  B2017-03768, B2022-01079, B2023-01529, B2023-05510; 2 projects have no master permit). Live status: Issued 162,
  **Finaled 16, Closed Expired 14**, none 5, corrections 1. The CapDetail "Certificate of Occupancy" task is EMPTY on
  every record (Berkeley doesn't use it); the completion date is the approved "Building 1200 Building Final"
  inspection in `data/raw/accela_inspections/` (files refreshed 2026-10-20).
- **Finaled since the CPRA cutoff (building final, units per v4):** 2587 Telegraph 52 (06/30, absent from the CPRA
  finals), 2538 Durant 83 (07/09), 1528 Sacramento 1, 1003 Merced 1 (07/22), 1291 Rose 1 (09/03), 2331 Eighth 2
  (09/24), 2909 Ellis 1 (10/06), 2524 McGee 1 (10/08), 2124 Parker 2 (10/20) = **144 units**. Finaled with no
  approved building final in the 10-20 inspection files (need a refresh): 2853 Stanton, 1220 Spruce, 2231 Roosevelt,
  2721 Belrose, 835 Contra Costa (1 each); 1145 Amador B2018-01376 (no inspection file; its sibling B2018-02352 is
  Closed Expired). Older: 1415 Fifth 2 (building final 2024-10-31; v4 still under_construction).
- **14 "under construction" projects whose master permit is Closed Expired** (15 units; mostly 2022 single ADUs, e.g.
  1600 Milvia, 2223 Stuart): v4 counts them as building. Candidates, not written.
- **2712/2714 Telegraph:** not under construction. Demolition permits B2026-00532/-00551 issued 2026-08-20; BP
  B2025-05635 (56 units) in plan check (corrections 2026-10-14, resubmitted 10-20). Affordability (ZAB 2026-04-09
  staff report, Att. 3): **5 VLI on site** (15% of a 33-unit base, 50% bonus -> 50 units); inclusionary minimum 7
  (4 VLI, 3 LI), the remainder as in-lieu fee; perpetual (IHO) / 55-yr (DBL). ZP2026-0076 (60 units, staff-approved
  2026-10-06) has no documents posted yet. Staff reports in `data/raw/zab/staff_reports/` (manifest 2026-10-30).
- **CPRA draft** for 2026-01-01 to date (+ status, finaled date, CO date, applicant/fees):
  `notes/2026-10-30_cpra_bp_refresh_jul_to_date.md`. Not submitted (John).

## 2026-10-29 — Pencil-out back-test: as underwritten vs as delivered (read-only; scratch/2026-10-29/)
- John: "run the year-of-permit back-test", then "check costs against the permit valuations", then "add those two"
  (commitment-year market + value/cost). Cohort = JN-O §10's 15 scoreable built buildings (first BP 2022-07-01+).
  **Back-test graduated to `scripts/v4/pencil_backtest.py`** -> `data/derived/pencil_out/backtest_built_2026-10-29.csv`
  (+ `.meta.json`: assumptions / record-inputs / v4 hashes and the summary counts, taken unrounded). Re-run after any
  change to pencil_out, the assumptions or the built RECORD inputs; the game's "What the record shows" table quotes it.
  Still in scratch/2026-10-29/: `cost_vs_valuation.py/.csv`, `cost_vs_assessor.csv`, `two_buildings.py`.
- **Method:** each building at its RECORD size, priced at the market of a given year: CBRE cap rate
  (`exit_cap_rate.by_year`) and hard costs at that year's price level (`hard_cost_escalation.by_year`); construction
  rate, land $/sf, opex, spread held at base. Years: today, first-BP, entitlement, planning-FILING. Filing year is a
  PROXY for when the developer committed to the site (no deed history in v4 or the assessor; press dates 2538 Durant's
  purchase to 2022-12 = its filing year). value/cost = (NOI / cap) / (cost ex land + land), no developer margin.
- **Result:** as underwritten (filing-year market) 11 of 15 are worth >= cost (today 7) and 9 of 15 clear the
  hurdle (cap + 1.25%; today 5) -- unrounded: 1598 University 0.9993 underwritten, 2317 Channing 0.9954 today; apartments median v/c 1.09, rent needed 1.19x. As delivered (today) apartments median v/c 0.71 (BP-year
  0.74), rent needed 1.75x, 0 of 6 pencil; by-the-bed 5 of 9 pencil, median v/c 1.27. Committed in the cheap-money
  years, delivered after cap rates rose. Timing explains little for 2022-23 filings (1598 University still 1.63x at
  its entitlement year): the rest of the apartment gap is the model's hurdle or costs.
- **Corrections to what was said earlier this session:** the cohort is 2022-25 permits, not 2019-21 deals; the pool
  rents are new-building lease-up rents (Rent Board initial rents, first 2 years after CO), not older stock.
- **2538 Durant / 1752 Shattuck** (both built and renting): yield 6.05% / 6.11% vs cap 6.0% = worth about what they cost
  (v/c 1.01 / 1.02); "does not pencil" only because of the 1.25% spread. Each pencils with the full margin at a 4.80% /
  4.86% cap rate, i.e. the 2022 market (4.75%) when they were committed.
- **Costs:** permit JobValuation is a fee basis, not a cost (median 0.45 of model hard cost, $120-271/gsf; sub-permits
  repeat the parent's valuation; 1598 University's 207-unit master says $2.5M). Assessor improvements on the two fully
  reassessed buildings: 0.76 (2000 University) and 0.48 (1951 Shattuck) of model cost ex land; ambiguous (an income-
  approach value below cost is what "doesn't pencil" looks like). **1951 Shattuck's cost is probably overstated** (Type
  I tier, $644k/unit hard; permits $77.6M = Phase 1 B2019-05608 $25M + master B2021-04893 $50M + grading $2.6M;
  v4's construction_valuation counts the master only, $50.0M). 1752
  Shattuck's $30M BHI construction loan (2024-08) implies ~$46-55M total at 55-65% LTC vs the model's $36M: no evidence
  its costs were lower. 1752 Shattuck asking rents (Redfin, undated): studio 1.12x pool, 2BR 0.82x, 3BR 0.84-0.93x, 1
  month free.
- **Candidates, not written:** v4 2538 Durant status under_construction (John: renting); 1752 Shattuck 68 vs press 73;
  duplicate "withdrawn" project rows at 2000 University and 2317 Channing on the built projects' parcels; 1598
  University and 2300 Ellsworth have no assessor rows linked; check 2587 Telegraph's inputs ($1.49M/unit model cost).
- **Into the game (sent to the game session, uncommitted):** lead with as-underwritten vs as-delivered; a value/cost
  line on every card. Draft note to Ben Metcalf in this session: wait until deployed and reframed; ask Terner for East
  Bay budgets and its read on US modular.

## 2026-10-29 — "Can It Pencil?" game at docs/play/ (dev; not deployed; no DB writes)
- **Renamed 2026-10-29** from "Does It Pencil?" (John, relayed: Terner Center's 2023 interactive at
  ternercenter.app/demystifying-development-math is already called "Does it Pencil?"; the game is going to Ben Metcalf).
- John, 2026-10-28: "Can we build a BerkeleyBuild game that shows developers looking at parcels all over Berkeley to see
  if any might pencil out? or re-examine projects in the pipeline to see if any new laws make a project more
  profitable ... try playing with the under-construction project at 2800 Telegraph". 2026-10-29: "move to docs/".
- **What it is:** a three.js massing model of the 24,819 parcels of the 2026-10-28 zoned citywide pass, colored by the
  rent multiple needed to pencil; click a parcel to design a building (zoning as written / State Density Bonus /
  SB 79 / SB 79 + bonus; apartments or by the bed), click a pin to re-pencil one of 30 pipeline projects (JN-O's
  stalled + built cohorts, and 2800 Telegraph). Market dials bounded by the assumptions file's bands; five missions.
- **The model is JN-O's, ported:** `docs/play/pencil.js` is a line-for-line port of `pencil_out.py`;
  `scripts/v4/pencil_js_parity.mjs` checks it against the Python results: 24,819 parcels x 5 citywide columns (worst
  |d| 5e-5 = the CSV's rounding) and 69 pipeline-project runs (exact). PASS. Data: `scripts/v4/export_game_data.py` ->
  `docs/play/game_data.json` (4.5 MB). Re-run both after any change to pencil_out, the assumptions or the citywide pass.
- **GAME extensions, labeled in the page:** by-the-bed layout on any lot (360 sf/bed, 3.2 beds/unit, DERIVED from 2800
  Telegraph's plan set); density bonus caps UNIT COUNT with height/FAR waived (2800 Telegraph got 6 stories on a
  3-story base); SB 79 Tier 1 standards from ABAG's SB 79 Summary (updated 2026-07-01, Table 1), BART station
  centroids (MTC's map is the legal test), sites with >2 rent-registered units excluded; AB 1287 additional VLI table.
  Not modeled: AB 2011 (no corridor widths), SB 35/423 time savings, for-sale.
- **2800 Telegraph (ZP2022-0107), RECORD from the 2023-04-27 ZAB plan set (A0.1, A0.3B):** 16 units (1 studio, 10 3BR,
  5 4BR; 51 beds), 19,936 gsf, 6 stories, lot 3,695 sf, 1 VLI = 8% of a 12-unit base -> 27.5% bonus. Land RECORD:
  assessed $1.2M after the 2025-12-09 transfer. Base: yield 6.84% vs hurdle 7.25% (-41 bp), needs rents 1.06x;
  favorable +319 bp. Today's IHO fee instead of the vested legacy AHMF: -51 bp ($689k vs $508k). The BP application's
  18 units = the plan set's own row for 2 VLI / 15% / 50% bonus; stacked as a 7th floor it turns Type III, -160 bp.
  SB 79 does not reach it (0.73 mi from Ashby BART). **Candidates, not written:** add its rows to a
  project_inputs_record CSV (the exporter holds them inline, with locators); v4 status "entitled" vs demolition under
  way (B2026-00307 issued 2026-07-28; B2025-05618 not issued).
- **Finding (the model's):** at base market NO parcel pencils under any pathway; SB 79 reaches 5,775 parcels and lowers
  the rent needed on some (2310 Haste by the bed: 1.19x vs 1.21x) but flips none. The market dials decide it.
- **2026-10-29 (John, relayed), UNCOMMITTED for review:** (1) the brief now LEADS with "Underwritten vs delivered", the
  15-building back-test from `scratch/2026-10-29/backtest_year_of_permit.py` (filing-year market vs today): worth
  at least their cost 11 -> 7 of 15; clear the hurdle 9 -> 5; apartments median value/cost 1.09 -> 0.71. Counts
  re-checked unrounded through the JS port (1598 University 0.999 as underwritten; 2317 Channing 0.995 today, so
  both count as under). Figures come from a SCRATCH script: graduate it to scripts/v4 + a committed CSV before deploy.
  (2) every project card and parcel design shows a value/cost line (`pencil.valueCost`: NOI / exit cap vs cost incl.
  land basis, beside the hurdle verdict); 2800 Telegraph 1.14, i.e. worth more than it cost but short of the margin.
  Parity PASS after both.
- Not linked from any page yet (full-screen, so outside site_nav.PAGES, like the maps). Private preview artifact:
  https://claude.ai/artifact/ErkfCrdYaaM6APpkYSgkqd. Deploy = John.

## 2026-10-28 — HCD column rename fixed (dev b9ccccfd); apr-classroom.html rewritten with the SF result
- `housing_rules.apr_columns` (`co_unit_columns`, `co_units_sql`): reads Table A2's CO columns from the table, either
  spelling, raises on a new rename. Used by JN0g, JN6a, JN6b, build_s9, export_explorer_data_v4. Berkeley unchanged:
  6a/6b checkpoints PASS, JN0g 708, S9 city 4,022, get_city_apr identical to HEAD. Test `test_apr_columns.py` PASS.
- **Colab bundle rebuilt locally, NOT uploaded** (`build_curriculum_modules.py --upload` = John's call). Must be uploaded
  before the edited notebooks reach main (Colab links open main; deploy.sh mirrors only docs/ and kml/).
- `docs/apr-classroom.html` (still unlinked draft): new "Tested in a second city: San Francisco" section, honest "How
  another city starts", FAQ answers updated. Not deployed.

## 2026-10-28 — San Francisco test run of the curriculum chain (read-only; notes/2026-10-28_sf_test_run.md)
- Inputs, public, pinned: DataSF permits `i98e-djp9` (219,481 permits issued/completed 2018-25), DBI unit-completion
  certificates `j67f-aayr` (2,559), SF APR Table A2 from HCD CKAN (5,899 rows; answer key only). Work: `scratch/2026-10-28/sf/`.
- **Result (CO years 2018-25): ours 26,658 vs SF's APR 29,685 (−10.2%); 2,017 buildings agree exactly on units and year.**
  Residual: APR units with no DBI permit (UC Law SF "Academe" 657, Mission Rock on Port land 541), towers DBI never closed,
  phased towers, and ~1,000 u of hotel/alteration phantoms our adapter still passes.
- **What a second city needed:** 9 items (note lists them). Not "two values": every notebook's config, a column adapter,
  a second completion source, APN code, a cascade join. **One hits Berkeley too: HCD renamed CO_EXTREMELY_INCOME_NDR ->
  CO_EXTREMELY_LOW_INCOME_NDR; JN6a/JN6b's SQL fails on a fresh pull.**
- Next (John's call): fix the renamed column; one CITY config cell; SF in APN_FORMATS; whether R-1 belongs in is_housing.

## 2026-10-28 — Pencil-out control group: projects that DID get built (JN-O §10, dev cbf6132f; no DB writes)
- John: "can we analyze ten or twenty more interesting projects?" -> chose "Built recently". Cohort derived from v4: first
  BP on/after 2022-07-01, completed or under construction, 10+ units: 26; 5 publicly funded out of scope; **21 in scope**.
- **Harvest:** `harvest_zab_documents.py --staff-reports` -> 17 staff reports for 14 projects (manifest
  `data/raw/zab/staff_reports_manifest_2026-10-28.csv`; PDFs untracked); `harvest_by_record.py` -> tabulation forms and
  plan sets for 7 more (scratch/2026-10-28/harvest_stage{,2}; some from the R2 bucket). Four agents read the tables;
  spot-checked against the PDFs. RECORD inputs: `data/derived/pencil_out/project_inputs_record_built_2026-10-28.csv`.
  The four later modifications (1752 Shattuck, 2538 Durant, 2587 Telegraph, 2317 Channing) are all approved in v4.
- **Model changes (pencil_out.py):** `iho_combo` fee (today's ordinance: on-site units + in-lieu fee prorated by the
  unmet share of 20%; City page read 2026-10-28, `iho_combination` in the assumptions file) for projects filed on/after
  2023-04-01; `record_land=False` (a finished building's roll value includes the building -> market land); `tenure:
  ownership` and `not_modeled` fields -> insufficient_data with the reason; junior units (JR2BR) parse.
- **Result:** 13 marginal, 2 does not pencil (2440 Shattuck, 1951 Shattuck), 6 insufficient (2099 MLK: no record online;
  2435 San Pablo group living by the room; 2000 Dwight senior assisted living; 1773 Oxford and 2328 Channing: stated mix
  doesn't sum; 2403 San Pablo condos for sale). **Median rent needed at base: built 1.21x vs stalled 1.59x.** The 5 that
  pencil at base are all by-the-bed student layouts. The model ranks built vs stalled correctly but is pessimistic in
  level: two projects it says don't pencil even all-favorable were built.
- **v4 unit discrepancies found** (record vs v4): 1752 Shattuck 68 (v4 72), 2555 College 11 (12), 2317 Channing 22 (17),
  2587 Telegraph 53 (52), 1951 Shattuck 156 (163), 2000 Dwight 124 incl. 27 memory care (88), 2000 University 82 (81),
  2127 Dwight 66 incl. 8 retained (58), 2328 Channing 14 incl. retained house (13), "0 SAN PABLO" = 2435 San Pablo, 42 rooms (41).
  Candidates for the corrections ledger; not written.
- Citywide zoned pass re-run (assumptions file changed): `citywide_zoned_2026-10-28.csv` identical to 10-26's. Chart
  `pencil_out_bands_built_2026-10-28.svg`. Gate: appended `pencil_out_baseline_2026-10-28.json` (new built_* keys only); PASS.

## 2026-10-28 — Map labels: 2274/2276 Shattuck, 2425 Durant; harvester one-record fix
- **Units, from documents already held** (no harvest needed): ZAB action minutes. 2276 Shattuck ZP2024-0067 = **134**
  (2026-03-12); 2425 Durant ZP2024-0162 = **169** (2025-10-09); 2274 Shattuck ZP2023-0079 = **227**. v4 already has
  all three. The map's 336 / 117 / 299 are early-application figures (2024 CSV; SB 330 preliminary letters) carried from v2.
- **Status, Accela Building by address (2026-10-28):** no building permit for any of the three. 2274 has only 2016-17
  records; 2276 has PREAPP000936 (closed); 2425 has B2023-06319 (2 ADUs, Closed Expired). Popups saying "Under
  Construction" are wrong. Results: `scratch/2026-10-28/accela/`.
- **"Entitled but Inactive":** John's 2026-10-20 rule (36+ months since approval AND no activity for 36 months) makes
  2190 Shattuck, 2065 Kittredge, 2800 Telegraph, 2147 San Pablo plain "Entitled". John, 2026-10-28: "use plain Entitled".
- **PREVIEW, NOT APPLIED:** `scratch/2026-10-28/label_preview/` (`preview.py`, `preview.tsv`, `geometry_preview.kml`):
  74 buildings change: 6 labels, popup Status lines to the label's stage, popup Units lines to the label's own count
  (never the project total: North Berkeley BART's 13 outlines would each get 739).
- **2435 San Pablo = Poet's Place** (John: SF YIMBY's 40-unit group-living project + manager's apartment, Wang Brothers).
  v4 has it right as **ZP2018-0229** (completed 2025-03-20, 41 = John's 2026-09-30 ruling on B2021-02423, structure
  667) but with address **"0 SAN PABLO Ave"**, so the map's address lookup lands on ZP2024-0120, a later 1-unit
  live-work conversion in the same building. PROPOSED placemark ruling **K002** `2435 SAN PABLO` -> ZP2018-0229
  (in the preview in memory only; not in `placemark_rulings.csv`): label becomes 41 units · Completed, green.
- **Finding: 33 v4 projects carry house number 0.** Most are hillside lots the City itself records as "0 <street>";
  Poet's Place has a real address (2435) and shows as "0 San Pablo Ave" in the Explorer. Fixing the v4 address is a
  ledger row + chain rebuild, not this map step.
- **Harvester fix:** `harvest_address.py` read a one-record address as 0 (Accela opens the record instead of a list).
  The redirect check is now `url_discovery_scraper.detect_single_result_redirect`, shared by both searches.
  Tested: 2276/2425 return their one record, 2274 its 6, `url_discovery_scraper.py B2023-06319` still found.
  Any earlier single-ADDRESS search that reported 0 may have hidden one record.

## 2026-10-28 — publish_video.py uploads the HD copy to R2 (John: "make publish_video.py upload to R2")
- New `--video <1080p master>`: makes `web/<tour>-{1080,720}.mp4` beside the master (the 11 live flyovers' encodes),
  uploads both to R2 `videos/`, checks docs.berkeleybuild.com serves the same byte count, then writes `data-mp4` and a
  "Watch on YouTube" line into the homepage block. Uploads happen before any file is written. Same bytes already in
  the bucket are skipped; different bytes are refused without `--overwrite`.
- `--replaces <id>` without `--video` now strips an old `data-mp4` (it would play the superseded recording);
  `--replaces X --youtube X --video ...` adds HD to an already-published video.
- The new-block path no longer deletes an existing block by regex (the Watch line would let it run into the next
  block): it refuses and points to `--replaces`.
- The play-all list (`build_tour_map_gallery.py` ON_R2) is read from the homepage's data-mp4, not a hand-kept set.
  Regenerated: the same 11, no file changes.
- Tested on Elmwood (reuse, skip, public check, refuse-different). Found and fixed: Cloudflare returns 403 to Python's
  default User-Agent. Not run end to end: the dirty geometry.kml has no current package, so the package check stops it.

## 2026-10-27 — Pencil-out band chart + SVG (JN-O §4 and end of §6; John: "build the band chart and export the svg")
- §4's dollar chart (RLV vs land basis) replaced by a **band chart**: one row per stalled project, x = rent needed as a
  multiple of today's lease-up rents, band = favorable -> unfavorable, dot = base, shaded column = the rent assumption's
  own band (0.90-1.10x, read from the assumptions file). The geometry IS the verdict rule; the notebook asserts that each
  band's verdict equals the model's. The 7 `insufficient_data` projects keep gray rows with the reason. RLV / land
  figures stay in the §3 table.
- After §6: the same chart with the Elmwood sites added (base-case best height, plus a row at the favorable-case best
  height where it differs: Wells Fargo at 4 stories is marginal, at 6 does not pencil). Written to
  `data/derived/pencil_out/pencil_out_bands_<date>.svg` (plotly + kaleido, regenerated on each run).
- Gate unchanged (PASS vs `pencil_out_baseline_2026-10-26.json`); results file now `results_2026-10-27.json`.

## 2026-10-26 — Pencil-out: "storey" -> "story" (John: "could we use the American spelling of story?")
- Renamed throughout the pencil-out module: `pencil_out.py`, `build_jn_o.py`, the zoning standards YAML (`max_stories`,
  `stories_rule`), the assumptions + research YAMLs, the Phase A audit, CSV columns (`*_best_stories`,
  `z_*_allowed_stories`) and figure keys. Older repo files named `storeys_*` (reference CSVs, KML, site) left as is.
- Re-ran `--citywide --zoned` -> `citywide_zoned_2026-10-26.csv`: **identical** to the 10-25 file once column names are
  mapped (pandas `equals`); 10-25 csv/meta/results removed. Gate: appended `pencil_out_baseline_2026-10-26.json` (only
  the two renamed keys differed, same values); PASS on re-run.

## 2026-10-25 — Pencil-out ZONED citywide pass (JN-O §9, dev; no DB writes)

- **Zoning lookup table:** `data/reference/berkeley_zoning_standards_2026-10-25.yaml` (41 districts = every ZONECLASS in
  the City layer; per row: height ft/stories, FAR, density, lot coverage, ground floor, permit, BMC section + the copy
  read). berkeley.municipal.codes refuses scripts (403) and Chrome was not connected, so the sections came from Wayback
  copies (commercial chapter current through Ord. 8001-N.S., Feb 2026) + the City's Ord. 7995/8007 PDFs; manifest with
  SHA-256 `data/reference/berkeley_zoning_sources_2026-10-25.csv`. **Gaps:** R-4 (no Wayback copy; 2025 consultant
  report), MRD/SP standards unread; no Southside / C-U node / C-SA Subarea One / Adeline South Shattuck boundaries (lower
  envelope used); use-permit heights not used; AB 2011 / SB 79 / SB 35 not modeled.
- Layers in `data/reference/`: `berkeley_zoning_districts_2026-10-25.geojson` (City `Portal_Planning/MapServer/7`),
  `berkeley_fhsz_{very_high,high}_2025.geojson` (City 2025 FHSZ). Corrected the 2026-08-12 corridor audit's "no
  citywide zoning layer".
- `python scripts/v4/pencil_out.py --citywide --zoned` (~30 min) -> `citywide_zoned_2026-10-25.csv` (+ meta with zoning
  hashes): §8's columns + `z_*` columns; replaces `citywide_2026-10-25.csv` (removed). Zoned universe 24,175 (644 not
  permitted / no district). **Base: 0 pencil, either scenario.** Median need 2.17x zoned vs 1.94x unzoned; most of the
  city allows 3 stories; Southside (R-SMU/C-T 85 ft) still ~2x. On-site + bonus needs MORE than the in-lieu fee except
  where the base envelope is tiny (C-SO, MUR, C-AC with its local tier 2). Favorable set 11,686 -> 2,085 (in-lieu), ~4
  in 10 in a 2025 High/Very High fire zone.
- **Bug fixed:** on-site results depended on the process hash seed (Part 2's bedroom pool comes out in set order ->
  largest-remainder ties); `pencil_out.rents()` now sorts it. Moved one figure (favorable on-site 2,379 -> 2,380).
  JN-Feasibility Part 2 (`proforma_projects.py`) builds the pool the same way, which may explain its gate drift (not
  fixed).
- Gate: appended `pencil_out_baseline_2026-10-25c.json` (zoned keys + the one moved figure; PASS on re-run).

## 2026-10-25 — Pencil-out CITYWIDE pass (JN-O §8, dev; no DB writes)

- `python scripts/v4/pencil_out.py --citywide` (~13 min) -> `data/derived/pencil_out/citywide_2026-10-25.csv` (24,819
  parcels) + `.meta.json` (hashes of assumptions/v4/assessor; JN-O refuses a stale pair). Excluded: 2,967 condo units,
  1,348 lots < 2,500 sqft. Per parcel, RECORD-derived: a neighborhood rent index (9,980 Fully Covered tenancies 2023+,
  0.87 South Berkeley to 1.22 Panoramic Hill) and an existing-use value from 2024+ transfers' price per building sqft.
- **At base, 0 parcels pencil at any height 2-12 stories** (both affordability scenarios; 0 in the unfavorable case).
  Rent needed: median 1.94x today's local rents, band ~1.8-2.2 by parcel kind; best height 6 stories on 23,584 parcels.
- Favorable case: 11,686 pencil (in-lieu), mostly hillside/north-side single-family lots: an ARTIFACT of no zoning /
  slope / fire-zone layer. **Next: a citywide zoning layer** (height + use per parcel, fire zones, slope) to turn the
  favorable set into a real potential-sites list.
- Gate: appended `data/baselines/pencil_out_baseline_2026-10-25b.json` (new citywide keys; earlier figures unchanged).

## 2026-10-25 — Pencil-out: stalled entitlements + Elmwood break-even height (JN-O, dev; no DB writes)

- **Phase A** (`docs/audit/2026-10-25_pencil_out_phase_a_inputs.md`): "Entitled 3+ yrs, inactive" = the explorer's
  `Entitled but Inactive` (`export_explorer_data_v4.py:127-131`); export 2026-10-20: 106 projects / 1,133 units, 19 with
  5+ units. **5 of the 19 (161 u) are not stalled** (successor project on the same parcel/address went ahead, or a
  conversion): a v4 project-identity gap for the projects stage of the chain rebuild.
- **Harvest:** `harvest_zab_documents.py --staff-reports` (new mode: staff-report PDFs the saved agendas link, 2022+) ->
  7 reports in `data/raw/zab/staff_reports/` (PDFs untracked; manifest tracked). `harvest_by_record.py --stage` (new
  flag) -> 18 plan sets (1835/1200 San Pablo, 1915 Berryman) in `scratch/2026-10-25/pencil_out/harvest_stage/`; 2210
  Harold has no plan sets (2 runs). RECORD inputs with file+page: `data/derived/pencil_out/project_inputs_record_2026-10-25.csv`.
  Staff reports vs v4: 3031 Telegraph is 127 u (2023 mod; v4 110); 2018 Blake 2 LI (not 1 VLI); 1201 San Pablo is a
  two-parcel site (v4 links one).
- **Assumptions moved out of code:** `data/assumptions/pencil_out_2026-10-25.yaml` (low/base/high, source, date).
  `proforma_projects.py` reads it; JN-Feasibility Part 2 re-runs to IDENTICAL figures and per-project gaps. Research
  notes + quotes: `data/assumptions/research/`; source PDFs (untracked) + SHA manifest: `data/raw/pencil_out_sources/`.
  Key source: City/Strategic Economics Residential Feasibility Analysis (BFA24, 2024-05-21).
- **⚠ Part 2's own gate has drifted** (not caused here): live v4 gives 174 market projects / cost factor 0.774 vs its
  2026-10-12 baseline 175 / 0.855. Needs a look before JN-Feasibility is re-run.
- **JN-O** (`scripts/v4/build_jn_o.py` -> `notebooks/v4/JN-O_pencil_out.ipynb`; machinery `scripts/v4/pencil_out.py`;
  gate `data/baselines/pencil_out_baseline_2026-10-25.json`, both-ways tested; results `data/derived/pencil_out/results_2026-10-25.json`).
  Of 14 in scope: **0 pencils, 5 marginal, 2 does_not, 7 insufficient_data**; median gap -260 bp to a 7.25% hurdle; no
  single sourced assumption flips any verdict (cap rate swings most). **Elmwood: no height 2-12 stories pencils on any
  of the 4 sites at base, either affordability scenario**; the best height is the top of the podium tier (6 stories),
  needing ~1.9-2.9x today's lease-up rents. Only the Wells Fargo lot pencils, at 4 stories, all-favorable.
- **Next:** Wayback for the 1835/1200 San Pablo staff reports; rents by unit size; the citywide `break_even()` pass.

---

## 2026-10-27 — Possibility Lab / HCD pitch: site fixes + draft landing page (dev, NOT deployed)

John's goal: persuade Amy Lerner, the Possibility Lab and HCD to adopt the curriculum in high schools, students + city
planners preparing the APR (eventually real-time). Review found the site didn't make that argument. Fixed on dev:
- **Curriculum notebooks** (18) fetch from `docs.berkeleybuild.com/curriculum` (a1c31a77), off rate-limited r2.dev;
  JN1 run outside the repo fetched all 7 files, JN6a checkpoints PASS.
- **Audit page links** (bea3abca): `build_audit_page.py` links only to sources that exist (tracked file / folder for a
  wildcard / R2 copy). They point at `blob/dev`, so they resolve **once John pushes dev** (origin/dev is at 2026-09-30).
  Regeneration also published ledger rows A11, A12 (another lane's 1712382c); totals unchanged (4,119 / 4,022 / +97).
- **Notebook counts** (dd39d9e1): 18 (9 on-ramp + 9 main).
- **methodology.html rewritten** (e964cf01): the April page said the City's APR was used "to cross-check and occasionally
  to correct", excluded ADUs, and described a daily scraper/Zenodo that don't exist.
- **Datasette** (cdbb9dc9): crawlers were walking every table/facet page on the 256 MB fly machine (queries interrupted,
  front page timing out). `datasette-block-robots` (allow_only_index); tested locally. **Needs `flyctl deploy` (John).**
- **Draft landing page `docs/apr-classroom.html`** (462070ae): proposal, what HCD gains, outputs, roles, time/standards,
  adoption, real-time, privacy, FAQ, link order. Not linked from any page; John reviews before it is sent.
- NEXT: John's review of the draft; then a second-city test run (San Francisco first: DataSF has dated permits + units;
  Oakland's free export has File Date only, see notes/2026-07-03_oakland_probe.md).

## 2026-10-26 — Every flyover on the site plays HD from R2 (DEPLOYED: main 55281184 pushed by John 2026-10-26)

- Home page: all 11 `.vfacade` boxes carry `data-mp4` (R2 base; 1080p, phones 720p) + a "Watch on YouTube" link.
- `docs/tours/streetview.html` (map + Street View): a `<video>` from R2 drives the map clock; the YouTube embed loads only
  if R2 fails (tested by blocking r2.dev). All 11 R2 durations match their timelines (within 0.3 s).
- Videos now come from **`docs.berkeleybuild.com/videos/`** (DEPLOYED: main 4730b67c pushed by John 2026-10-26): the bucket's existing R2 custom domain, not the
  rate-limited `r2.dev`. PDF links (explorer data, public DB, housing-audit) still use `r2.dev`: a separate switch.
- `scripts/tours/publish_video.py` still writes YouTube-only facades for NEW videos: add `data-mp4` once uploaded.

## 2026-10-25 — Play-all flyovers page (DEPLOYED: main 2c0511d6 pushed by John 2026-10-26; all 11 on R2)

- `docs/tours/play-all.html`, generated by `scripts/tours/build_tour_map_gallery.py` (`ON_R2` lists the uploaded tours);
  linked from /tours/. HD from R2 `videos/<tour id>-{1080,720}.mp4`, never YouTube (embeds start on Auto/240p).
- All 11 tours on R2 (uploaded by `scratch/2026-10-24/r2_tours.py`; 1 part at a time, 8 MB, after parallel uploads
  dropped on this link). Tested desktop (1080) and phone (720): auto-next, arrows, space, wrap, list after last; 0 errors.
- Home page fly-through tab links it: "▶ Play all 11 flyovers…" (dev ed1500e4), above the tours button.
- USB stick for TVs: `scratch/2026-10-25/usb_combined.sh` builds T7 `Presentation-2026-10-24/USB/Berkeley flyovers - all 11.mp4`
  (H.264 1080p 29.97 + AAC, chapters per flyover; FAT32-safe under 4 GB).
- The T7-2025 unmounted on its own twice (10-24, 10-25): check the cable/hub.
- Offline backup for presentations: T7 `Berkeley-Tours/Presentation-2026-10-24/` = the 11 at 1080p +
  `Berkeley flyovers - play all.m3u` (VLC).

## 2026-10-24 — Tours in the site menu + a tours button (DEPLOYED: main 01c84782 pushed by John)

- `scripts/site_nav.py` menu: Housing · Berkeley · Learn · **Tours** (-> `tours/`) on all 18 menu pages; narrow-screen
  sizes at 480 px and 360 px keep it on one line down to 320 px. The tours page itself stays menu-free (full-screen).
- Fly-through tab: "All tours, with map and Street View" is now a `hero-cta` button under the intro; intro says 11 flights.

## 2026-10-24 — Elmwood flyover SELF-HOSTED on R2 (DEPLOYED: main 8a8e2930 pushed by John)

- R2 `berkeleybuild-pdf` bucket, new `videos/` prefix: `elmwood-orbit-1080.mp4` (132,587,774 B, sha256 71fdbe8b…)
  and `-720.mp4` (64,960,205 B, sha256 e5f1453f…), the T7 web encodes of `New/Elmwood/7story-orbit.m4v`. Served from
  the r2.dev public URL with range requests (206). r2.dev is rate-limited by Cloudflare; a custom domain on the
  bucket (Cloudflare dashboard, John) is the production fix if traffic grows.
- Home page: `data-mp4` on the facade -> `<video>` (1080p unless the screen's short side < 600 px), native loop,
  click-to-play poster kept, "Watch on YouTube" link. /tours/ Street View player still uses YouTube.

## 2026-10-24 — DEPLOYED: Elmwood loop keeps its quality (main 416bf963 pushed by John)

- `86d731cb`: the playlist loop (`loop=1&playlist=<id>`) reloaded the video each pass and reset quality to Auto/240p.
  Now IFrame API `ENDED -> seekTo(0)`; a headless test held 1080p across loops. The first play still opens on Auto;
  only R2 self-hosting (paused; T7 encodes or a YouTube download) opens in HD with no gear click.
- Gate: all checks passed; John pushed 14965b5f..416bf963.

## 2026-10-24 — DEPLOYED: Elmwood flyover loops; 2555 College completed (main 14965b5f pushed by John)

- Home-page Elmwood video loops (`cab8e6bf`): opt-in `data-loop` on a `.vfacade` adds `&loop=1&playlist=<id>`
  to the click-built YouTube embed; the other flyovers are unchanged. /tours/ (streetview.html) does not loop.
- `geometry.kml`: 2555 College Ave Under Construction -> **Completed** (John confirmed; `fd1b5d1d`, docs/ copy republished).
- `scripts/deploy.sh` gate: all checks passed; John pushed 3fc7e2a4..14965b5f.
- Sidewalks per block (scratch only, nothing in the DB): `scratch/2026-10-24/sidewalks/` -> 1,197-block profile from
  the 2013 tree survey (width, damage, overhead wires), curb ramps, 311, OSM, UUD share, wood poles.

## 2026-10-24 — Elmwood tour: College orbit, print labels, "5 stories" attribution fixed

- **Orbit** (`scripts/tours/gen_orbit_tour.py` → `kml/tours/elmwood-orbit.kml`): orbits only the 8 College (C-E)
  FUTURE sites (`--zone`), 30 ft lower (250 ft; end 230 ft), opens 250 m from the Wells Fargo lot (was 372 m).
- **Attribution fixed (John: "yes, fix the labels").** 5 stories on College is the **Planning Commission's** 2026-05-06
  recommendation, not staff's: staff's Option 1A gave the C-E Mixed-Use Opportunity Areas 4 stories / 48 ft and the PC
  added a floor (`data/raw/czu/2026-05-06_pc4__FINAL_minutes.ocr.txt`; staff report Table 2). Labels now read
  "Planning Comm. 5"; the folder is "College at 5 stories (Planning Commission, May 2026)". Geometry and
  `opportunity_sites_summary.json` byte-identical; text only. Pre-fix copies in `scratch/2026-10-23_print/`.
- **Print** (24 × 45½ in at 180 dpi from GE's 8192 × 4320 save): label files at 2.5× scale,
  `scratch/2026-10-23_print/elmwood-labels-print.kmz` and `…-print-7story.kmz` (7-story labels only). GE draws labels at
  screen pixel size in a large save, so the normal labels print ~6 pt. Turn the GE grid off (it drew the white lines).
- **On the site (dev, not deployed):** YouTube `__a4dfxvO3Y` (185.0 s = `elmwood-orbit.kml` 184.9 s, the 7-story
  folder) is the 10th card on `/tours/` as "Elmwood Future At Seven Base Stories" (John's title), with a synced
  Street View timeline. Catalog entry in `docs/tours.json` has no package (flown on the Elmwood layers, not
  geometry.kml) and `hypothetical: true`. Not added to the home page's flyover list (its legend says stage colors).
  **Deployed: main `63730bd6`, pushed by John 2026-10-24** (origin/main 8bf041d6 → 63730bd6; all gate checks PASS; also
  carries the 10-20 phones fix `0feed358` and `docs/methodology/affordable_housing_definition.md`).
  Held out of the deploy: an uncommitted 10-21 edit to `kml/geometry/geometry.kml` (2555 College description
  "Under Construction" → "Completed"; style was already Completed); stashed for the gate, restored, still uncommitted.
- **Option 1B check DONE** (`docs/audit/2026-10-24_elmwood_option1b_parcel_check.md`; script + CSV in
  `scratch/2026-10-24_corners/`): measured from assessor polygons and City centerlines, all 36 C-E parcels. 3 meet all
  five tests alone (2887 College, 2701 Webster, 2901 College); with 2709 Webster + 2999 College (aggregated with 2701)
  that is exactly the City's 1B map (staff presentation slide 16, 1.0 ac; ours 0.96). The PC adopted that map 6-2.
  It replaces the 09-23 check (wrong corners, wrong depths). **Tour sites NOT on the adopted map:** Wells Fargo lot
  (1A only, 5,750 sf), 2942 College, both "lot behind 2900 College" sites. Labels/captions not yet changed (John's call).
- **Flyover lists made 11 and 11 (dev `867e52a9`; deployed: main `3fc7e2a4` pushed by John 2026-10-24).** Live before:
  home page 10 videos (incl. Kennedy `9t5bdNZwhFA`, no Elmwood); /tours/ 10 cards (incl. Elmwood, no Kennedy: its catalog
  entry was an `unsourced-` placeholder). Now: Elmwood on the home page (caption: hypothetical; 4 of 8 sites on the 1B
  map); Kennedy on /tours/ from `kml/tours/panoramic-kennedy-legacy-slow20.kml` (407.6 s = video 408 s; camera unchanged
  since upload). geometry.kml 2555 College edit held out again, restored identical.
  Prototype: College block faces have ROW ≈ 60 ft, curb-to-curb 36 ft (City pavement layer), sidewalk ≈ 11–13 ft/side.

## 2026-10-24 — Elmwood video self-hosting on R2 (DONE: superseded by the 2026-10-26 all-11 R2 entry above)
- The Elmwood 1080/720 encodes made here were uploaded to R2 `videos/elmwood-orbit-{1080,720}.mp4` by a later session (2026-10-24) and are live on the home page, the play-all page and Street View (main 55281184, 4730b67c). Checked 2026-10-28: both return 200 from docs.berkeleybuild.com.

## 2026-10-24 — Elmwood block-face table (prototype, scratch)

- `scratch/2026-10-24_blockfaces/build_block_faces.py` → `elmwood_block_faces.{csv,tsv,geojson}`: 81 Elmwood blocks →
  409 faces (block × street segment, CB-/SG- canon ids; 98% of block perimeter assigned), 25.4 mi of block face.
  Per face: length, sidewalk (geometric est. + 2013 street-tree survey walk/strip widths), HV/LV overhead wires (tree
  survey), wood/metal poles, Underground Utility District frontage, laterals, sewer/water/storm mains, PCI, addresses.
- New raw pull (uncommitted): `data/raw/berkeley_gis/city_trees_2013_elmwood_bbox_2026-10-24.geojson` (6,355 = server
  count; Parks/Trees/MapServer/0). Checks: geometric sidewalk − surveyed (walk+strip) median +2.0 ft (IQR −0.5 to +4.8);
  tree-survey HV wires vs wood poles agree on 300/343 faces. Laterals carry no material/date (~0% filled).
- Elmwood video on YouTube tops out at 480p though the T7 render (`New/Elmwood/7story-orbit.m4v`) is 1080p: HD still
  processing, or a downsized upload. John to check YouTube Studio; a re-upload needs the new ID swapped on the site.

## 2026-10-23 — Affordable definition DECIDED (John); fee tracking started

`docs/methodology/affordable_housing_definition.md`: legally binding cap on rent AND income at <=120% AMI; tiers by statutory
cutoffs (<=30/50/80/120%); excluded: APR-assumed ADUs, rent control, naturally affordable, UC. **Fee-paying projects are
tracked as money, not units** (John: follow the fee-vs-units trend and whether the fee funded units elsewhere). Source
found: HHCS **Inclusionary Housing Program Annual Report FY25** (Council 2025-10-28 Item 34; copy in
`data/raw/city_reports/`, sha256 b4b362ae...): per-project ordinance (AHMF/IHO), units, BMR units, fee estimate; AHMF
revenue FY21 $3.1M, FY22 $16.2M, FY23 $14.2M, FY24 $10.7M, FY25 $0.83M; BMR program 605 units / 61 properties.
Parsed to `scratch/2026-10-23_ahmf/fy25_fee_pipeline.csv` (23 rows, $22.6M; 20 matched to v4, 3 not: 1685 Shattuck/2109
Virginia, 1950 University 599u, 3020 San Pablo). **Next:** earlier annual reports (Council agenda archive), a fee ledger
design for John, then the use side (HTF awards in funding_ledger).
**Fund 120 (AHMF) from the audited ACFRs** (FY2023-25 in `data/raw/city_reports/`; table
`scratch/2026-10-23_ahmf/fund120_by_year.csv`): revenue matches HHCS exactly; FY23-25 collected $25.8M, spent $16.5M,
balance $53.3M at 2025-06-30; FY25 budgeted $31.1M, spent $3.0M; FY25 opening $55.46M != FY24 close $42.99M (unexplained).
Pre-FY2023 ACFRs not online (Wayback empty): records request or EMMA. No earlier HHCS inclusionary report found.
**CPRA drafted (not sent):** `notes/2026-10-23_cpra_affordable_fee_and_bmr.md` — Request 1 (ACFRs FY16-22, Gov Code
66006 reports, Fund 120 ledger by payee/project, the FY24->FY25 balance gap, earlier BMR reports); Request 2 (AHCP/fee
tracker by project + developer, HTF awards by funding source, BMR portfolio with recording numbers, monitoring/rent
rolls redacted). Gmail checked 2026-10-23: no NextRequest mail since 09-25; no request filed since the 10-01 backlog.

---

## 2026-10-21 — Affordability gap: lists built, first three projects read (proposals await John)

Entitled 2016-2025 (v4): 9,439 u / 344 projects; city APR A2 2018-2025: 10,277 entitled, 4,022 built (v4 4,122). v4
tiers cover 20 entitled / 3 completed projects only. Harvest lists (oracle used ONLY to rank):
`scratch/2026-10-21_affordability_gap/` affordability_gap_list (79 entitled 5+u, APR claims 1,154 restricted) and
completed_gap_list (47; 463 = all of the APR's completed restricted units). Fetched 6 approval docs (159 MB,
`fetch_manifest.csv`; `fetch_affordability_statements.py` gained `--out`); attachment lists for PLN2019-0059,
ZP2021-0191, ZP2017-0108, DRCP2017-0013 -> `data/raw/accela_attachments/attachments_2026-10-21.jsonl` (PLN2019-0059's
grid listed each of 37 files twice: check the pager). **Proposed (not in the ledger):** `proposed_affordability_rulings.csv`
— 1750 Sacramento 85/163/133 ELI/VLI/LI (approval letter p.2 + condition 46); 2001 Ashby 25/28/33 and 2012 Berkeley Way
53 ELI NEED AN AMI->TIER RULE (statutory cutoffs <=30/50/80/120%); Berkeley Way BRIDGE 88 held (split unstated; next:
CTCAC staff report CA-2019-542). Finding: the city's APR folds ELI into VLI and counted 2001 Ashby's 60% AMI units as VLI.
Open: John approves rows + the AMI rule; upload the 6 PDFs to R2 `affordability_forms/`.

---

## 2026-10-21 — Site redesign made LIVE on dev (`db074c6a`); DEPLOYED main `8bf041d6`

index.html is now the redesign (composer scratch/2026-10-21_site_next/make_live.py, one-time; old page saved as
scratch/2026-10-21_site_next/index.before_redesign.html). Generated blocks: pipeline_headline + pipeline_animation
(new title-as-button template), site_numbers, legend, flyovers (verbatim in `.nx-fly`). `scripts/site_nav.py` writes
the Housing/Berkeley/Learn menu into 18 pages (not maps/, map.html, tours/); re-run after any page generator; gate
checks it. Pre-existing phone overflow (not the menu): players.html 499px, pipeline-state.html 437, curriculum 429.

### Earlier: review pages

John chose the combination: flyover + two-number headline first, then tabs (▶ Play the pipeline · 🎥 Fly through · 🗺
Map · 🕸 Who's building · 📊 Data & methods), title-as-button player with the self-drawing layer chart + monthly bars
first, grid folded; Mayor report stays on Housing; a three-word menu Housing / Berkeley / Learn; hubs berkeley.html
(Snapshot, Berkeley 2050, the five maps) and learn.html (curriculum, reporters/data journalism, methodology, Datasette,
NICAR, archive, reading). Builder `scratch/2026-10-21_site_next/build_next.py` LIFTS the generated pieces from
docs/index.html (site_numbers, legend, 10 flyovers, Mayor block, facade script) and reads PA.payload(); writes
docs/index-next.html, docs/berkeley.html, docs/learn.html + docs/img/next/{map,players}_preview.jpg (UNTRACKED: deploy.sh
skips them). Verified desktop + phone, every tab, hash links (#play #fly #map #players #data), no errors. Next on
approval: make the generator write the new player into index.html, swap index-next -> index.html, add the menu to the
other pages, deploy gate checks for the hubs. Later: interlink the Mayor report and the Snapshot (John).

---

## 2026-10-20 — Inactive-entitlement rule changed (`c634985a`) + home page edits; DEPLOYED main `a391e846`

**Rule (John):** Entitled but Inactive = approved 36+ months ago, no BP issued, AND no event on any of the project's
own records in 36 months. 12 projects / 764 u -> Entitled (2800 Telegraph among them); inactive 118/1,897 -> 106/1,133.
Animation applies it in days (frame = month's last day; last frame = today) so its final frame == Explorer. Still
open: link sweep building-permit applications (B2025-05618) to projects; flyover KML labels refresh at the next
geometry rebuild.

### Earlier the same day: home page edits; 2800 Telegraph status question

Animation moved under "Fly through Berkeley's future, street by street" (ANCHOR comment in index.html; the generator
moves the block there), autoplays once in view (not under prefers-reduced-motion), "Replay". Legend: "Where each
flyover project stands", count bigger/bolder, one "Stalled or left" label (it overprinted). Map link "See the map of
every project's status". **2800 Telegraph (ZP2022-0107)** shows "Entitled but Inactive"/stalled everywhere, but has a
BP application B2025-05618 (Dec 2025, 18 units, under review), demo permit B2026-00307 (Jan 2026), DRCF2026-0003 (May
2026, linked). The inactive rule = entitled 36+ months with no ISSUED BP; it ignores later activity. 12 of the 118
inactive projects (764 u) have activity on their own linked records in the last 36 months; sweep BPs are not linked to
projects (address matching too noisy: breakers, PG&E work). Rule change + flyover KML label refresh await John.

---

## 2026-10-20 — Home-page pipeline animation DEPLOYED (main `4431a939`; "Completed, all records" `2a86792d`)

`scripts/viz/pipeline_animation.py` (+ `pipeline_animation_template.html`) writes the BEGIN/END pipeline_animation block
under the yearly completions table; refuses a last frame != Explorer stages; deploy_gate checks its stamp; WEBSITE_GUIDE
refresh playbook lists it after site_numbers.py. Title "Play Berkeley's whole housing pipeline, month by month" (John).
Desktop + phone verified (no errors, no sideways scroll). John pushed main `4431a939` (with the UC beds fix and the
refreshed public DB). Hosted Datasette DEPLOYED 2026-10-20 (John, flyctl): berkeley-housing.fly.dev serves 1,551 projects, H015 present. Status refresh of the 293 open permits
running (scratch/2026-10-20_status_refresh/); CPRA draft `notes/2026-10-20_cpra_draft_bp_refresh_2.md` for John to file.

## 2026-10-20 — Home-page pipeline animation: PROTOTYPE in scratch (superseded by the entry above)

`scratch/2026-10-20_pipeline_viz/` (build.py + template.html -> pipeline_waffle.html): every private project as a
waffle (1 square = 10 homes), monthly from Jan 2018 (John), 5th/6th RHNA cycle boundary at the 2022-06-30 credit date,
stages incl. "permitted, not started" (BP issued, no inspection recorded). Build asserts the final frame == the
Explorer data's stages (all 8 match). Permit -> first inspection: median 1.0 mo (1-4u, n=808), 1.4 mo (5+u, n=44),
p90 ~5 mo; now 73 projects / 206 units permitted with no inspection (42 projects >2 yrs, 51 units, mostly ADUs);
22% of completions have NO inspection records (harvest gap) -> started at the permit date. Open: Explorer's "UC beds
still to come" FIXED (`e0b49d8b`, beds 4,238; UC_BEDS derived 5,010). History chart flipped (pre-app bottom) with
green = completed in the trailing 12 months (John: option 2), shown Jan 2019 .. feed end 2026-06-26 only. Next: John's
review, then a generated home-page block. Added: year markers in the grid's completed block; a 12-month bar strip
(completions by month, months after the feed end lighter, "partial"). **NextRequest checked 2026-10-20:** nothing new
since 26-2321 (Sep 4); every 2026 request logged; NO permit-data request pending -> the feed stops at 2026-07-07.
Recent finals could come from a harvest: 293 master new-unit permits (1,292 units) issued but not finaled in v4; the
Accela inspection harvest after 07-07 covered only 120 records; the Building date-range sweep reaches 2026-09-21.

---

## 2026-10-20 — Datasette regenerated (`4fa4633a`); notebook survey after the swap

Datasette rebuilt from v4 1591bcbd: 1,551 projects (fly instance still serves the March build: **John runs `cd
datasette-deploy && flyctl deploy`**); public mirror docs/data/berkeley_housing_public.db refreshed (goes out with the
next site deploy). **Notebook run (scratch/2026-10-20_notebooks/):** curriculum JN00-0h, JN2, JN7, FIN1, press case
file, explore, JN-BerkeleyOpenData, DEMO colab PASS. **Curriculum JN1 FAILS locally: PERMIT_GLOB
`BP_Annual Permit Report-*.xlsx` now matches the three 2026-07-07 CPRA reruns too** (tracked in git, so every clone
fails): 32,897 unique permits != 30,764; JN3/4/5/6a/6b fail downstream. Fix: name the two course files (pinned by
SHA-256, as JN-A does), not a pattern. **JN8:** bootstrap calls `sys` without importing it (NameError, local runs).
**FIXED (John: yes):** all 16 curriculum notebooks with the pattern now name + checksum the two files; JN8 imports
sys; all 17 execute (JN1 30,764 again); R2 copies for Colab match. Same pattern still in `scripts/build_v2/build_s9.py`
(v3 S9). **DEMO_apr_vs_hcd.ipynb** reads the archived v2 path: retire to archive/ or re-point to v4 (open).

---

## 2026-10-20 — Site numbers: one definition of "in the pipeline" (`55f483c1`; DEPLOYED main `02378d6a`)

The export (`export_explorer_data_v4.py`) writes `in_pipeline` (pre_application, in_review, entitled,
under_construction, stale) and `left_pipeline` (withdrawn, denied, void) on every project; home page
(`site_numbers.py`), Explorer and Snapshot (`build_report.py`, was hand-typed 11,222) all read it: **11,442 units**
(private). Before: home 13,456 (counted withdrawn/denied/void), Explorer "Private Units" 18,424 (every stage incl.
completed). Explorer stage chart was EMPTY since the v4 cutover (keyed on raw `in_review` vs label `Under Review`);
now page labels, private only. Legend caption says its counts are the 195 flyover buildings. Explorer data
regenerated from v4 1591bcbd (1,551 projects). All deploy-gate checks PASS; John pushed main `02378d6a` (also retires the July v2 public DB from the site and publishes docs/data/blocks/). Datasette not yet
regenerated. Scratch: deleted 9 superseded rebuild folders (7.3 GB, DB copies + logs only); kept 09-07, 09-09,
10-01_bp_capdetail (analysis/harvest) and the 5 folders code refers to.

---

## 2026-10-13 — SWAPPED: live v4 = the address-canon build (John relocked)

Live `databases/berkeley_housing_v4.db` = `scratch/2026-10-13_rebuild/chain_head` (fresh chain rebuild from committed
`a482957b`): sha256 **1591bcbd2d3a38ae…**, mode r--r--r--, integrity ok. 1,551 projects (was 1,554), 1,182 structures
(identical), 1,720 project_parcels (+148 condo unit parcels), H015 1817 Carleton present (3 units reported, completed).
Snapshot of the prior live: `databases/keep_snapshot_2026-10-13_pre-address-canon.db` (sha 6110324d…, byte-identical
to the old live). **Next:** rerun gates keyed to the v4 sha (JN-Feasibility baseline append still awaits John), then
regenerate the Explorer export / site_numbers / Datasette from the new v4; then re-point JN-M `_street` and
`middle_housing_tracker.norm_addr` at the canon.
**Gates rerun on the new live (scratch/2026-10-13_gates/, each notebook also run against the pre-swap snapshot to
attribute):** PASS: JN-A conservation, JN-E, JN-J, JN-K, JN-M. **Already failing before the swap (identical pre/live,
baselines older than the 10-07 live):** JN-I (housing masters 1183->1178, review median 200.5->202), JN-N (labelled
projects 1446->1431, stories/height coverage up), JN-L density_bonus_projects 97->104. **Moved BY the swap -- all one
cause, the +148 condo unit parcels:** 2747 San Pablo (UP2006-0109, 41u) now finds its 39 unit parcels in the assessor:
JN-MeasureU new construction 46->47 projects / 3,111->3,152 units; JN-L assessor_matched 885->887, tracked Imps
$1,615->$1,647M; JN-Feasibility calibration cost_factor 0.855->0.774 (half from 2747 San Pablo's land $0 -> $7.96M,
the summed unit-parcel land, half from 2597 Telegraph now ZP2015-0018 with both parcels, land $1.07M -> $2.21M).
**Open for John:** is summed condo unit-parcel land a fair land cost for the feasibility fit (it is resale-allocated, not
the lot's price)? No baselines appended. JN-Feasibility must execute from the repo root (relative taxparcels path).

---

## 2026-10-13 — v2 cleanup: last v2 readers retired (`07491c49`); one public file left for John

**Migration state:** every publisher reads v4 (Explorer, APR, Datasette + public mirror, pipeline-state, players, tours,
JN-J/K/L/N/MeasureU); v2 archived 2026-10-07. Retired today: `scripts/apr_hcd.py` (v2-only `v_projects_flat`) and
`experiments/.../harvest_affordability.py` -> `scripts/superseded/`; `harvest_plansets.load_v4()` dedups against v4
`documents` (it pointed at the deleted v2 path, and harvest_by_record/accela_grid/JN-H import it). Datasette README row
table now WRITTEN by `gen_datasette_dbs.py` (said 1,544 projects; the build has 1,554). WEBSITE_GUIDE + CLAUDE.md
"where to look" now say v4 serves. **For John (my commands were blocked):** `git rm --cached
docs/data/berkeley_housing_v2_public.db` (the July v2 copy, still served at berkeleybuild.com/data/) + change the
`.gitignore` line 141 exception to `berkeley_housing_public.db`; the next `deploy.sh` mirror then removes it from main.
**Left on purpose:** `docs/tours.json` "labels_source: v2" is TRUE for the published geometry.kml (rendered 2026-08-29)
-> regenerate labels from v4 at the next geometry rebuild (with the stories reminder). Legacy v1/v2 notebooks
(MASTER_ANALYSIS, 04_reporting/*, 05_feasibility/F1) = cutover decision #2, still open.
**Address matching survey:** the site's ONE visitor address input is Explorer #projectSearch (raw substring,
`explorer.js:981`). Private matchers in live scripts: `block_density_index._street` (JN-M) and
`middle_housing_tracker.norm_addr` (strips PATH/WALK, no ordinal fold). Proposal sent to the address session
(berkeley-data-44): re-point both at the canon with an old-vs-new diff; one folding table generated from `address.py`, used
by the Explorer and the WASM app, with a Python/JS parity test over the 62,226 address points.
**Re-point HELD -- the canon has two gaps (read-only diffs, scratch/2026-10-13_address_canon/):** (1) tails
'BERKELEY CA 94705 United States' / ', Berkeley CA' survive into the street key: 7,137 v4 event addresses (12,603
events, Accela list dump + Rent Board), 6,424 of which match an existing key once stripped; (2) unit designators after
the street type stay in the street ('UNIVERSITY AVE  3' -> 'university 3', 'HASKELL St, Rear'): re-pointing JN-M now
drops University 211->180 and Telegraph 152->99 parcels. Fix the canon first (John's approval; coordinate with
berkeley-data-44), then re-point both scripts, then the Explorer search (44 agreed: JSON tables for JS only; the WASM
app runs the byte-identical address.py).
**Canon change PROPOSED (scratch/2026-10-13_address_canon/canon_proposed.py; 42/42 cases; 44 handed it to me):**
cut at the first comma; strip city/state/zip/country tails (never California St); cut after the last street-type token
(units/notes go; with no type, unit words go); tens ordinals (SIXTY-SIXTH -> 66th); MLK shorthand -> 'martin luther king
jr'; half-addresses kept (2765.5, assessor 'ST 1/2'); a type word that IS the name stays (Terrace Walk). measure.py:
v4 event addresses in the City address list 56,118 -> 69,667 of 71,891 (+13,549, lost 0); assessor situs 25,055 ->
27,103 (lost 0); no new two-street key collisions (still the 6 Ct/Rd, Av/Bl ones). JN-M corridors +1/+2 (unnumbered
situs); middle-housing join unchanged. NEEDS John + a scratch chain rebuild diff (build_structures/build_projects key on it).
  On commit (44's requirement): rerun `scripts/build_address_block_lookup.py` IN THE SAME COMMIT (refreshes the SHA-checked
  copy docs/data/blocks/address.py + the lookup's street keys); its gates must pass; diff address_block_lookup.csv on
  (house_number, street, block_id): expect street-key changes only, no block changes.
**John APPROVED the canon change (2026-10-13). In the WORKING TREE, uncommitted:** `housing_rules/address.py` (new
normalize_address) + `test_address.py` (42 cases); all housing_rules tests pass ('1353 Berkeley' stays unusable).
**Scratch rebuild** `scratch/2026-10-13_rebuild/chain` (sha 8199fc9b): all JN gates PASS (structural gate: events and
counted completions identical to live). Diff vs live (`diff_builds.py`): address keys 31,906 -> 30,052; structures
identical (37 address texts); projects 1,554 -> 1,550: ZP2015-0018 (2597 Telegraph, 10u) and ZP2020-0075 (2980
College, 4u) now JOIN their buildings (completed); DRCP2017-0005 attaches to ZP2017-0039 (same 10 townhouses);
1817 Carleton A/B/C (ZCBP2015-1530/31/32, three houses on three parcels, B2015-04179/81/82) now group under
ZP2014-0058 (filed 2014) and drop by P1b -- live already lost 1530 and showed 31/32 as in_review: a P1b gap the
canon exposes -> needs a project ruling (John). project_parcels +147 = condo unit parcels (2747 San Pablo 39,
Shattuck Lofts 26, University Lofts 29), none lost. Units 17,918 -> 17,902 (double counts removed); completed 902 = 902.
**Model read of the 2,224 still-unmatched addresses SUBMITTED** (`scripts/llm_address_resolve.py`, batch
msgbatch_01Gry23TKF3njstgeSo8Gbj3): choice from City-list candidates or a stated address verbatim in the record AND in
the list; evidence -> data/derived/address_resolution_evidence_<date>.json.
**Multi-city address design:** `notes/2026-10-13_canonical_address_system_multi_city.md`.
**1817 Carleton RULED (John): H015 in historic_projects.csv** (3 units, completed, completion date to harvest);
scratch build re-run (projects+views): 1,551 projects, H015 completed / 3 units reported (`72085d26`).
**Model read COLLECTED** (evidence `address_resolution_evidence_2026-10-13.json` + `...-13b.json` retry of 534
empty-output answers; 2,223 of 2,224 read): **267 addresses (817 events) resolved to a City address** (Northgate -> North
Gate Ave, Dwight Cres -> Dwight Crescent, 'Los Angels', unit/half forms); 8 by an address stated verbatim in the record;
**276 (2,079 events) are SAME PARCEL, OTHER ADDRESS** (corner lots, campuses) -> a parcel match only, never an address
match; **1,672 (10,905 events) not in the City list** -> stay unmatched with provenance. 363 picks failed verification
(outside the candidates, or a stated address not verbatim / not in the list) and were dropped. Not used by the build
yet (a separate gated step). Canon-table candidates the reading surfaced: Cres/Crescent, Northgate/North Gate,
directional prefixes (N Valley St is a real name).

---

## 2026-10-13 — Address → city-block lookup built (scratch); block canon with stable IDs; index re-keyed

**Nothing existed:** no address→ or parcel→city-block table in any DB, `data/`, `scratch/`, git history or past
sessions. The only one ever made was the August ADU table, on Census blocks (`scratch/2026-08-02/adu_by_block.csv`).
**Block canon** `scripts/housing_rules/blocks.py` (`load_city_blocks()`): filter 0.1–1000 ac, not the old 0.2–60. That
filter dropped the UC campus (177 ac), the Aquatic Park waterfront (107 ac) and small triangular blocks that carry
addresses, and it adds **68 EDGE blocks**. The City layer is street-ENCLOSED land only, so the lots between the last street
and the city limit had no polygon (4% of address points). Edge = city land (Census outline, used ONLY for the line) −
the layer's envelope − blocks. IDs = `CB-` + 8 hex of the centroid hash; a registry carries them forward on re-fetch (99.3%
survive a 3 m re-digitising; `test_blocks.py`). **1,129 enclosed + 68 edge = 1,197.**
**`city_block_index.py` re-keyed** through the canon: all 1,119 old blocks map 1:1 with identical values;
**B0210 (Acheson) → `CB-27b08582`**; crosswalk `scratch/2026-10-13_address_blocks/legacy_block_id_crosswalk.csv`.
**Lookup** (`scratch/2026-10-13_address_blocks/`): 62,226 points → 62,064 inside + 102 nearest (≤30 m) + 60 none; 31,982
street addresses. The spot checks pass: 1951 Shattuck = 2108 Berkeley Way, all four Acheson buildings on one block, hills.
**Address canon fix (UNCOMMITTED, needs John):** `normalize_address` now folds the City layer's two-letter types (AV, BL,
TE, CI, WK, HW, CM, PA). 19,169 `AV` points had been keying as `benvenue av`. It folds, never strips: Rose Walk ≠ Rose St.
Effect on v4's 71,891 event addresses: 1 changes (`1622 Scenic Av` now matches `Scenic Ave`).
**Later the same day (John: yes to all three, then Phase C).** Canon fix committed `089c3f0a`.
**Published (dev; goes live when John pushes main):** `scripts/build_address_block_lookup.py` → `docs/data/blocks/`:
`address_block_lookup.csv` (31,982 addresses: block + street SEGMENT, e.g. "2800 block of Benvenue Ave, Stuart St to
Russell St"; 99.5% have a segment), `parcel_block_lookup.csv` (29,134 APNs: 28,979 inside + 101 nearest + 50 none + 4 no
coordinates; median 24 parcels per enclosed block vs the audit's ~25), `city_blocks.geojson`, `street_segments.geojson`, and a
verbatim, SHA-checked copy of the address canon for the browser build. The registry and crosswalk are in `data/reference/`.
**App** `apps/block_units.py` reads v4's `berkeley_housing_public.db` (not v2) and has an address box
(`?address=` makes a shareable link). It places projects by parcel (1,511), coordinates (3) or address (23); 17 cannot be
placed, most of them unnumbered `0 Latham Ln`-style placeholders.
**Findings:** (a) **2012 Berkeley Way (142 completed units) has no parcel and no coordinates in v4's public DB**, and the
City address list has no 2012, so it is off the block map. (b) Canon gaps (city/zip tails, unit designators, ordinals above
tenth such as SIXTY-SIXTH, MLK shorthand) were measured by peer session berkeley-data-06 (6,424 new v4 matches). The peer
owns the proposal, which needs John's approval: it changes the next chain rebuild. Until then `parse_address()` in the app
handles these cases for typed input. **Done:** the canon change landed (`a482957b`, peer session) and `parse_address()` now only reads
the typed street type (Ct vs Rd); projects placed by address 24, unplaced 16 (SIXTY-SIXTH now matches).
**Open:** John runs `uvx marimo run --sandbox apps/block_units.py` to look at it (rendered headless only; not checked in a
browser); push main to publish `docs/data/blocks/`.

---

## 2026-10-03 — Flyovers with a map and Street View LIVE (berkeleybuild.com/tours/); Shattuck drawings LIVE

**/tours/** (`scripts/tours/build_tour_map_gallery.py` → `docs/tours/index.html`): all nine YouTube tours on one map
(routes draw themselves; hero loop; posters chosen from the T7 masters → `docs/img/tourposters/`). The home page's
"corridor by corridor" button opens it. **Tour pages** (`docs/tours/streetview.html?tour=<id>`): the YouTube flyover
(Planned) beside embedded Google Street View (Today), with a MapLibre map (OpenFreeMap Liberty, no key) inset in the video
corner, turned so the direction of travel points up. Timelines: `scripts/tours/tour_timeline.py` → `docs/tours/streetview/`
— it REFUSES a tour whose schedule does not match its recording (Movie Maker renders match within 0.5 s). Street View key:
Google Cloud project `berkeleybuild-maps`, Maps Embed API only, restricted to berkeleybuild.com + localhost:8765 (no charge).
**Shattuck N-S** = `Shattuck-centerline-flight-with-2190-and-2276-orbits.kml` (June video X0IMsbbhjGk, a live SCREEN
recording, not Movie Maker): published with a 3.5 s offset, marked approximate. tours.json durations corrected
(telegraph 215.7 s, shattuck-s2n-path 470.5 s); `build_tours_manifest.py` lags the hand-edited catalog — do not rerun blind.
**Shattuck drawings** (`docs/maps/shattuck-{cross-section,plan}.svg`, `scripts/infrastructure/draw_shattuck_*.py`).
**Open:** (1) re-record Shattuck N-S with Movie Maker for exact sync (headroom check first); (2) the "stories" reminder
below still stands at the next tour RE-RENDER.

---

## 2026-10-02 — Berkeley Snapshot LIVE (berkeleybuild.com/berkeley-snapshot-2026-10.html); home page reworked

**Snapshot** (`scripts/snapshot/`: pull_sources.py pins sources by SHA-256; derive.py → `docs/data/snapshot/`; build_report.py
renders): 19 sections in the outline people → businesses → ideas → infrastructure → dangers → institutions → money →
innovations; 14 findings. Added 2026-10-01/02: Businesses (license data), "A city of ideas" (Nobels, rankings, Cal's 246
Olympic medals / 126 gold = more golds than all but 13 nations), Innovations; student beds counted INSIDE Berkeley only
(~9,800 = UC 8,968 by building from the 2021 LRDP Draft EIR Table 5.12-5 + Anchor House, plus Bowles 188 and I-House ~600;
the State Auditor's 11,621 includes Albany/Emeryville — not used); "Who is poor in Berkeley" (ACS B14006/B17001: ~53% of
the poor are off-campus college students); owner vs renter income (B25119); "Rents below market" from the Rent Board
registry (#26-2375): ~7,200 rent-controlled tenancies 20%+ below new-tenancy rents.
**Home page** (2026-10-02, staged as main 526c3c6, John pushes): Snapshot button replaces the Mayor button (Mayor moved
above the flyovers); stage legend above "What Berkeley actually builds each year"; `site_numbers.py` now also keeps the
Explorer button's project count current. US spelling sweep: story→story in pages, docs, label scripts.
**Open:** (1) at the NEXT TOUR UPDATE remind John — geometry.kml descriptions, tour packages and rendered video labels still
say "stories" (rebuild, don't hand-edit); (2) count of deed-restricted units in completed buildings needs the City's
affordable-housing portfolio list (records request to draft); (3) UC per-building bed list from UC Housing would replace
the 2020 EIR figures; (4) queued separate document: how Measure U fails to fund the right investments.

---

## 2026-09-30 — Repo examination; CLEANUP DEFERRED until the v4 migration completes (John)

**John: wait until the migration to v4 is complete, to be sure we captured the data we need; then clean.** Measured
(read-only): repo 19 GB; disk free 41 → 29 GB over 2026-09-30. `databases/`: 196 DB files, 170 snapshots (5.0 GB; 80
from June; six today at ~200 MB each). `scratch/`: 9.6 GB, 108 dirs, 23 chain-build DB copies (4.3 GB). Root: 21 files
incl. legacy logs/HTML/tar.gz. `scripts/`: 96 top-level .py, both `migration/` and `migrations/`; 104 superseded. Docs:
96 audit memos, 158 notes, 23 methodology. Untracked: 823 Accela sweep files (data/raw/accela/date_range), the funding
PDF text extractions (the ledger's quote check uses them), `corrections/v4/external_projects.csv` (peer's?).
**Proposed for after cutover (not started):** snapshot retention (keep those named in baselines/PROGRESS + last few
per DB; rest copy→verify→Vault), keep only the chain build matching live, scratch older than ~30 days and
unreferenced → Vault, tidy root and scripts/, decide tracking of the sweep files and text extractions, and write the
retention rule into CLAUDE.md. Frees ~12 GB.

Funding ledger: new `city_record_keys` column for the peer's projects join (F006 → PLN2018-0048 Berkeley Way; F026 →
PLN2024-0010 North Berkeley BART); F013/F092 (both BART sites in one row) deliberately unkeyed.

---

## 2026-09-30 — Live v4 32b7ea03 (Jefferson ruling, applicants): JN-E PASS, pages regenerated

Peer swap to `32b7ea03` (baseline 30f: co 4,368, BP 5,273; snapshot `keep_snapshot_2026-09-30_pre-v4-applicants.db`).
JN-E PASS, 0 errors. All five reading rulings now live; O11 resolved. **Audit: ours 4,119 · City 4,022 · +97 · explained
+43 · not yet attributed +54. Home: 4,368 built since 2018.** Nothing pending from this session for the peer.
**John: re-lock v4; deploy.**

---

## 2026-09-30 — Live v4 1aa3c045 (rulings 1–4, names, outlines): JN-E PASS, Audit and home pages regenerated

Peer swap to `1aa3c045` (snapshot of the prior live: `keep_snapshot_2026-09-30_pre-v4-names.db`). JN-E PASS vs baseline
30e (co 4,369, BP 5,274), 0 errors. Findings O08/O09/O10 resolved (applied). **Audit page: ours 4,120 · City 4,022 ·
+98 · explained +44 · not yet attributed +54** (triage re-derived on live). **Home page: 4,369 built since 2018.**
Pending: ruling 5 (2334 Jefferson) in the peer's next cycle (baseline 30f); future rulings handed over in BATCHES (peer
request, agreed). **John to re-lock v4; site deploy = scripts/deploy.sh + push (John).**

---

## 2026-09-30 — Misread sweep · reading rulings now 5 (all John-approved) · RHNA check · audit +55

**Reading rulings (`corrections/v4/reading_rulings.csv`, 5/5):** B2024-05916 1421 Arch (applied, live) · B2017-05275
2501 Telegraph (−4) · B2024-03341 2212 McGee (−2) · B2019-02963 2707 Hillegass (BP −3 only; an electrical permit for a
cottage counted under B2018-00483) · B2018-01255 2334 Jefferson (−1; the house remodel beside its own ADU permit
B2018-01256). The last four apply at the peer session's next rebuild: CO −7 (4,375 → 4,368; 2018–25 4,126 → 4,119), BP
−10 (5,283 → 5,273), structures 182, 1035, 386, 216 removed. The peer appends JN-E baseline **30e** (30d is the
sha-only append for the projects swap). **Misread sweep** (`docs/audit/2026-09-30_misread_sweep.md`): over all 1,188
permits counted as creating units, structured signals (Accela trade-only type; Alteration + no UnitsAdded + credit ==
NumberUnits) flag 89; read one by one, nearly all are real (incl. JADU conversions); the misreading is rare: 5 permits,
15 BP / 12 CO units. **RHNA check** (`docs/audit/2026-09-30_rhna_permit_credit_check.md`): at building grain by FIRST
permit, 6th cycle through 2025 ours 1,938 vs the City's 2,120 (−8.6%); bar stays held until the −182 is named.
**Audit page:** +55 not yet attributed (O08/O09 named). Next: re-derive JN-E + regenerate the Audit and home pages after
the peer's swap; then the 6th-cycle permit match.

---

## 2026-09-30 — Home-page pipeline numbers generated (+ completions per year: ours from v4, with the City's)

**Revised same day (John, option 1):** the first version took completions from the v2 Explorer data, which is
missing older permits and some unit counts (2018–25: 3,453 vs the City's 4,022 and v4's 4,126; e.g. 24 permits
worth 276 units in 2018/2020 are not in v2 at all). Completions now come from **live v4** (the Audit page's count;
4,375 built since 2018, through 2026-06-26), each year shown with the **City's APR figure** beside it and a link to
the Audit. 'Not yet built' (11,222) and the project count (1,095) stay on the Explorer data until cutover. Marker
records the v4 sha too: re-run after every export promotion AND every v4 swap.

First version:

The hero lines were hand-typed on 2026-09-22 ("permit pipeline — 14,659 units", "905 projects") and counted finished
buildings as pipeline. **`scripts/site_numbers.py`** now derives them from `docs/explorer_data.js` (non-UC, as before)
into one marked block of `docs/index.html`: "See Berkeley's permit pipeline — 11,222 units not yet built, 3,724 built
since 2018", "See 1,095 Berkeley building projects", and a row of units completed per year (CO): 2018 73 · 2019 259
· 2020 289 · 2021 312 · 2022 695 · 2023 625 · 2024 612 · 2025 588 · 2026* 271 (through June 26). The block is stamped
with the export's Generated time; **`deploy_gate.py` now fails a deploy whose stamp differs from the served data**
("run scripts/site_numbers.py"). Checked at 1280 and 390 px. These are the v2 Explorer figures; the Audit page's v4
count differs until cutover. **Run `scripts/site_numbers.py` after every export promotion.**

---

## 2026-09-30 — Live v4 swapped by the peer session; JN-E and the Audit page re-derived (+61)

Peer session swapped live v4 to its chain2 build (sha `2b797a33`; snapshot of the prior live:
`keep_snapshot_2026-09-30_pre-v4-lineage-rulings.db`): County lineage, 226 planning events, the ADU building merge
and the 1421 Arch reading ruling. **JN-E gate PASS vs baseline 30c** (co 4,375, BP 5,283, co_gap 353), notebook 0 errors.
**Audit page regenerated from live: ours 4,126 · City 4,022 · +104 · explained +43 · not yet attributed +61.** O07 (1421
Arch) resolved. The +66 triage re-derived on live (scripts saved in `docs/audit/2026-09-30_attributing_the_66/`, Resolver
now on live): +16 permit-no-completion, +44 no City row (27), +10 other rows at parcel, −8 City-only, −1 count
differences. **John to re-lock v4.** Page deploy = merge to main (John).

---

## 2026-09-30 — Reading rulings (new ledger type, John approved) · ADU merge handed to the peer session

**John approved** (1) a ruling row type that overrules a misread permit and (2) merging the two-permit ADU into one
building. **(1) is built (`80da94f`):** `corrections/v4/reading_rulings.csv` + `scripts/v4/reading_rulings.py`
(`apply_reading_rulings`, JN-F §5c right after grounded counts). It applies to EVERY classified event of the permit
(inspections included, so no master flag survives for the structures fold), notes every changed row, halts unless the
live reading matches the one named, halts if the permit is also in grounded_counts, is idempotent, and is pinned
(1/1). `test_reading_rulings` PASS both ways; dry run on live's rows with the real pin changes 3 events. First row:
**B2024-05916 (1421 Arch) new_unit/5 → alteration/0** (Accela: an Electrical Permit). **Reaches live only at the
peer session's next chain rebuild** (standing rule): then CO −5 (2025; 2018–25 event grain 4,131 → 4,126), BP 5,288
→ 5,283, and JN-E needs a new baseline with a −5 waterfall step. **(2) the ADU merge** (B2019-02213 + B2025-03015,
one building, first issuance 2019) is the peer's `structure_rulings`; it is confirming with John directly because
the approval reached it only through this session.

---

## 2026-09-30 — Attributing the +66: every unit assigned to a building (verification in progress)

`docs/audit/2026-09-30_attributing_the_66.md` + triage CSV. Building-level match of our 849 counted completions
against the City's 806 CO rows (Resolver + address canon + identical source APN): totals reconcile (+109); 698
buildings agree, 4 differ only in year. Outside the verified findings: +16 (15 buildings, City reported the permit
but no completion), +49 (28, no City row at all), +10 (9, City rows at the parcel but not this permit), −8 (8 City-
only), −1 net (31 with different counts) = **+66, all assigned, none yet verified**. First reads: 2532 Durant +7
(likely City omission), 1421 Arch +5 and 2501 Telegraph +4 (parent permits not in our data: Accela checks).
The page's +66 stays "not yet attributed" until each case is verified into `audit_findings.csv`.

---

## 2026-09-30 — Audit Findings: the Housing Audit page rebuilt from a findings ledger (dev; not deployed)

**The live page (`berkeleybuild.com/housing-audit.html`, on main) is stale:** it shows the July state (4,229 /
4,099 / +130) and typed prose ("~150u", "zero rows unexplained"). Regenerating the OLD builder today would also
have published 4,380 (co_completions, which since 2026-09-26 runs to July 2026) under a "2018–2025" label.

**Rebuilt:** `corrections/v4/audit_findings.csv` (16 findings: 10 on the City's side incl. the state copy, 6 on
ours; each with side, kind, signed 2018–25 effect, evidence, status, and `verified` date; July findings carried
but NOT counted until re-verified). `scripts/v4/build_audit_page.py` rewritten: ours derived from live v4
(`stage_methods.co_total` per year), the City from the APR mirror (asserted == the baseline's 4,022), findings
rendered from the CSV, and the unattributed remainder shown instead of claimed away.
**Figures: ours 4,131 · City 4,022 · +109 · explained +43 (Overture +44, The Den +40, Poet's Place +41, Step Up +39,
2100 San Pablo −96, Dwight memory care −25) · not yet attributed +66** (2025 +31, 2019 +13, 2020 +10, 2023 +6, 2018
+4, 2022 +2, 2021 +1, 2024 −1). Checked at 1280 and 390 px (no horizontal scroll); deploy gate: all content checks
PASS (only "something is staged" fails, by design outside a deploy).

**Deploying = merging to main (John).** NEXT: attribute the +66 (a per-permit ours-vs-City row match for 2018–25,
like JN-E's reverse triage), then re-verify the four July findings.

---

## 2026-09-30 — Funding ledger APNs re-run through the Resolver

`housing_rules.parcel_lineage.Resolver` (peer session's County-lineage build, read-only:
`scratch/2026-09-30_lineage/chain/berkeley_housing_v4.db`, 5,352 confirmed edges; live v4 does not have them yet).
New column **`apn_source`** (the APN exactly as the source gives it) beside **`apn`** (the CURRENT parcel, or blank):
a retired number never sits in `apn` any more. **56 of 92 rows carry a current APN** (22 resolved from a source APN,
34 by address match confirmed current). Resolver outcomes on source APNs: current 50, split_address_match 3
(Ephesian → BOTH 052-1533-001-04 and -05, the building spans them; Ashby Lofts → 053-1652-006-01), lineage_one 1
(Maudelle Miller Shirek → 053-1591-018-04: 18-5 has no living descendant), split_unresolved 4 (Berkeley Way ×2,
Oxford Plaza; and Ashby Lofts' 2005 row, settled by its 2026 sibling row), apn_unknown 2 (Erna P. Harris
malformed; Oceanview multi-parcel). Multi-parcel applications get no single APN (7 rows).

---

## 2026-09-30 — County parcel lineage: the official split/merge record exists (and fixes two APNs)

**The Alameda County Assessor publishes its parcel lineage** on the same ArcGIS account as the parcels layer:
`Assessor_Office_Deleted_Parcel_List_<year>` (2018–2026) and `Parcels_Inactivated_in_Roll_Year_<year>`
(2005–2027), each a PARENT_APN → CHILD_APN list with the end date. This is the "parcel_crosswalk (prior-APN /
split-merge lineage)" CLAUDE.md lists as the queued durable fix. Query results kept in
`data/raw/county_parcel_lineage/lineage_hits_2026-09-30.json`.

**Resolved (ledger APNs corrected, County evidence on each row):**
- **Maudelle Miller Shirek:** 53-1591-18-3 split 2022-01-17 into 18-4 and 18-5 → **053-1591-018-04** (2925 Adeline
  situs; carries the building's improvements; its 2025 permit says "publicly funded housing"). **My address match
  (014-01) was the corner-lot trap, and so is v4's bootstrap lineage candidate** (`parcel_identifiers`: 018-03 as a
  former identifier of parcel 2844 = 014-01, source 1307, `parcel_lineage_candidates_2026-09-28.csv`). That
  candidate is WRONG per the County; it belongs to the peer session's lineage load.
- **Ashby Lofts:** 53-1652-2 split 2005-11-09 into -4 and -5; -5 and -6 merged 2006-05-23 into **-6-1** (053-1652-006-01).

**Multi-child splits (successors recorded, no single APN assigned):** Ephesian Legacy Court 52-1533-1-3 → 1-4, 1-5
(2023-11-30); Oxford Plaza 57-2035-3-2 → five parcels on pages 2118–2121 (2007); Berkeley Way 57-2053-22-1 →
57-2122-1/-2/-3 (2020). Erna P. Harris: CTCAC's APN is malformed, no County record.

**The Grinnell (Blake, 2527 San Pablo) tax credits: still not found.** Not in CTCAC's list by address, name, or among
SAHA's 9 Alameda County applications of 2019–2026. The City APR names LIHTC for it; unresolved (a CDLAC bond list or a
per-project CTCAC staff report would settle it).

**Proposed next (John):** harvest the County lineage layers for all Berkeley books into a declared v4 build input,
replacing the bootstrap candidates (which the County contradicts at least once).

---

## 2026-09-30 — Funding ledger: state program awards, 2023 Measure O snapshot, APNs (92 rows)

**+20 rows (92).** State awards: **AHSC 2019-20** (SGC list): Maudelle Miller Shirek $22,781,553; **Blake / The
Grinnell $19,072,792** (the award list calls it "Connected Berkeley"; the City's 2020-01-21 AHSC item ties SAHA's
application to 2527 San Pablo; City copy hosted by Berkeleyside, the City URL is gone). **NPLH 2018**: Hope Center
PSH $5,506,779, 1601 Oxford $4,536,499; **NPLH (June 2022)**: People's Park $13,926,261 loan + $2,758,957 grant
(City 2026-05-19 item). **IIG 2019** (HCD list, 2020-06-03): Maudelle Miller Shirek $4,000,000, Blake $3,000,000;
1740 San Pablo IIG $3,087,650 + RCEB $1.5M + 21 BHA project-based vouchers (City 2026-01-20 item). **Measure O
snapshot Sep 2023** (9 rows): The Grinnell $7,266,032, down from $9,125,000 in the 2022 snapshot. Every quote and
amount verified (RCEB stated as "$1.5 million").
**Blake Apartments = The Grinnell** (completed June 2024; City capital-projects page). Still absent from CTCAC's list.

**APNs:** rows with only an address matched to the Feb-2026 assessor situs via `housing_rules.address`
(unique match only): **58 of 92 rows carry an APN**; multi-site applications left blank. **Two APN conflicts for
John (rule 4, never auto re-point):** 2001 Ashby (CTCAC `053-1591-018-03`, absent from the assessor, vs
`053-1591-014-01` at the address) and Ashby Lofts 2909 Ninth (`053-1652-002-00` absent vs `053-1652-006-01`). Both
look like re-plats.

---

## 2026-09-30 — Funding ledger: state tax credits added (72 rows) · write-path rule adopted

**John adopted the write-path rule** (CLAUDE.md `0816525`): v4 changes reach live only through the full chain
rebuild and swap, never a direct write.

**CTCAC tax credits:** CTCAC's statewide *List of Projects* (through June 2026,
`data/raw/funding/ctcac_List_of_Projects_2026-06.xlsx`, SHA-256 in each row) lists **46 Berkeley sites under
32 applications, 1991–2026**. Added 38 rows: annual federal credit per application (10-year credit) plus each
state credit. All 38 amounts checked against the spreadsheet. Preliminary reservations (not yet built):
Maudelle Miller Shirek, BUSD Workforce, St. Paul Terrace, Ephesian Legacy Court, 1740 San Pablo, Ashby Lofts
re-syndication. Two CTCAC values are placeholders (Harmon Gardens, Erna P. Harris: federal award "100").
**New columns `apn` (canonical) + `apn_check`:** 21 canonical APNs, **13 in the Feb-2026 assessor, 8 ABSENT**
(Ashby Lofts, Oxford Plaza, Erna P. Harris, Berkeley Way ×2, Maudelle Miller Shirek, Ephesian Legacy Court):
flagged per rule 4, never re-pointed. **Gap:** Blake Apartments (2527 San Pablo) is NOT in CTCAC's list although
the City's APR names LIHTC for it; open, not concluded (CTCAC warns of omissions).

---

## 2026-09-30 — Funding ledger: adoptions sourced, 2019 round added (34 rows) · write-path proposal

**`corrections/v4/funding_ledger.csv`: 34 rows, 22 adopted / 9 committed-or-awarded (Measure O report) / 2
reserved / 1 recommended.** New columns `adoption_document / adoption_url / adoption_sha256 / adoption_quote`.
Adoptions: 2019-12-10 Res. 69,231 (the 2019 round: Blake $11.5M, 1740 San Pablo $7.5M, NCLT 10th St
$1,570,640, Maudelle Miller Shirek $15,432,000; $36,002,640 total) · 2021-12-14 Res. 70,135 (2021 round:
Ashby Lofts, Ephesians, MLK House, St. Paul Terrace, People's Park) · 2022-06-14 Res. 70,407 (St. Paul Terrace
$8,551,040 HTF) · 2024-01-30 Res. 71,190 (MLK House transfer to Insight Housing + $822,014) · 2025-06-24 Res.
71,846 (2024 round, rehab: Adeline St Apts, Ashby Lofts) · 2026-02-10 Res. 72,124 (reservation extensions,
incl. North Berkeley BART $21.5M, Ephesians $14,531,301). Still recommended: the 2021-01-19 $5.5M 2527 San Pablo
predevelopment loan (that agenda is not at the usual URL). **Every quote, adoption quote and amount is
verified verbatim against the saved text** (0 problems). Sources: 15 City documents in `data/raw/funding/`.
Rows are funding ACTIONS; never sum across rows.

**Write-path proposal (from peer session berkeley-data-73; John to adopt or not):** ledger changes should reach
live v4 through the full chain rebuild (A → B → C → F → structures → swap), not a direct write, because a direct
write leaves the structures layer (and soon projects) out of step. The Poet's Place write did exactly that
(structure 670 still 1 unit until the next rebuild). This session has agreed to follow it from now on.

**NEXT (ledger):** state awards (CTCAC tax credits, HCD AHSC/NPLH/IIG), Measure P for other supportive housing,
APNs so rows join v4 projects, and the 2021-01-19 agenda.

---

## 2026-09-30 — Poet's Place ruled 41 (prepared) · funding ledger started

**Poet's Place (`B2021-02423`) = 41, John: 40 SRO rooms held as tenancies + the manager's unit, paralleling
Step Up.** Ledger row (convention `sro+dwelling`; the permit's NumberUnits=40 counts only the rooms), checksums
194/749 → 195/790, documents in R2 + manifest `2026-09-30` (`e584328`). Dry run on an in-memory extract of live:
promoted 1, all other rows idempotent. **APPLIED to live v4** (John unlocked): snapshot `keep_snapshot_2026-09-30_pre-poets-place.db` (integrity ok);
promoted 1, verified, re-run 0/0; live sha `738503ba…`. **2018–25 4,091 → 4,131; co_completions 4,340 → 4,380.**
Baseline `reconciliation_baseline_2026-09-30b.json`; JN-E gate PASS, notebook 0 errors. **⚠ The phase-2 structures
still show 1 unit for Poet's Place (structure 670)**: they are folded from events by `build_structures.py`, which
refuses live; they refresh at the next chain rebuild (peer session told). **John to re-lock v4.**

**Step Up tenancy, confirmed from a City record:** the 2023-08-22 update memo: "BOSS agreed to change the
operating model to include tenant rent payments equal to 30% of each tenant's income"; affordability "will
terminate at the end of the 10-year lease unless both the lease and the project funding are extended."

**Funding ledger started: `corrections/v4/funding_ledger.csv`, 26 rows** (README section added). Sources: 7 City
documents in `data/raw/funding/` (URL + SHA-256 per row; every quote and amount verified against the text).
Step Up is funded by **Measure P**, not the Housing Trust Fund: $900,000/yr × 10 + $32,975 one-time (Res.
70,491-N.S., 2021-02-23), + $114,660/yr × 10 (revised 2022-08-03, Measure P and/or General Fund); authorized
by Res. 69,586-N.S. (2020-10-13). Measure O committed/awarded as of 2022-09-30 ($111.4M across 9 rows: Jordan
Court, Berkeley Way ×3, Maudelle Miller Shirek, Blake, 1740 San Pablo, BUSD, BART) plus People's Park and
St. Paul Terrace reserved; Housing Trust Fund rounds of 2021 and 2024 and the 2026 extension. **Status: 4
adopted, 9 committed/awarded, 2 reserved, 11 recommended** (adoption not yet sourced). Rows are funding
ACTIONS: never sum across rows. NEXT for the ledger: adopted resolutions for the recommended rows, the 2019
RFP (five new-construction reservations), CTCAC/HCD award lists, and APNs to join projects.

---

## 2026-09-30 — Poet's Place (B2021-02423) evidence · documents in the chain · funding sources

**`B2021-02423` = Poet's Place, 2435 San Pablo** (design review `DRCF2021-0008`; staff report and 25-sheet
drawings staged in `scratch/2026-09-30_gla/stage/0`, not yet in R2). "41 Group Living Accommodation rooms"
(40 + the manager's), **each a private room with a private bathroom (toilet, shower, sink); a shared kitchen
and common room on each floor** (sheet A103). The DRC directed "staff reports shall reflect use as GLA, not
co-living"; `ZP2024-0120` calls it a "Group Living Accommodation/Residential hotel building" (a residential
hotel is an SRO building in California). Use permit: ZAB 2020-08-27, appeal dismissed by Council 2021-01-21
(that record, which would state tenancy terms, is not in the harvest). Physically identical to Step Up.
**Counts 1 now (the manager's unit); 41 if John rules its rooms SRO tenancies, as for Step Up.**

**Correction to 2026-09-29:** Step Up's City APR split (5 VLI + 34 above-moderate) is NOT suspect. The
ZAB conditions (`2020-07-09_ZAB_FC_FINAL`, p.17; our affordability ruling A025) require exactly five
density-bonus BMR units at VLI; that is the LEGAL restriction the APR reports. Deeper affordability for
homeless tenants would come from a funding or operating agreement, a different record.

**Documents in the chain:** `DOCUMENT_MANIFESTS` + `load_all_documents` (JN-C calls it), so the next chain
rebuild carries the 7 documents (313 total); tested in memory, re-load refused. Peer session berkeley-data-73
told to regenerate JN-C. JN-E baseline `2026-09-30` (sha-only append for the phase-2 live sha f35e59fb): PASS.

**Funding sources (question from John):** we hold NO structured funding data. The City APR (oracle, not a
source) reports program names in `FIN_ASSIST_NAME` (105 of Berkeley's rows just "Other") and, for the large
affordable projects, notes naming the **City of Berkeley Housing Trust Fund**: 2001 Ashby, 1601 Oxford,
2527 San Pablo, 2012 Berkeley Way (plus LIHTC, NPLH, AHSC, IIG, HOME, PBS8, Alameda County A1 bonds), and a
Housing Trust Fund predevelopment loan at 3120-30 Shattuck. Step Up: "Other", no detail. Primary sources that
would answer it independently: Council and Housing Advisory Commission reports awarding Housing Trust Fund /
Measure O / Measure P money, recorded City regulatory agreements, and the state award lists (CTCAC for LIHTC,
HCD for AHSC / NPLH / IIG).

---

## 2026-09-29 (3c) — One canonical DB = v4 · planning scope ruled · 40 scripts archived · cutover plan

**John: v4 is the one canonical database; v2 is archived like v1 once publishers read v4** (CLAUDE.md `4fe3084`;
"v2 its output" and the audit's "fold v4 into v2" are superseded). Plan: `notes/v4/2026-09-29_cutover_plan.md`
(phases 0-7; v4 has the evidence but 0 structures/projects/units; 20 publishers + ~20 analysis readers and
parts of the v4 build itself still read v2). Four decisions open for John there (unsourced v2 data, linked v1
course notebooks, the two held stage scripts, fees).
- **Planning scope APPROVED** (`53c5488`): `corrections/v4/planning_scope_rulings.csv`, 44 include / 857 exclude
  (regenerated set; 58 HOLD_UNKNOWN stay). Not yet read by any build step. **v2 planning-event repair: SKIPPED**
  (John) -- v2 is archived at cutover; 79 projects keep a filed date from an excluded record until then.
- **The 44 includes harvested** (`10f1d39`, `harvest_capdetail.py --records`): `scratch/2026-09-29_capdetail_adds/`,
  38 with review tasks, 6 pre-applications (publish none). Not yet a declared build input.
- **Logan Park South at building grain is already one structure / 69** (structures fold; 2018-25 = 852 / 4,006).
- **2021 +85 is NOT a City omission:** the City's CY2021 APR PDF reports both (1812 University 44 @ 8/31/21;
  2510 Channing 36 @ 10/25/21); the CKAN mirror dropped the rows. No Accela check needed.
- **Phase 0 done** (`70156cd`): 40 dead/one-time files archived with refusing banners. Gates: canon PASS,
  referent PASS, join keys FAIL (pre-existing v2 content), store convergence OPEN; smoke PASS.

- **Phase 1 done** (`d7a6057`): the v4 build no longer opens v2 (JN-C's has-documents bridge reads v4
  `documents`; `llm_permit_effect` drops its v2 fallback, used for 0 permits). Chain from raw: conservation
  PASS, baseline gate PASS (2026-09-29c: 4,340 / 5,288), structural gate PASS, 136,519 classifications
  identical to live. About 40 non-build scripts still read v2 (publishers, project-grain harvest/analysis
  tools, gates): they move in phase 6 or retire with v2.

- **Phase 2 built and verified** (`2e8237b`): `build_structures.py --db BUILD --write` is now a CHAIN STEP after
  JN-F (clears and refills structures / structure_events / structure_parcels / units in one verified
  transaction; refuses live). Chain from HEAD + the step (`scratch/2026-09-29_phase2/chain/`, sha f35e59fb):
  **1,188 structures / 5,527 units; 2018-25 853 / 4,094**; +1/+88 vs the 09-28 baseline = 2000 Dwight.
  Differs from live ONLY in the four new tables. Baseline `structures_baseline_2026-09-29_v4-write.json`.
  74 structures (1,272u) lack a parcel link (new condo / re-plat APNs -> phase 4).
  **⚠ The chain is now A -> B -> C -> F -> structures.** A live rebuild that skips the last step drops them.

- **Phase 2 APPLIED to live (John unlocked, 2026-09-29):** snapshot `keep_snapshot_2026-09-29_pre-v4-structures.db`
  (sha 21b965c7, integrity ok); live replaced with the verified build, **live sha f35e59fb == build**; integrity +
  FK clean; 1,188 structures / 5,527 units / 50,877 structure_events / 1,115 structure_parcels; 2018-25 853 / 4,094;
  conservation verifier PASS; a fresh read-only fold of live reproduces the write. **John to re-lock v4.**

- **Phase 3 started** (`955a081`): the 44 included records are a declared build input (`PLANNING_HARVESTS`);
  chain from raw adds exactly 226 events, everything else identical to live (JN-F's structural gate halts on
  the event count only -- expected; live not yet rebuilt). **Projects PREVIEW** (`scripts/v4/build_projects.py`,
  rules P1-P6 in its header; `scratch/2026-09-29_phase3/projects_preview.jsonl`): 1,001 in-scope records ->
  626 application-anchored projects; 1,188 structures -> 251 join an application, 937 are building-only.
  **1,563 projects:** 202 application+buildings, 424 application-only (172 entitled, 172 pending, 80
  withdrawn/void/denied), 937 building-only. Logan Park = ZP2018-0135 (135 + 69). **Gap: 21 building-only
  projects of 20+ units (1,429u)** -- approvals older than the Jan-2015 harvest (Acheson x4 separate),
  a site that changed between approval and permit (2150 Kittredge, 2124 Bancroft), and unit-less
  modification records never harvested (ZP2018-0091, 2503 Haste).

**John, 2026-09-30:** P1-P6 APPROVED as written; withdrawn/void/denied applications STAY as projects (marked);
the gap closes through a sourced grouping ledger `corrections/v4/project_rulings.csv`, not a looser site rule.
The 2015 harvest start is a CHOICE (`backfill_planning.py`: "5th-RHNA-cycle start"), not a portal limit --
Accela shows pre-2015 records (UP2012-0039, read 2026-06-06).

**2026-09-30:** Planning list sweep extended back (`a1004d5`): 2008-2014 RUNNING, 2006-2007 queued after it
(John). Grouping ledger `corrections/v4/project_rulings.csv` (`33085f0`): 18 rows over the 21 buildings;
**7 APPROVED** (Acheson as one project; Kittredge -> ZP2019-0027; Bancroft -> ZP2015-0014; SB 35: Berkeley Way
PLN2018-0048, 1701 San Pablo PLN2022-0119, 2001 Ashby PLN2019-0059; 2631 Durant -> DRCF2016-0006, 71 vs 56
accepted), 9 awaiting the sweep, 2 need a source (2137 Dwight, 2016 Ashby: no Planning record found).

**County parcel lineage replaces the bootstrap candidates** (John: split rule, County as input; `0da5608`, `7089be5`).
23 Assessor tables (211,569 rows, count-checked) -> 3,709 former parcels + 5,352 confirmed edges; situs addresses
loaded; `housing_rules.parcel_lineage.Resolver` is the one APN -> current-parcel rule. Chain from raw: **buildings
with no parcel 74 -> 8**; 2001 Ashby moved to 053-1591-018-04 (the candidate 014-01 was wrong); units 5,567
(+40 Poet's Place); 2018-25 853 / 4,134. Still unlinked: 1598 University 207u and 2300 Ellsworth 69u (APN in
neither the roll nor the lineage), 2012 Berkeley Way (split, no address match). Raw County JSON (49 MB) stays LOCAL (John,
2026-09-30; gitignored, manifest committed). Projects preview now 1,570 (207 application+buildings, 421 application-only,
942 building-only).

**2026-09-30 (later):** 2006-2014 Planning list swept (13,748 records; 21 empty windows, all holiday weeks). John:
pre-2015 record types mapped to roles (`b41b5a9`); record scope is now a TYPE lookup, the DEV prefix regex is gone,
and the harvester takes named records only (`f3fc893`, `HOUSING` survives only as a comparison baseline). First
read (Jev) of 12,387 pre-2015 records: 1,063 housing, 2,886 unknown (terse list text). Tier 1 CapDetail harvest
(1,359 pre-2015 primary applications) RUNNING, `scratch/2026-09-30_capdetail_pre2015/`. Parser fix `ff94c85`:
non-primary parcels were silently dropped (13 of the 1,786 2015+ pages; all pre-2015 pages) -- reparse needed.
Regex-vs-model comparison (structures): both prose merges confirmed by the model, 0 contradictions; found a
double-counted ADU. Bug fix `84778eb` (structures status overwritten by the parcel basis; never reached live).
**Two new ledgers (John):** `reading_rulings.csv` (berkeley-data-25, `80da94f`: 1421 Arch B2024-05916 electrical,
5 -> 0) and `structure_rulings.csv` (`beb7caa`: S001 merges the ADU B2019-02213 + B2025-03015, first issuance stays
2019). Chain from raw (sha 2b797a33), baseline **2026-09-30c**: co 4,375, bp 5,283 (-5 each, Arch); buildings
1,186 / 5,561 units; 2018-25 852 / 4,129. **Live v4 is BEHIND the build** (44 planning records, County lineage,
status fix, both rulings): swap needs John's unlock.

**LIVE SWAPPED (John unlocked, 2026-09-30):** snapshot `keep_snapshot_2026-09-30_pre-v4-lineage-rulings.db` (sha 738503ba,
integrity ok); live replaced with the verified build, **live sha 2b797a33 == build**; integrity + FK clean; 147,458 events,
1,186 structures / 5,561 units, 8 unlinked, 5,352 confirmed lineage edges, reading ruling on 3 events; conservation
verifier PASS; a fresh read-only fold reproduces the write. **John to re-lock v4.**

**Tier 1 harvested and in the build** (`fe5961f`; 1,359 pre-2015 primary applications; 2 transient failures
retried). John approved **P1b** (a pre-2015 application is a project only if it reaches a building) and the **G007**
amendment (2631 Durant anchors on UP2013-0016). Also: P4b (record STATUS Denied/Withdrawn/Void/Expired is dead),
project_rulings APPLIED in the projects step, and the 2015+ harvest re-parsed with the parcel fix as a declared
input. Preview on the chain build: **1,546 projects** (276 application+buildings, 403 application-only, 867
building-only); units in building-only projects 2,196 -> 948; **all 21 large gap buildings anchored** (Acheson =
UP2010-0078, four buildings, 205u). Ledger: 7 approved, **9 resolved by the rules**, **2 proposed** (G011 2747 San
Pablo -> UP2006-0109, the rules picked a later accessory-building AUP; G012 1698 University -> MODUP2007-0027).
**Gap found:** only 4 of 72 pre-2015 projects get an entitlement date -- the old workflow vocabulary
("Completeness Review -> Complete", "Prepare Notice of Administrative Decision -> Completed", "Case Closed ->
Approved") is outside the 2026-09-28 milestone rule; needs John's ruling on an extension.

**2026-09-30 (evening):** John approved G011 (2747 San Pablo -> UP2006-0109), G012 (1698 University -> MODUP2007-0027)
and the pre-2015 milestone wording (`053c428`: pre-2015 entitled 27 -> 161; no 2015+ application's dates moved).
**PROJECTS WRITE STEP BUILT** (`76519ba`): the chain is now **A -> B -> C -> F -> build_structures -> build_projects**.
Chain from raw (sha 7070646d): **1,546 projects** (276 application+buildings, 403 application-only, 867 building-only),
all 1,186 buildings homed once, 5,561 units, 380 with an entitlement date; baseline
`projects_baseline_2026-09-30.json`. Project->record links live in projects.notes (JSON): a `project_records`
table is John's call. CLAUDE.md's chain line needs updating (John's OK). **Live is behind**: +3,992 Tier 1
planning events and no projects yet -- swap needs John's unlock.

**LIVE SWAPPED -- v4 NOW HOLDS PROJECTS (John unlocked, 2026-09-30):** snapshot `keep_snapshot_2026-09-30_pre-v4-projects.db`
(sha 2b797a33, integrity ok); **live sha 7070646d == build**; integrity + FK clean; 151,450 events (3,189 planning
records), 1,186 structures / 5,561 units, **1,546 projects**, every structure homed once, 380 entitled; conservation
verifier PASS; a fresh read-only projects preview reproduces the write. **John to re-lock v4.**

**Phase 4 begun (2026-09-30):** parcel outlines -> geometries (29,118) and building addresses -> structure_addresses
(`82fdf25`); **project names** (John: address by default, City-stated names only verbatim; `02ede38`): 21 City-stated
names (Acheson Commons, El Jardin, The Overture, The Standard, Berkeley Moshav, ...), 1,520 by address, 2 none.
Reading rulings 2-4 (2501 Telegraph, 2212 McGee, 2707 Hillegass; berkeley-data-25) folded in. Verified chain build
**sha 1aa3c045**, baseline **2026-09-30e** (co 4,369 / bp 5,274, gate PASS): 1,183 structures / 5,552 units, 1,543
projects. Ruling 5 (2334 Jefferson, d0123a6+) arrived after the build -> next cycle, baseline 30f.

**LIVE SWAPPED to 1aa3c045 (John unlocked, 2026-09-30):** snapshot `keep_snapshot_2026-09-30_pre-v4-names.db` (sha
7070646d, integrity ok); live == build; integrity + FK clean; 1,183 structures / 5,552 units; 1,543 projects (1,541
named, 21 City-stated), every structure homed once; 29,118 parcel geometries; reading rulings on 11 events;
conservation verifier PASS; a fresh read-only projects preview reproduces the write. **John to re-lock v4.**

**Cycle 2 (2026-09-30):** applicants from CPRA 26-1972 (314 on 450 applications; the log's unit/BMR/density-bonus/
streamlining columns are EMPTY in all 158 ZP rows -- applicants and dates only), 3,043 record owners, Jefferson ruling
(`60516de`, baseline 30f: co 4,368 / bp 5,273). **LIVE SWAPPED to 32b7ea03** (snapshot
`keep_snapshot_2026-09-30_pre-v4-applicants.db`, sha 1aa3c045): integrity + FK clean; 1,182 structures / 5,551 units;
1,542 projects; conservation PASS. **John to re-lock.** Pathway read (`0185bb5`) SUBMITTED as a Batch (68 requests).

**Pathways on projects** (`f6dfbe6`): all 672 application-anchored projects read; **164 carry a state-law pathway**
(density bonus, SB 330, SB 684, SB 35, SB 9, AB 2011), each with a verbatim quote; agrees with v2 on 47 of 51 tags --
the 4 misses are v2 tags the City's text never states. Two reader bugs fixed on the way, both REPEATS: a truncated
answer lost whole groups (nested salvage now in model_readers, one home) and bracketed source keys failed the
verbatim check. **Determinism bug fixed** (`9de9f80`): a same-day filing tie followed Python set order (project 659
anchored differently between builds); record number now breaks every date tie, proven across two hash seeds.
Swap candidate `scratch/2026-09-30_cycle2/det1.db` (sha f806b164) = live + projects step re-run: events,
classifications, structures identical; 165 project notes change (164 pathways + project 659's tie).

**LIVE SWAPPED to f806b164 (John unlocked, 2026-09-30):** snapshot `keep_snapshot_2026-09-30_pre-v4-pathways.db` (sha
32b7ea03, integrity ok); live == candidate; integrity + FK clean; 1,182 structures / 5,551 units; 1,542 projects, 164 with
a pathway; conservation PASS. **John to re-lock.**

**Phase 5 built** (`8321946`, John approved 2-5): affordability 46/46 and classification rulings 6/6 attach to projects;
funding 58 of 92 attach (34 reach no project: mostly affordable buildings placed in service before the permit data;
F006 and three BART rows need record keys -- asked berkeley-data-25). UC: `external_projects.csv`, four projects
outside City permitting (no buildings, RHNA-excluded, beds carried from v2 with its cited UC source, NOT yet re-read).
Ashby BART: PLN2026-0185 fetched by name + declared (4th harvest), R006 keyed to it. G004-G006 absorb the site's
withdrawn/void ZP as a companion. Swap candidate `scratch/2026-09-30_phase5/p5.db` (sha 11b07920; funding 60 of 92 after record keys): 1,544 projects,
1,182 buildings / 5,551 units; vs live only +1 planning record (Ashby BART); co/bp unchanged (baseline 30g holds).

**LIVE SWAPPED to 11b07920 -- PHASE 5 LIVE (John unlocked, 2026-09-30):** snapshot `keep_snapshot_2026-09-30_pre-v4-phase5.db`
(sha f806b164, integrity ok); live == candidate; integrity + FK clean; 1,544 projects (4 outside City permitting), 31
carrying affordability tiers, 6 classification rulings, 13 with funding; 1,182 buildings / 5,551 units; conservation
PASS. **John to re-lock.**

**Phase 6 begun (2026-09-30 / 10-01):** John approved D1-D8 (`notes/v4/2026-09-30_phase6_field_map.md`) and KEPT
square footage and parking (the "drop" had rested only on v2's empty column). Built: `build_views.py` (last chain step:
`v_projects`, `v_project_timeline`), `project_records` (1,056 records), City taxable sq ft per parcel (`parcel_area`,
29,113), proposed units for 283 application-only projects (189 stated + 94 by_definition, John), building measures for
742 projects (sq ft 503, stories 386, height 109, parking 93); 3 self-contradicting pairs excluded with reasons (John:
flag-and-exclude). Full chain incl. views (`scratch/2026-10-01_phase6/chain`, sha 8daf35a0): all gates PASS incl.
structural vs live; core columns identical to live. **The chain is now A->B->C->F->structures->projects->views.**

**LIVE SWAPPED to 8daf35a0 -- SERVING VIEWS LIVE (John unlocked, 2026-10-01):** snapshot
`keep_snapshot_2026-10-01_pre-v4-views.db` (sha 11b07920, integrity ok); integrity + FK clean; v_projects 1,544 rows,
keys unique; v_project_timeline 12,162; project_records 1,056; parcel_area 29,113; conservation PASS. CLAUDE.md's chain
line now ends at build_views (John). **John to re-lock.**

**APR re-point #1 (2026-10-01):** `scripts/generate_apr_v4.py` (`e30d07c`, `009212d`), a re-point of the v2 generator onto
v_projects, with John's logic decisions: (1) affordability from the SOURCED ledger only, labelled (v4 VLI 56 vs v2's 236,
which was mostly the unsourced v1 migration); (2) Table B on the 6th-cycle window (both had counted every permit ever);
(3) ADUs by the CPRA permit's own ADU field, ABAG 30/30/30/10 as a LABELLED ASSUMPTION; (4) "Developer summary" ->
"Owner of Record Summary". One credit_by_tier for Table B and RHNA progress: **2025: 1,971** (VL 199 / L 180 / M 132 /
AM 1,460; 441 ADU units) vs berkeley-data-25's building-grain 1,938 and the City's 2,120. NOT yet the live generator
(needs the views swap with rhna_excluded + adu_units).
**People and money, by ROLE (John, 2026-10-01):** owner of record, record owner, applicant, developer, architect,
contractor, and -- to trace the money -- funder (public: the funding ledger), investor (tax-credit / owner equity) and
lender (deeds of trust). Each role from its own record, NEVER inferred from another. Approved: (a) harvest building
permits' Licensed Professionals (architect, contractor; `662f0d9` parser; 1,185 master permits RUNNING,
`scratch/2026-10-01_bp_capdetail/`); (b) a developer ledger from documents. Investor/lender sources to scope (County
Recorder deeds of trust; CTCAC; Secretary of State for owner LLCs).

**Rent Board + 1951 Shattuck (2026-10-01, John):** the Rent Board registry loads in JN-C (`db610f0`: 41,242 units +
112,253 tenancies, all fields incl. tenancy dates; owner / owner business / manager as distinct actor roles). Approved
and committed (`921e2ea`): **S002** attaches Shattuck's Phase 1 (B2019-05608) in a new `phase` role; **first BP =
earliest issuance of master + ruled phase permits** (site work never sets it); **S003/S004** address aliases (1955/1959
Shattuck; 2108 Berkeley Way, the main entrance per John, confirmed); **ADU rule** as
`v_adu_rent_board` (Board-labelled ADU 26 / parcel registrations only 299 / no registration found 359; never mixed).
Test build: RHNA credit through 2025 **1,971 -> 2,134** (+163 Shattuck; City 2,120). Publishing (John): full data in v4;
pages show per-unit rents and status, organisation owners by name, individuals as "individual owner", tenancy year.
All of it reaches live at the next swap.

**City records at each project's buildings (2026-10-01, John: "load the commercial records for mixed-use
projects"; `aa78b14`):** the whole Accela list dump (Building + Planning) loads in JN-C as `accela_listed`, declared by
`data/manifests/accela_list_dump_2026-10-01.json` (2,965 files by SHA-256; files local). Conserved 107,953 = 97,579 +
2,317 duplicate listings + 8,057 page-navigation rows. New `event_addresses`. View `v_project_records_listed`: 1,131
projects, 9,289 listings (6,283 beyond their own records). 1951 Shattuck: ground-floor retail approved (~5,000 sq ft,
SCB plans in R2), one tenant on record -- Suite C Cold Stone, TI issued 2024-12-30 not finaled; the only licence on the
parcel is the 163-unit rental. Larger buildings after completion: 109 listings at 29 buildings (20 business-licence
certificates, 12 TI-type permits, signs). WHICH listings are commercial is not decided yet (record type + text).

**People and money by role (2026-10-01, John):** all loaded in JN-C, all reach live at the next swap.
- Business licences 2025-11-15 (`b727eca`): 13,004; `v_project_businesses`. The export LACKS tenants permits show, so
  "no licence" is not "vacant".
- `v_project_people` (`22e1794`, `a3c604c`, `7269ff4`, `d7546cc`): owner_of_record, record_owner, applicant,
  permit_owner, contractor_primary / _additional (CSLB #; "primary" is the page's, NOT general contractor -- Shattuck
  Phase 1 lists its electrician first, Webcor additional), licensed_professional, city_reviewer, inspector,
  rental_operator / business_tenant, property_manager / rental_owner (Rent Board), funder (ledger), developer /
  tax_credit_owner / general_partner / property_manager (CTCAC). Harvest: 1,166 BP pages, 0 failed; 20 masters absent
  from the list dump. Test build: 768 projects with a contractor, 440 contractors.
- CTCAC: 46 Berkeley applications (parties + unit mix by AMI/bedrooms; APN resolved through the County lineage):
  9 reach 8 projects. Staff reports online for 6 (2020-2025): `parse_ctcac_staff_report.py` reads construction /
  permanent sources by page layout + labelled fields (investor/consultant, private placement purchaser = the bond
  lender, bond issuer); gate: permanent sources = TOTAL (6/6). Older reports sit in meeting folders (not yet found).
- Title blocks: `llm_document_roles.py` -- 315 R2 documents, 305 with text (10 scans), SHA-checked; batch submitted.
- Bisnow 2026-07-22 panel ("Housing panel one", Build Berkeley Neighborhoods channel): captions free via yt-dlp;
  market context only (no project lenders named); condo deposit/liability passage at 45:00. Attendee emails NOT used
  (not evidence of financing; personal data).
**Open:** CSLB classification per contractor (bulk file needs a browser session; per-licence lookup ~440 pages);
investor/lender beyond CTCAC: County Recorder deeds of trust (lenders on market-rate buildings), SoS LLC members.

**Rebuild ready for the swap (2026-10-01):** `scratch/2026-10-01_roles/chain3/berkeley_housing_v4.db`. Gates: baseline
30i reproduced (CO 4,368, BP 5,273); structural gate (now PER TYPE, `b8c716e`) passes -- every existing type identical,
five new types declared (+264,124 events), completion set identical. vs live: structures 1,182 / units 5,551 / projects
1,544 identical; new columns adu_units, rhna_excluded; ONE changed value, 1951 Shattuck bp_issued_date -> 2022-09-08.
APR 2025 on the build: RHNA credit 2,134 (23.9%). New views: v_adu_rent_board, v_project_records_listed,
v_project_businesses, v_project_people (12,607 rows). Document roles loaded (`5f19695`). Snapshot of live:
`databases/keep_snapshot_2026-10-01_pre-roles-swap.db` (integrity ok).

**SWAPPED IN 2026-10-01** (John unlocked): live v4 = chain3 build, SHA-256 1d5e2cb8775d6e20..., integrity ok, 416,119
events, Shattuck first BP 2022-09-08, v_project_people 12,607.

**APR on v4 (2026-10-01):** generate_apr_v2.py sequestered (`0350412`); data/apr/2021-2026 regenerated from live v4
(`c466936`): Table A from accepted_date (2025: 18 projects, 502 units), owner summary windowed + individuals pooled
(sums to 2,134). **RHNA bar UN-HELD** (John): the Explorer reads the APR's own Table B (`8511d25`; dev only).

**v2 -> v4 migration audit (2026-10-01):** 1,046 of v2's 1,099 projects have a v4 counterpart; v4 holds 1,544.
Not yet in v4 (each to be RE-DERIVED from its source, never copied):
1. **Fees** ($14.1M, 57 projects, v1 Accela fee-tab scrape) -- re-harvest the Fees tab (`scripts/harvest_permit_fees.py`)
   for the master permits. The Explorer shows fees.
2. **Attachment lists** (~1,940 v2 "documents" that are titles + dates from Accela attachment captures, e.g.
   "LTR Incomplete", "RESUB") -- load from the capture files; dated review letters are rung-3 timeline evidence.
3. **Hand-drawn geometries** (9 building footprints + 11 synthetic polygons with heights, kml_ingest 2026-05-18) --
   load from the canonical kml/geometry/geometry.kml; tours/KML need them.
4. **Pre-coverage Panoramic buildings** (13, 1990s-2010s, "panoramic_historic_reconstruction" 2026-09-06; ~500 units)
   -- a declared research ledger (like external_projects.csv), not permits.
5. **Two applications** in v2 not in v4 (1700 Sacramento 85u, 3020 San Pablo 29u, in review) -- check the planning scope.
Deliberately NOT migrated (v4 supersedes or v2 was unsourced): v1-migrated affordability, developer and pathway
classifications (v4 reads sources); centroid points; v2's single-unit "ADU" projects whose permits only alter an
existing ADU (11, v4's reading is right); work queues (planning_queue_2026); v2-only vocabularies.

**Datasette re-pointed to v4 (2026-10-01, `d63a0e5`):** gen_datasette_dbs.py reads v4's serving views; 9 tables
(projects 1,544, people 12,607, city_records 9,289...); publishing rule applied row by row (errs safe -- unrecognized
companies like Grosvenor Americas are masked; fix = a sourced organisation-name list for John). metadata.json + README
generated from the build. NOT deployed (John: `cd datasette-deploy && flyctl deploy`).

**Batch (v2 -> v4 audit items 1-4, 2026-10-01):** building fees (`7145d6d`, 573 projects \$38.8M), Planning fees +
attachment lists (`1588b2e`), drawn outlines (`821098b`), historic ledger (`939add6`, 14). Item 5 resolved: 3020 San
Pablo's phased permits expired unissued; 1700 Sacramento unsourced in v2 -- neither is a v4 project.
**Batch rebuild verified** (`scratch/2026-10-01_batch/chain/`): baseline 30i reproduced; structural gate passes (new
declared types attachment_listed 1,469, fees_recorded 2,221); structures/units identical; +14 historic projects (1,558);
7 new v_projects columns; NO value changed on any existing project; APR 2025 credit 2,134. Snapshot of live:
`databases/keep_snapshot_2026-10-01_pre-batch-swap.db`.

**SWAPPED IN 2026-10-01** (John unlocked): live v4 = batch build, SHA-256 8b391f44bff06205..., integrity ok, 419,809
events, 1,558 projects, fees paid \$38.8M.

**Explorer re-point, in review (2026-10-01):** `scripts/export_explorer_data_v4.py` (`5286b95`, `3a48d3c`) writes
docs/explorer_data_v4_working.js (NOT served). Same DATA shape; 1,558 projects, stages from v4 status + v2's inactivity
rules (+ Denied / Expired stages in explorer.js), City fees \$43.8M, staff = City reviewers, owners = organisations only,
documents = R2 files + attachment lists, City-APR reconciliation 743 matched / 14 City-only (v2: 695 / 60), assessed
values completed-only (885 of 888), DATA.v2_ids maps old ?project=<v2 id> links (1,057). Headless render: no errors.
**Open for John:** TWO RHNA panels on the Dashboard -- the July 9 hand-typed one (1,959, live on main, tiers from HCD's
dashboard) and the generated one I added (`8511d25`, dev; 2,134 through 2025 from the APR). Recommend one generated
panel keeping the July marker "state dashboard credits 1,608 (18.0%)" as the comparison. Then promote the v4 data,
switch deploy_gate + site_numbers to the v4 export, sequester export_explorer_data_v2.py.

**EXPLORER ON v4 (2026-10-01, John: "keep the generated panel with the 1,608 marker; promote"):** served
docs/explorer_data.js = export_explorer_data_v4.py (`867662f`, site commit after it); one generated RHNA panel (2,134
through 2025) with the July marker "state dashboard credits 1,608 (18.0%)"; deploy_gate all checks passed; every tab
renders with no errors. export_explorer_data_v2.py sequestered. **Every publisher now reads v4** (APR, Datasette,
Explorer). On dev -- the site changes deploy when John pushes to main; Datasette when John runs flyctl deploy.

**v2 READERS RE-POINTED (2026-10-02, John: "re-point the remaining v2 readers"):** 33 v2-only tools sequestered
(`c2f6f83` + banners `1d3d8df`, `b4c1423`); gates / harvester queues / R2 uploader (`b5d352c`); journalist kit -- masked
public mirror berkeley_housing_public.db, reporters page, case file (`fd6c042`, `ff17b6e`); site-page generators
(`720ec6f`); tours/KML (`ec2c276`); JN-J/K/L/N/MeasureU generators (`849690d`); Explorer architect = firm (`b4c1423`).
Canon fix: housing_rules.address read '7TH ST' as house 7 on street 'th' (11 keys, 73 parcels) -- fixed + tests; takes
effect at the next rebuild (gate_join_keys FAILS until then). Still naming v2, by design: scripts/build_v2/ (v3
curriculum; will read the archived copy), the Explorer's old-link crosswalk, old executed notebooks, historical demos.
NOTHING PUBLISHED from these (pipeline-state, players, KML, notebooks wait on the decisions below).

**DECISIONS FOR JOHN (consolidated 2026-10-02):**
1. (WITHDRAWN 2026-10-02, John: owner names are public record; v4 keeps all of them.) Whether the v2 public copy stays
   is now only a question of serving one mirror instead of two.
2. Players page: carry v2's SOURCED developer/architect credits (title blocks, SFYIMBY, Kennedy tour, panoramic.com)
   into a v4 attribution ledger before replacing docs/players.html (v1-carried unsourced ones stay out).
3. New dated v4 baselines for JN-J, K, L, N, MeasureU and the pipeline-state anchor (proposed ones in
   scratch/2026-10-02_repoint/baselines/).
4. Split "Under Construction" (32 never inspected, 62 not inspected for 6+ months) in the Explorer + pipeline page?
5. Possible v4 duplicates / mis-statuses: 1899 Oxford, 2115 Kittredge, 2029 University (two projects per site --
   modification chains?), 1750 Sacramento pre-application (v2: entitled 2026-03-03), 2427 San Pablo 78 -> 8 units,
   1598 University completed -> under construction. Check before republishing the map.
6. Ledger corrections v2 had and v4 lacks: 2128 Oxford 456 units / 27 stories / 285 ft (approved plan set); 2700
   Shattuck 15 stories (v4 reads 8). UC heights missing in v4.
7. KML: apply the v4 sync/restyle after 5-6; legend fold ("Building Permits Filed" -> Entitled, inactive -> Stalled,
   Denied/Expired -> Withdrawn) or adopt the Explorer's colors (breaks published videos' legend).
8. Ashby BART placemarks -> PLN2026-0185?
9. R2 key format for NEW uploads: <project_key>_<slug>_<date>.pdf (existing proj<id> keys untouched).
10. housing_rules.owner_name.is_organisation misses firms (TRACHTENBERG ARCHITECTS, STUDIO KDA, BRIDGE HOUSING,
    "HOUSING AUTHORITY") and passes joint titles naming a person: widen the canon (affects the ownership map's colors).
11. JN-L's assessed-value benchmark picks The Standard (student, $922K/unit): keep, or median / value per sq ft?
Do not run tours/build_tours_manifest.py --write (it would damage the live video catalog; pre-existing).

**Names published (2026-10-02, John: "show names"; `b3108b2`, `a631245`):** owner and applicant names are public record;
the presentation mask is gone from the Explorer, Datasette + public mirror, APR, JN-N/JN-L. Players page: every
professional named; owner nodes organisation-only (layout). Disk: test copies deleted, 16 GB free.

**Decisions 2-11 APPROVED as recommended (John, 2026-10-03).** Done: (4) construction split by inspections
(`b918b05`: Under Construction 116 / Construction Quiet 62 / Permitted, Not Started 34 / Permitted but Inactive 41);
(6) measure rulings (`02ad721`, 14 rows: 2128 Oxford 456 u / 27 st / 285 ft; 2700 Shattuck 8 st CONFIRMED; UC
heights); (8) Ashby BART placemarks -> PLN2026-0185 (`fa74d92`); (9) R2 names <project_key>_<slug>_<date>.pdf (in
upload_pdfs_to_r2.py since `b5d352c`); (10) organisation test widened (`936bc1a`, 65 names, 39 parcels recolor);
(11) JN-L benchmark = median (`4eb6c4c`). (3) baselines are written AFTER the rebuild (the figures move with it).
In progress (agents, read-only drafts): (5) the duplicate/status cases incl. 1750 Sacramento (BART property -- John)
and Ashby BART (recent Planning Commission -- John); (2) the sourced attribution ledger.
Data note: documents 303/304 (2700 Shattuck plans) carry no record_key in v4 -- fix in the documents manifest.

**2026-10-03 rulings folded in (John approved all):** citation-hyphen fix (`5d752e9`); units read under HCD's
definitions (`1f03ec2`, `c6275e0`); case rulings G019-G022, S005, M015-M017, R005 (`e6265ad`); attribution ledger, 88
sourced credits (`e8d8b4a`); three document record keys (`153e210`); EIGHT SB 35 ministerial approvals from the City's
Letters of Compliance G023-G030 + G031 (3120 Shattuck re-anchored) + G032 (1464 Sixth BP joined) + M018 (Harmon 80)
(`3816088`). SB 35 application -> approval: median 97 days (42-200, n=8) vs discretionary filed -> entitled 427 days
(n=89, 20+ units). 3120 Shattuck's unit count is unknown with provenance (its letter states none).
**Verified build ready:** scratch/2026-10-03_rebuild/chain/ (gates pass; 1,553 projects; APR 2025 credit 2,134; Table A
17 / 343). Snapshot of live: databases/keep_snapshot_2026-10-03_pre-rulings-swap.db.
**Harvest running:** scripts/harvest_attachment_lists.py (`350899c`) on 438 pre-application / ministerial / inquiry
records -> data/raw/accela_attachments/attachments_2026-10-03.jsonl + approval letters.

**SWAPPED IN 2026-10-03** (John unlocked/relocked): live v4 = dcf247fc (1,553 projects). Regenerated from it: APR
2021-2026, Datasette + public mirror, Explorer data (`0d071fb`, `bef4545`). Baselines APPENDED for JN-J/K/L/N/MeasureU
(`df83188`) -- all five gates PASS on a flag-free re-run. Pipeline-state page (anchor PASS vs JN-K, `70f81b0`) and
players page (306 players, sourced attributions) published (`3ca775d`). Map: canonical geometry KML synced/restyled from
v4 (204 names, 197 colors; coordinates identical; `32bc37a`), docs/geometry.kml republished; legend now American
spelling and the homepage panel is generated (it never was) (`4bf81c9`, `3f6d305`, `af82ab5`). Tour packages
(kml/tours/packages, derived) are NOT regenerated -- with the next video renders.
**Datasette DEPLOYED 2026-10-03** (John signed in; flyctl deploy): https://berkeley-housing.fly.dev serves the v4 build
-- 1,553 projects; verified live: 1951 Shattuck first BP 2022-09-08, SCB as architect, 1750 Sacramento entitled
2024-12-11 (AB 2011).
**Harvest running:** 128 of 436 attachment lists, 27 letters so far.

**Attachment harvest DONE + loaded (2026-10-04, `6ec6b18`):** 436 records, 0 failed, 1,439 files, 118 letters (local,
untracked). housing_rules.approval_letter + build_projects: entitlement from the earliest Letter of Compliance where
no task or ruling states one -- tested in scratch: the 8 SB 35 approvals found with EXACTLY the rulings' dates (0
disagreements). New: 1740 San Pablo SB 35 approval 2021-03-05 (PLN2020-0049); 1750 Sacramento AB 2011 modification
2025-10-17; 2147 San Pablo AB 2011 application (incomplete, 2026-03). NOT yet swapped into live.
**For John:** 1740 San Pablo conflates two developments -- project ZP2017-0014 (2017 use permit, 5 stories / 48
dwellings, never built) holds the SB 35 project PLN2020-0049 (54 units, 100% affordable, approved 2021-03-05) and its
building B2022-05881 (issued 2025-12-18). Proposed ruling: anchor PLN2020-0049 with B2022-05881; ZP2017-0014 stands as
its own (unbuilt) project.

**SWAPPED IN 2026-10-05** (John unlocked): live v4 = 0e137978 (1,554 projects; snapshots
`keep_snapshot_2026-10-05_pre-v4-1740-letters.db`, `..._pre-v4-pathways-by-source.db`). In it: the attachment harvest +
letter rule (`6ec6b18`), G033 1740 San Pablo (`a899a5b`): PLN2020-0049 54u under construction, entitled 2021-03-05 by
SB 35 letter, pathways density bonus + SB 35; ZP2017-0014 its own entitled, unbuilt project (now in "stalled"). Found
on regeneration and fixed before publishing: pathway quotes followed the reading's project key, not their source
record (`6b0cbcf`). JN-F gate accepts a declared new source for an existing type (`234f162`). Regenerated: APR
2021-2026 + Datasette build (`9093bfc`; RHNA credit identical every year), Explorer data, home numbers (1,550
non-UC), pipeline-state (JN-K anchors 27/8/33 PASS), players, public mirror (`d080681`). v4 re-locked by John 2026-10-05.
Datasette NOT redeployed (flyctl deploy); site needs a push.

**Approval-time view BUILT (2026-10-05, `12558e8`):** `v_project_approval_times` in build_views (reaches live at the
next rebuild + swap; tested on the scratch build = live). 389 approved projects. Medians, 50+ units with public subsidy:
ministerial 106 d filed->approved (n=7), 777 d approved->1st BP (n=5); discretionary 265 d (n=4), 1,222 d (n=4). All
5+ units: discretionary 422 d / 579 d. Finding: ministerial approval is ~2-4x faster; the long wait is AFTER approval
(funding). OPEN: the deciding body -- "Staff Decision" on 78% of 5+ unit approvals is dated on a Thursday (ZAB day);
the City's workflow names no hearing; ZAB agendas/minutes would settle it (body shown AS RECORDED meanwhile).
1464 Sixth carries 3 units in v4, its SB 35 letter says 6 (G032). Timeline drawings (scripts/drawings/project_svg.py)
already read live v4: redrawn in scratch/2026-10-05_svg (1951 Shattuck now shows its Sep 2022 first permit).

**1701 San Pablo checked 2026-10-06 (John thought it finished):** the City's record says NOT finished -- B2024-02966
still Issued, 316 inspections done, next is 1180 Drywall 10/07/2026. Readdressed to 1717 San Pablo; ruling S006
records the alias (`30c926e6`), reaches live at the next rebuild. Recheck for the final later.

**Approval times on the site + JN-K (John 2026-10-06):** Explorer panel "How Long Approval Takes, by Route" (`cf21bd4`
export, `b2d4c35` page; hidden until the data carries it -- the view arrives with the next swap); JN-K §4b (`0557f1d`).
JN-K's gate on live now differs by the 1740 split (ac_majors_covered 72->71, median_consideration_days 252->253: the
SB 35 record has no completeness task) -- awaiting John's call to append a baseline (JN_WRITE_BASELINE=1).
**ZAB minutes harvest (2026-10-06, `harvest_zab_documents.py`):** berkeleyca.gov 2021- (101 agendas, 92 minutes) +
Records Online 2002- (356 minutes; archive gap 2019-2020). Parsed in scratch (scratch/2026-10-06_zab/parse_minutes.py):
from 2021, ALL 40 "staff" approvals of 5+ units are in the ZAB minutes -- 32 approved by the Board THAT day, 8 heard on
another date. The City's "Staff Decision" task records the Board's action (3030 Telegraph: ZAB 9-0, 2023-06-08).
Small projects: 28 ZAB the same day, 22 not in the minutes (administrative).

**ZAB harvest DONE (549 files, 0 failed; manifest data/raw/zab/manifest_2026-10-06.csv).** Parsed 2013-2026 (720
items with a record number; older minutes yield none): of 65 "staff"-recorded approvals of 5+ units, 40 = ZAB APPROVED
that same day, 12 = ZAB heard on another date, 13 not found -- 11 of them have NO minutes for that date (archive gap
2019-2020, scattered 2014-16) and 2 are parser misses (address present, record number not read). Where minutes exist,
every large "Staff Decision" is a Board action. Small projects: 50 ZAB that day, 152 not in the minutes (administrative).

**Deciding-body rule APPROVED + BUILT (John 2026-10-07, `bd262ec`, Explorer `f300e56`):** parse_zab_minutes.py ->
636 zab_action events; decided_by = zab where the minutes record APPROVED on the project's record ON its entitlement
date. JN-K baseline appended 2026-10-07 (`f9e9104`, PASS). Scratch chain `scratch/2026-10-07_rebuild/chain2` verified:
both JN-F gates PASS, integrity ok, 1,554 projects, no existing column changed; 91 staff -> zab, 24 zab confirmed, 78
heard on another date, 186 as recorded; carries S006 (1717 San Pablo alias) and v_project_approval_times. NOT swapped.

**SWAPPED IN 2026-10-07** (John unlocked): live v4 = 097f76a2 (snapshot keep_snapshot_2026-10-07_pre-v4-zab-decided-by.db).
Regenerated: Datasette + approval_times table (`89e0991`; APR identical in content, not re-committed), Explorer data
with the approval-time panel, home numbers, pipeline-state (anchors PASS), players, public mirror (`d901700`).
JN-K gate: only the four new §4b keys (ministerial n 8 / median 192 d; discretionary n 104 / 422 d) -- John to approve
the append. v4 re-locked by John; Datasette DEPLOYED 2026-10-07 (approval_times live, 389 rows, verified); the site needs a push.

**JN-K §4b baseline appended (John, `221e4c3`; _v4b, PASS). Site deploy STAGED on main (`ab7bc29`, gate PASS, 8 files:
approval-time panel + data/pages) -- `git push` is denied to CC: John runs `git push origin main`.**
**v2 recovery + v3 strategy reviewed (2026-10-07):** `docs/audit/2026-10-07_v2_recovery_and_v3_strategy.md`. Every
source-backed v2 table is in v4 (305/305 R2 docs by hash, 47,411 inspections, fees, people, geometry, lineage);
residue = re-derivations (26 projects' proposed units, heights, 9 density-bonus tags -- the ZAB minutes state them)
and 3 definition calls (2100 San Pablo residential care, 1710 University "living spaces"). v3: freeze the DB (it is
v2-assisted: S0-S8 read v2); align the curriculum to v4 (compare students' rebuild with v4; JN7 canon swap).

**Site pushed by John 2026-10-07 (origin/main = ab7bc29).** John "yes on the three calls": 2100 San Pablo and 1710
University stay as v4 reads them; v4 re-reads proposed units / heights / density bonus from the ZAB minutes.
**v2 ARCHIVED read-only 2026-10-07** -> databases/archive/berkeley_housing_v2.db (SHA 9cec330e..., unchanged);
build_v2 S0-S8 + the Explorer crosswalk re-pointed (crosswalk identical, 1,057; S0 --preview runs). CLAUDE.md updated.

**ZAB items read (2026-10-07, `41f785d`, fixes `e9ea381`):** llm_zab_items.py over the 217 v4 projects the Board heard
-> zab_items_evidence_2026-10-07(.json, b.json): 126 units / 159 stories / 92 heights / 37 density-bonus quotes. Used
only where v4 has nothing, and only from an item that NAMES the record's own address (the 2532 Durant / ZP2015-0099
typo had given 2311 Roosevelt 7 units). Parser: "8.2555 College" items no longer merge into the item before.
Scratch chain `scratch/2026-10-07_rebuild/chain4`: both gates PASS, integrity ok, 1,554 projects; vs live ONLY
additions -- proposed units 8 (Morse Block 134, 2425 Durant 169, 1200 San Pablo 57...), density bonus 7, heights 50,
stories 37; deciding body unchanged (145), 4 citations re-pointed to the right item. NOT swapped.

**SWAPPED IN 2026-10-07** (John unlocked): live v4 = 6110324d (snapshot keep_snapshot_2026-10-07_pre-v4-zab-items.db).
Regenerated: APR + Datasette (`efb57c2`; Table B identical, pipeline +483 units = the 8 newly sized projects), Explorer
data / home numbers (not yet built 12,973 -> 13,456) / players / public mirror (`782da3f`). NOT regenerated: the
pipeline-state page (its JN-K anchor: majors waiting 36 vs 33). JN-K gate on live: majors_nonuc 98->101, entitled
68->71, ac_majors_covered 71->74, median_consideration 253->251, approval_discretionary n 104->110 / median 422->420 --
all the newly sized projects; awaiting John's call to append. **John to re-lock v4**; Datasette deploy + site push.

**JN-K appended (John, `2a1bcc8`, _v4c, PASS); pipeline-state page regenerated (anchors 27/8/36/9 PASS, `c6ce3e8`).
Datasette deployed by John (Morse Block 134 live). v4 still WRITABLE -- John to re-lock.**
**Curriculum aligned (John: "do curriculum alignment", 2026-10-07):** JN7 (`86c1ebc`) uses housing_rules.address (the
canon; 7a still exact) and a new PHASE 7f puts the student's re-keyed record beside v4's public mirror: 753 families
in both, 733 identical; four named classes of difference; their is_housing rule vs v4's model-read roles on master
permits: 86% of 1,400 agree. Ending's typed July numbers removed (JN6b's dated "as of July 2026" epilogue kept).
Course page + README updated (`a1f8007`, `c067994`); build_v2 states v3 is frozen and v2-assisted. Executed locally:
7a/7b/7f PASS. R2 curriculum module bundle PUBLISHED (John: "yes, publish to R2", 2026-10-07): build_curriculum_modules.py --upload,
23 files, 51,615 bytes, size-verified; the public copy is byte-identical; JN7 run OUTSIDE the repo (Colab path:
modules + data from R2, the v4 mirror from berkeleybuild.com): 7a/7b/7f PASS. Site deploy restaged on main (`git push origin main`).

**Rent calibration + project pro-forma (2026-10-08, scratch only, read-only):**
`scratch/2026-10-08_rents/` -- the Rent Board registry registers new buildings ("Partially Covered") with each
tenancy's initial rent: 39 of 53 completed 5+ buildings link (APN or exact address; 8 near-address candidates NOT
linked), 27 have lease-up rents. Market 2022-24 medians: studio $2,495 / 1BR $3,056 / 2BR $4,295 / 3BR $5,886 (pooled,
with n); affordable, group/per-bed and below-market (<60% of the building's own median) leases set aside.
`scratch/2026-10-08_proforma/project_proforma.py` -- JN-Feasibility's model on all 190 projects (observed rents, land,
fees, months-to-permit; labeled cost/opex/cap bands; yield-on-cost vs cap + 125 bps). RESULT NOT YET TRUSTWORTHY: 40 of
45 BUILT market buildings "do not pencil" (median YoC 3.4%; implied hard cost ~$250/sqft) -> calibration needs
era-specific construction cost + cap rate (by BP year, published sources), residential vs parking/commercial floor
area, and validation on the built buildings before any verdict on the 58 entitled-not-started.

**Era calibration (2026-10-08, scratch):** each project priced in its first-BP year -- hard cost from Terner (Mar 2020:
Bay Area >$380/sqft 2018; affordable +$48; Type I +$65-71 -> market $332 2018, tower +$68) escalated by the TBD SF bid
index (SF AICCIE memos Oct 2022, Oct 21 2024; 2025 +3.5%); cap rate CBRE Oakland multifamily infill Class A stabilized
(H2 2017 & H2 2019 4.25-4.75; H2 2023 & H1 2024 5.5-6.5; 2018, 2020-22 INTERPOLATED). Sources saved in
scratch/2026-10-08_proforma/sources/. VALIDATION STILL FAILS (built median YoC 4.12% vs hurdle 5.75%; 17/45 pencil or
marginal) -> no absolute verdicts. RELATIVE finding holds: gap to hurdle, built -1.74 pts vs entitled-not-started
-3.51 (1 of 58 as strong as the median built building), driven by cost +38% and cap +1.5 pts since 2017-21.

**Option 1 done (John, 2026-10-08; scratch/2026-10-08_proforma/validate_fixes.py):** cumulative fixes -- decision year
= entitlement year (built: median 1 yr before BP), parking income ($200/mo x 70%; Berkeley monthly parking $150-325),
commercial income (City text states commercial sqft for 87 projects, regex PROTOTYPE with quote; $36/sqft/yr, Telegraph
asks $28-51; 20% vacancy, 10% expenses ASSUMED) -> built median gap -1.74 -> -1.19 pts. Then ONE cost factor fitted on
22 built buildings permitted 2017-19 (0.739: 2018 hard cost $245/gsf vs Terner-based $332 -- a catch-all, not a cost
measurement) and TESTED out of sample on 23 built 2020-24: median gap -0.27, 14/23 pencil-or-marginal; all 15
withdrawn fail. RESULT: of 58 entitled-not-started, 14 met the hurdle when entitled but fall short today (2015 Blake
219u, 3031 Telegraph 110u, 1200 San Pablo 104u, 1835 San Pablo 95u...), 43 never did, 1 meets it today (2138 Kittredge
73u). Median gap today -2.22 pts. Caveats: cap rates 2018 + 2020-22 interpolated; commercial area by regex; two
"1200 San Pablo" projects (57u, 104u) to check.

**CORRECTION (2026-10-08, packaging, `98be0bb7`): the out-of-sample "pass" above does NOT hold.** It tested completed
buildings only and used interpolated 2021-22 caps. Packaged version (scripts/v4/proforma_projects.py): outcome from v4
status (went ahead = completed + under construction), caps 2021 4.25 / 2022 4.75 estimated from CBRE SF multifamily
infill (H2 2021, H1 & H2 2022) + Oakland's observed 50 bps premium (SF-Oakland spread was 100 bps by H2 2023),
commercial area from a model reading (79 projects, quoted). Fit (28 go-aheads decided <= 2019): factor 0.833 ($276
2018). TEST (26 decided >= 2020): median gap -203 bps, 9/26 -- FAILS; near campus -293, elsewhere -144. So the
"14 penciled-then, short-today" list is NOT established. What holds: the relative gap (waiting -2.7 to -2.9 pts today)
and that post-2020 go-aheads went ahead although cited costs/caps put them 1.5-3 pts short -> developers decided on
something this model lacks (locked costs/financing, long-term holders' lower hurdles, per-bed student rents).

**JN-Feasibility Part 2 PACKAGED (John "do #3", 2026-10-08, `a29a6c30`):** 2a rents, 2b cited cost/cap by year, 2c fit +
out-of-sample test (FAILS, reported as the finding), 2d pipeline shape (approved-no-permit 11/970u 2016 -> 49/5,703u
2025; construction flat ~1,000u; applications within 24 months 80-100% for 2015-16 approvals -> 15% for 2024, 9%
2025), 2e "decided in a better year", 2f per-bed submarket first look (only 2 per-bed buildings with lease-ups), 2g
gate (feasibility_projects_baseline_2026-10-08.json, PASS on re-run). Run it from the REPO ROOT (Part 1 uses
root-relative paths; nbclient path=ROOT). Scratch analysis: scratch/2026-10-08_pipeline/, scratch/2026-10-08_proforma/.

**Per-bed rents collected + test re-run (John "collect and rerun", 2026-10-12, `eb033986`):** 11 of 19 near-campus
go-aheads have leasing-site rents (URL + snippet; The Standard, The Valiant re-verified). Test median gap -203 -> -72
bps; near campus -293 -> -63, elsewhere -144 -> -151; 14/26 pencil or marginal. Near campus = unseen per-bed revenue;
elsewhere unexplained. Part 2 gate HALTS on the change (v4 unchanged) -> John to approve the baseline append.

**Feasibility baseline APPENDED (John, 2026-10-12): feasibility_projects_baseline_2026-10-12.json.** Decision-timing test
(read-only, scratch/2026-10-12_timing/): waiting projects approved 2017-21 (14, 813u) penciled AT APPROVAL as well as their
went-ahead peers (median +33/+51 bps vs 0/-31), then lost ~150-170 bps to costs and ~150-175 to rates -> about -270 today.
Waiting projects approved 2023+ (39, 5,064u, 23 near campus) were -286 at approval, 124 bps below the 2023+ go-aheads. Two
caveats: near-campus waiters are priced at apartment rents (median per-bed uplift x1.69 takes them to ~-11); and the
go-aheads' yield on cost held ~5.0-5.75% in every era (implied exit cap 4.38% for 2023+ vs the model's 6.0%) -> the
non-campus -151 points at the hurdle (cap rate / holder type), not rent. Not yet packaged into the JN.

**Part 2h PACKAGED (John "go", 2026-10-12, `53dde130`):** pp.decision_timing(res) + JN section; existing gated figures
unchanged, the 13 new 2h figures make the gate HALT -> John to approve the append (JN_WRITE_BASELINE=1, repo root).
**Developer attribution, step 1 (read-only, scratch/2026-10-12_developers/):** v4 already names permit_owner for 51/54
go-aheads, owner_of_record 140/175, registry owner 60; sponsors behind the single-purpose LLCs are NOT named (developer
8/175). Held-vs-sold by name match is unreliable: hand check of the 14 "sold" completed buildings -> 5 same sponsor or
builder still on title (Read, Kashef, OPHCA, Evans), 4 wrong parcel (reassessment lag: max-Imps picks a neighbour --
3030 Telegraph -> Alta Bates), ~2 clear sales. Finding: almost every completed market building is still held by its
builder or sponsor -> no merchant-builder contrast group to test "holders accept lower returns" in Berkeley; the test
has to be BY SPONSOR TYPE (institutional vs local family) -> needs LLC -> sponsor resolution (CA SOS managers/addresses,
ZAB applicant names, recorder grantor/grantee index).

**NEXT:** John: append the 2h baseline -> sponsor resolution for the ~54 go-aheads + 56 waiting (SOS / recorder / ZAB
applicants), then the return-by-sponsor-type test (approval times, the ZAB
contradiction, Rent Board) read-only -> next swap (views with
rhna_excluded + adu_units + roles) -> switch the APR generator -> Datasette re-point (applicants from the
CPRA planning log; state-law pathway read; heights) / phase 5 (ledgers onto projects).
Optional: Tier 2/3 harvests; planning citation-regex vs model comparison; Tier 1 pages (125 MB) to the T7.
---

## 2026-09-29 — Evidence stored (R2 + v4 manifest) · care/congregate reading rule

**Documents (item 2).** Pulled Step Up's `ZP2019-0173` (approved ZAB plan set 2020-06-30, applicant
statement, tab form). **The architect's own statement (Trachtenberg, 2020-01-31): "40 rooming units in a
Group Living Accommodation in a Single Residential Occupancy (SRO) Residential Hotel (non dwelling units)"**;
sheet A2.5: bed, sink counter, private toilet and shower, no kitchen; one room-sized module is the office
(40 designed, 39 rented = the permit's 39). HCD counts SRO units, so John's "tenants" ruling now rests on
primary evidence. Uploaded to R2 (`scripts/upload_pdfs_to_r2.py`, each verified by size): Dwight plans + 3
letters, San Pablo staff report (renamed to its real 2019-04-25 board date) + area diagrams, Step Up plan set.
New v4 manifest `data/derived/documents_r2_manifest_2026-09-29.csv` (7 documents; the 2 Step Up files v4
already held are left out, matched by SHA-256). `load_documents` now takes a row's own `provenance` column
(harvested-from-Accela rows are not v2 exports). Ledger rows for Dwight and Step Up now cite the R2 URLs
(counts unchanged: 194 / 749). **Loading the manifest into v4 is a gated write: needs an unlock.**
⚠ One redundant R2 object: the uploader matches keys, not content, so Step Up's applicant statement now also
sits at `proj158_1367-university-ave_2020-01-31_resub-1-e-revised-applicant.pdf` (same bytes as `…_71be350e.pdf`).
Deleting it is John's call.

**Reading rule (item 3).** `housing_rules.reading_rules.DEFINITIONS` gains one definition: a licensed care
facility or a congregate / group-living / rooming / SRO building answers "unclear" (maps to `ambiguous`, not
counted) with the stated room count in the reason, never 0 and never the stated count as dwellings, because
HCD's test (separate quarters vs group arrangement) is not answerable from a permit record. Resolution path:
a document-grounded ledger row. Stored readings are unchanged until a re-read. Smoke test PASS.
**Review list** of stored readings the rule reaches (`scratch/2026-09-29_care_rule/review_list.csv`, 15
permits): 3 resolved today; **`B2021-02423` (40 sleeping units + manager, community kitchens per floor;
counts 1 now, the old pipeline 41) is Step Up's shape and needs its plans and John's ruling (41 if SRO
tenancies, 1 if a group arrangement)**; `B2019-02693` (small GLA house, 1 stated) low priority; the rest are
solar, repairs and an SRO renovation.

**NEXT:** unlock v4 → load the 7-document manifest → B2021-02423 plans + ruling → carry the ledger into v2
at the next export (or skip v2 per the cutover plan).

---

## 2026-09-29 — APPLIED: `B2014-01391` counted once · JN-E runs clean end to end (first time since 2026-09-26)

John approved and unlocked v4. `B2014-01391` (new SFR + attached ADU, 2 units) was finaled 2021-08-05 and
again 2026-02-24 (the July production) and counted twice; added to `corrections/v4/dedup47_permits.csv`
(checksum 4 → 5), keep-MIN keeps the 2021 final. Snapshot `keep_snapshot_2026-09-29_pre-refinal-B2014-01391.db`;
applied in one transaction (demoted 1; verified; dedup-clean 0); re-run 0/0; live v4 sha256 `21b965c7…`.
**co_completions 4,342 → 4,340; 2018–25 unchanged at 4,091.** Baseline `reconciliation_baseline_2026-09-29c.json`
(appended). **JN-E executes with 0 errors:** waterfall reconciles to 4,340, dedup-clean, 4 hard figures PASS.

**NEXT:** re-lock v4 → store the Dwight plan documents (R2 + v2) and pull Step Up's ZP2019-0173 unit plans →
reading-rule change for care/congregate permits → carry the ledger into v2 at the next export.

---

## 2026-09-29 — JN-E's 94-unit gap decomposed; JN-E gates pass again up to one real double count

**The 94 (read-only; `docs/audit/2026-09-29_jne_94_decomposition.md` + per-permit CSV):** a permit-by-permit
diff of the pre-rebuild (4,229) and post-rebuild (4,323) snapshots. +94 = **+251** new 2026 window − **157**
in 2018–25, and the 157 falls into six steps with every permit assigned: group quarters −250 (Dwight 113,
San Pablo 96, GLA 41) · not a new unit −49 (solar, electrical, sheds, sub-permits) · 1951 Shattuck Phase 1 →
Phase 2, 0 (same final date) · Logan Park South double count +69 · count corrections −6 (incl. Building A
14 → 6, ending an old 8-unit double count; Buildings B and C were already counted) · newly recognized units
+79 (55 permits, mostly ADUs). Baseline `reconciliation_baseline_2026-09-29b.json` (appended) carries the
steps; they sum to 4,342. `build_jn_e.py`: 4 hard figures PASS, sha MATCH.

**Two older JN-E breaks surfaced by running it:** (1) the waterfall assert (fixed above); (2) a display line
crashed on the one resolved held item that never carried a city count (`B2020-03895`, from the C2
exclusion, since 2026-07-03); `build_jn_e.py` now prints "no city count" for it.

**JN-E now stops, correctly, at §9 "DEDUP INCOMPLETE": `B2014-01391`** (new SFR with attached ADU, 2 units)
is finaled twice, 2021-08-05 (2018–22 production) and 2026-02-24 (the July production), both counted. A
re-final, not a second building. **Needs John's ruling + a v4 unlock:** count once at the FIRST final (keep
2021, demote the 2026 event, the same keep-MIN method as dedup47). Effect: co_completions 4,342 → 4,340;
2018–25 unchanged (4,091); then append a new baseline.

---

## 2026-09-29 — APPLIED to live v4: Dwight 88, Logan Park South Phase I 0, Step Up evidence replaced

**John's rulings:** Step Up = tenants (39), 2000 Dwight = 88, 2100 San Pablo = 0 (no write; the model's 0
stands), Logan Park South Phase I = 0 (its 69 carried by Phase II). John approved the new `phase_carried`
design and unlocked v4.

**The write (snapshot → verify-or-rollback → fresh-connection fingerprint):**
- Snapshot `databases/keep_snapshot_2026-09-29_pre-assisted-living.db` (integrity ok; 147,232 events /
  136,519 classifications, identical to live).
- Ledger `corrections/v4/grounded_counts.csv`: Step Up row's evidence REPLACED (the City APR note claiming
  in-unit kitchens was false and was oracle-as-source); new rows `B2021-02404` = 88 and `B2019-05575` = 0
  `phase_carried`, `carried_by` `B2021-03302` (new column; empty for older rows). Checksums 192/661 → 194/749.
- **New machinery:** `apply_grounded_counts` gains a `phase_carried` demotion (after all promotions). It
  demotes only if the carrier is a ledger-grounded counted master with the SAME count AND the carrier's own
  permit text names the demoted permit ("Phase I under Permit number B2019-05575"). Test
  `python -m scripts.v4.test_phase_carried` proves it both ways (demotes; halts with the DB unchanged when
  the carrier is missing from the ledger, doesn't name the permit, or carries a different count).
- Applied in one transaction: promoted 1, demoted 1, plus one guarded evidence-note update for Step Up;
  all five permit states verified; re-run = 0/0 (idempotent). Live v4 sha256 `5cbdd158…`.

**Result:** CO 2018–25 **4,072 → 4,091** (2023 695 → 626, 2025 450 → 538); JN-E `co_completions` **4,323 →
4,342**. New baseline `data/baselines/reconciliation_baseline_2026-09-29.json` (appended; 26b kept).

**⚠ PRE-EXISTING, found today: JN-E has FAILED since 2026-09-26.** Its "ledger reconciles to derived CO"
assert: the waterfall steps sum to 4,229 in both 09-26 baselines while `co_completions` is 4,072 (09-26) and
4,323 (09-26b). The July-productions rebuild and the permit_effect reclassification moved completions with
no documented step. Today's +19 is a documented step; the remaining **94 is an open gap** recorded in the new
baseline (`ledger.open_gap`). Close it by decomposing the move into documented steps, never a plug.

**Also found:** `B2014-01391` is finaled twice (2021-08-05 and 2026-02-24), 2 units each, and counted twice
(JN-E grain 4,342 vs one-per-permit 4,340).

**NEXT:** re-lock v4 (`chmod a-w`) → decompose JN-E's 94 → `B2014-01391` re-final → store the Dwight plan
documents (R2 + v2) and pull Step Up's ZP2019-0173 unit plans → reading-rule change for care/congregate
permits → carry the ledger into v2 at the next export.

---

## 2026-09-29 — GLA ruled out as units · CO by year vs the City's APR (read-only; no DB write)

**John ruled: Group Living Accommodation rooms are NOT dwelling units (HCD definitions).** Our APR CO
numbers once diverged from the City's mainly because we counted group units; the planning-scope adds are
now **634 units** at project grain (the 676 minus `ZP2018-0229`'s 42 GLA rooms).

**CO units by year: live v4 (permit_effect readings) vs City APR Table A2** (`hcd_apr_mirror_2026-06-17_fresh.db`,
the 11 `CO_*` tier columns; oracle only, compared never derived). Ours = finaled `new_unit` master permits,
`net_units>0`, one row per permit.

| Year | Ours | City | Δ |
|---|---|---|---|
| 2018 | 233 | 229 | +4 |
| 2019 | 326 | 313 | +13 |
| 2020 | 415 | 405 | +10 |
| 2021 | 416 | 331 | +85 |
| 2022 | 830 | 828 | +2 |
| 2023 | 695 | 716 | −21 |
| 2024 | 707 | 708 | −1 |
| 2025 | 450 | 492 | −42 |
| **2018–25** | **4,072** | **4,022** | **+50 (1.2%)** |
| 2026 (to 07-07) | 249 | — | CKAN ends CY2025 |

**The model applies the group-quarters rule; the City does not.** `B2021-02423` "40 sleeping units and one
manager's dwelling unit" → 1 unit. The two biggest City-only credits are group quarters the City counted as
units: **2100 San Pablo** (2023, City 96; its 2018 row says "94 assisted living suites"; we count 0) and
**2000 Dwight** (2025, City 113; `B2021-02404` is R-2.1 supervised senior living, which the model reads as
group quarters). Where the City departs from HCD, the gap is the City's, not ours.

**Three open items (each a ruling or a gated fix, none applied):**
1. **Logan Park South counted twice in 2023 (+69, a model error).** `B2021-03302` (Phase II, ledger-grounded
   69) and `B2019-05575` (Phase I, on the North parcel) are both `new_unit` 69, finaled the same day. The
   Phase II reading itself says "Phase I (B2019-05575) creating no units"; the Phase I reading disagrees.
   The City credits 69 once. Fix = a new reading/override for `B2019-05575` (0 units), gated.
2. **1367 University (`B2022-04366`, 39) = Step Up Housing (Panoramic Interests; CO 2025-06-18 per our
   `docs/table_a2_2025.csv`). CORRECTED 2026-09-29 by John on re-examination: each room has bed, bath and
   sink but NO kitchen; the building has a community room and kitchen; it is designed as assisted living
   for homeless people.** So the ledger row John approved 2026-09-26 (39 dwelling units, evidence: the City
   APR note "separate kitchen/sanitary facilities within each unit") rests on a FALSE fact, and it took that
   fact from the CKAN mirror, which is the verification target, never a source (rule 1). The row's number
   is now an open ruling (see *The test* below); its evidence must be replaced by primary evidence either
   way. The City reported it entitled (2020) and permitted (2023), with no CO row.
3. **2021 +85 is two permits the City never reports a CO for, in any year:** `B2014-05786` (44 DU, APN
   057-2016-020) and `B2019-01789` (40, the COMPLETION-PERMIT-EXPIRED borrowed-completion convention).
   Not group quarters; next step is an Accela check that the City simply omitted them.

After the explained items (the Logan Park double count, the City's Step Up omission, and the City's
assisted-living credits), the remaining year gaps are small: 2023 ≈ +6, 2025 ≈ +32.

**Housekeeping:** the planning-scope second read is COMPLETE (`4b530b6`): 2,630 second readings stored, 3
unrecoverable of 2,594. The "55-record tail still in flight" line below is superseded.

**Assisted living, checked (read-only):** the City does NOT treat either as group quarters. Every A2 row
reports them as ordinary `5+` renter, above-moderate units at all three stages. 2100 San Pablo (RCFE,
R-2.1, `B2019-03689`): entitled 96 **twice** (2018 `ZP2016-0034`, again 2022), BP 96 (2020), CO 96 (2023);
the City's own 2018 note says "94 assisted living suites". 2000 Dwight (`B2021-02404`): entitled 126 (2020,
"Senior housing"), BP 113 (2022-04-18), CO 113 (2025). Both first BPs are before 2022-06-30, so neither
touches 6th-cycle RHNA. The model zeroed both from the RCFE / R-2.1 label, the same label-for-substance
reading; R-2.1 permits dwelling units OR sleeping units, so the label cannot decide. The deciding evidence
is each unit's layout and how it is occupied, which lives on the ZP plan sets.

**Unit plans read (2026-09-29; Accela Planning attachments pulled via the harvester engine to
`scratch/2026-09-29_assisted_living/stage/`, local only, not yet in R2 or v2):**
- **2000 Dwight (`ZP2019-0074`, Trachtenberg sheet A2.5, 2020-08-21 plans): 113 = 88 + 25.** Levels 1 and
  3–6 are labelled "DWELLING UNIT": studio 372 sf, 1-BR 540 sf, 2-BR 780 sf, each with its own bath AND
  kitchen. Level 2 is "MEMORY CARE" (25 rooms per the architect's 2020-08-21 unit-count letter): bedroom +
  bath, **no kitchen**. The City's planner, 2020-04-28 ("CORR-Community Care Facility"): the project became
  all Assisted Living, so it was reclassified a Community Care Facility "composed of individual residential
  units", and "we are continuing to count all units, including the 2nd floor units without kitchens, as
  residential units" (for the density bonus). The operator: "We currently don't plan to establish
  Independent living on site." **88 separate units with kitchens + 25
  memory-care rooms in a group arrangement.**
- **2100 San Pablo (`ZP2018-0222`, ZAB staff report 2019-04, HKIT sheets A.14–A.15): 0 units.** "Elder
  residential memory care and assisted living facility" (Spirit Living). The unit plans are 256–673 sf
  rooms, many double-occupancy, each with a private bath and at most a small sink counter, **no kitchen**;
  meals come from a central commercial kitchen and dining room. **The City's own staff report finds it
  is NOT a "Housing Development Project" under Gov. Code § 65589.5 because it is an RCFE licensed by
  SDSS**, and exempts it from the AHMF for the same reason; the plan set says "ninety-four (94) total
  dwelling units". Yet the City's APR reports 96 units entitled (twice), permitted and completed. **Our 0
  is right; the City's 96 is group quarters counted as units, by the City's own finding.**

**The test (CORRECTED 2026-09-29): "own kitchen + bath" was Claude's shorthand, NOT HCD's rule.** HCD's
definition (`housing_rules.reading_rules.DEFINITIONS`, quoting the APR FAQ): a unit is separate living
quarters whose occupants "live and eat separately" with direct access from outside or a common hall;
**SRO units count** (they typically have no kitchen); group quarters are dormitories and "senior or
assisted-living facilities where residents live in a group arrangement owned or managed by an entity
providing housing and/or services"; senior housing of separate living quarters counts. So the question
is SEPARATE QUARTERS vs GROUP ARRANGEMENT, and a missing kitchen is evidence, not the verdict:
- **2100 San Pablo: 0 (clear).** Licensed care, shared rooms, central dining, no kitchens, and the City's
  own finding that it is not a housing development.
- **2000 Dwight: 88 (likely) or 0.** 88 units have full kitchens (separate quarters) but the whole building
  is licensed assisted living; the 25 memory-care rooms are group quarters either way. City: 113.
- **Step Up: RULED 39 (John, 2026-09-29: residents are TENANTS, so SRO-type separate quarters).** What the
  City reported: entitled 39 (2020-07-31, `ZP2019-0173`, density bonus: 5 VLI + 34 above-moderate), BP 39
  (2023-10-16, same split; after 2022-06-30, so it IS in the City's 6th-cycle RHNA credit), **no CO row**
  in any year (a City omission; CO 2025-06-18). City data faults on the way: the 2020 row carries 2023
  Shattuck's APN (`057 203400800`), the 2023 row's tracking id is "zc", and 34 of 39 homeless-supportive
  units are reported ABOVE-MODERATE, which needs checking against the regulatory agreement.
- **Step Up (superseded): 39 or 0 (John's call).** Private room, bath and sink, off a common hall = SRO-shaped, which
  HCD counts; shared kitchen and a services program for homeless residents = group-arrangement-shaped.
  It turns on whether residents hold their rooms as tenants (supportive housing, SRO: count) or live in a
  managed program with shared meals (group quarters: 0).
- The earlier GLA ruling (`ZP2018-0229`, 42 rooms) turns on the same question.

**Reading-rule lesson:** the model decided all three from the permit LABEL (it happened to land right on
San Pablo, wrong on Dwight's 88, and Step Up is open). The unit plan and the operating model decide. A
licensed-care or congregate permit should read as `unknown` pending the plans, never 0 or the stated count.

**NEXT:** John rules on Dwight 88, San Pablo 0 (Step Up ruled 39) → fix the Step Up
ledger row's evidence (drop the CKAN note) → gated ledger row for Dwight + override for Logan Park
South Phase I → store the pulled plan documents (R2 + v2 `documents`, gated) → reading-rule change for
care/congregate permits → Accela check for item 3 → decision set adds/drops.

---

## 2026-09-28 — A definition replaces the housing regex · first reading done (`c0430a7`, `5ac3b23`)

**John: "we should use JEV or a model, agree?" → agreed for MEANING, not for FORM.** Regex has never
failed on machine-generated syntax (the `DEV` prefix, APN structure, the `-REV/-DEF` suffix). It failed
every time it was asked to judge prose: `\bdwelling\b` vs "dwellings" (ZP2022-0046, 166 of them),
"townhouses", spelled-out counts, and `PLN2026-0185` — the FIRST filing for Ashby BART, 618 units,
whose only housing word was "TOD". English is not closable, so such a pattern is a floor that looks
like a census and fails by silent omission.

**The definition** (`docs/methodology/planning_record_scope_definition.md`, machine-readable text in
`housing_rules.reading_rules.PLANNING_SCOPE`): Gov. Code **§ 65589.5(h)(2)**, quoted not paraphrased,
verified current against leginfo 2026-09-28 (amended eff. 2026-01-01, SB 838). Same logic as adopting
HCD's unit definitions — it is the definition the reporting regime runs on, incl. SB 330 preliminary
applications via § 65941.1. **John ruled option "2": units-stated sufficiency** — a record stating
dwelling units is a housing development even when the two-thirds square-footage split is unstated, with
the unmet test recorded in the reason. Four classes, `unknown` a required answer, `units_stated` and a
reason quoting the words relied on.

**Machinery:** `scripts/model_readers.py` is now the ONE home for a model read (key, Jev call + retry
ladder, resumable log that does not count an errored row as done, `write_evidence` stamping the
definitions sha and refusing to overwrite a same-day file). `scripts/llm_planning_scope.py` adds only
the question layer. Registered in `gate_canon_uniqueness` with `llm_permit_effect.py`'s original inline
call as a NAMED exception — a third copy fails, proven both ways.

**FIRST READING: 5,588 records, ~$0.36, 0 errors** → `data/derived/planning_scope_evidence_2026-09-28.json`.
housing_development **1,259** · housing_adjacent_not_development 2,075 · not_housing 1,353 · unknown 901.

**Against the regex queue of 1,857 — and the queue was wrong in BOTH directions:**
- **88 records the regex MISSED**, each a candidate real project: "Remodel covered parking area into 2
  new units" (the pattern needs the number adjacent to "units", so "2 new units" never matched),
  "Four new SFRs on vacant lot", "34 income-restricted studios for seniors", "Conversion of warehouse
  into 12 suites/units", SB-9 and SB-330 pre-applications, and a tail of **ZCBP** ministerial
  clearances — `NEW SECOND UNIT`, `GARAGE CONVERSION TO STUDIO` — which is the ADU/infill tail.
- **686 the regex INCLUDED and the model says are not development projects** (612
  housing_adjacent, 39 not_housing, 35 unknown; ZP 466, PLN 106, ZCBP 59). Inspection says the model is
  substantially right: they are **zoning research letters and determinations** ("ZR for possibility of
  multi-family", "Determine if there are two or three units") which are INQUIRIES, and **additions,
  remodels and decks on existing homes** which add no units ("New deck at rear yard of single family
  dwelling", conf 0.98; "Restore existing duplex back to a single family home"). Only 25 of the 686 are
  design-review records, so this is not the model confusing scope with role.
- **The sharpest single case:** `ZP2021-0161`, an R&D and manufacturing building, is in the regex queue
  because **`residential` matches inside "non-residential"**. The model called it not_housing at
  confidence 1.0.

**HONEST LIMIT: 46% of the corpus (2,594 records) came back below 0.70 confidence.** Where both agree
confidently the agreement is 2,653 of 2,994. Jev alone is not enough — the `permit_effect` pattern used
Sonnet on the hard 18%; here the hard subset is 2,594 and a Batch second read is ~$4.

**Refinement the reading exposed:** `housing_adjacent_not_development` merges *adds no units* with
*REMOVES units* (`ZP2015-0047` "Remove one dwelling unit"). Removals matter for the APR's demolition
reporting and need their own class in the next reading.

**Nothing written to any database. The applied planning ingest is NOT re-run** — a data error is a new
gated write (CLAUDE.md), and both directions are John's to review.

**SECOND READ (John: "go"), Sonnet via Batch, 1,936 of 2,594 collected so far** (`c55c434`; a retry is
reading the last 658 after a max_tokens bug — 400 tokens/record was not enough for a quoted reason, so
64 of 260 groups truncated). **The headline is the disagreement: Jev and Sonnet differ on 1,117 of
1,936 records — 58%.** The `permit_effect` precedent was 45% (2,625 of 5,773). So a single reader's
label is not evidence, whatever its confidence reads, and the disagreement is recorded rather than
averaged. The largest cells: 475 `jev=housing_adjacent → sonnet=unknown` (Sonnet more willing to
refuse), 207 `jev=housing_development → sonnet=housing_adjacent` (the direction that shrinks coverage),
167 `jev=housing_adjacent → sonnet=not_housing`.

**John's option-2 ruling is vindicated empirically: `two_thirds_test` came back `not_evaluable` on
1,913 of 1,936 (99%)**, `met` 20, `not_met` 3. Statutory strictness (option 1) would have marked
almost the entire corpus unknown.

**A new class the reading earned: UNIT REMOVALS.** 23 records state units removed, and on inspection
all 23 stand up — I misjudged three of them from a truncated reason and the full text corrected me
(`DRSL2018-0007` / `ZP2018-0108`: "**Convert existing dwelling unit into a medical office.** Construct
duplex at rear of property" — one removed, two created). **Applying the city's own status matters
more than the count:** 20 records on live approvals = **47 units removed**, while the single largest
claim — `ZP2021-0048`, "eliminate 75 dwelling units within an 85-unit residential building" — is
**Withdrawn**, so counting it would have been wrong by 75 units. Notable live ones: `DRCF2016-0006`
demolish an 18-unit apartment building to build 71; `ZP2024-0111` nine existing apartments to tourist
hotel use (Approved).

**The quoted-reason requirement paid for itself twice:** it is what made my own three misjudgements
visible, and it is what shows a removal claim resting on a change-of-use rather than a demolition.

**BOTH DIRECTIONS SECOND-READ · the decision set is `scratch/2026-09-28_planning_scope/decision_set.csv`
(2,106 rows; `scripts/planning_scope_decision_set.py`, `bb07a57`).** 2,578 of 2,594 low-confidence
records re-read; a 55-record tail is still in flight at `--pack 1`. Effects: **ADD 45** (44 second-read),
**DROP 853**, **HOLD_UNKNOWN 54**, contested-only 1,154.

**THE ADD DIRECTION WAS SECOND-READ REGARDLESS OF CONFIDENCE, and that was the right call: 4 of the 39
"confident" adds were WRONG, and all four sat in the 0.71–0.75 band — immediately above the 0.70 floor
that would have exempted them.** `PLN2022-0102` "construction of new dorms" → unknown (dormitories are
group quarters); `ZCBP2015-0579` "BP15-0076. **Residing**." → not_housing (re-siding, read as
*residential*); `PLN2023-0010` "Pre-Application for SB-9 **Eligibility**" → an inquiry; `ZP2022-0085`
lifts and remodels an existing 2bd/2ba house into a 3bd/2.5ba → no new unit. **A confidence floor
filters for self-reported doubt, which is not the same as being right.**

**The 45 adds, at PROJECT grain: 676 units** — *not* the 686 the rows sum to. **Records are not
projects:** four texts appear on two records each (a companion design review carrying its primary
application's text, e.g. `DRSL2018-0013` + `ZP2018-0172` "Four new SFRs on vacant lot"), so summing
records double-counts. Largest: `ZP2018-0135` **237 units** ("237 dus" — missed because the pattern does
not know the abbreviation), `DRCF2021-0006` 163, `ZP2026-0006` 73 (a modification raising a count 66→73),
`PLN2023-0098` 48, `PLN2017-0061` 34 income-restricted senior studios, `ZP2026-0050` 22, `PLN2019-0018`
12. The remainder is the 1–4-unit ADU/infill/SFR tail, incl. ZCBP clearances (`NEW SECOND UNIT`).

**⚠ A DEFINITION QUESTION FOR JOHN, worth 42 of those units — and Berkeley's own records answer it.**
`ZP2018-0229` is "New mixed-use development with **42 rooms for Group Living Accommodations**". Do GLA
rooms count as units? **Berkeley's own practice says NO:** `ZP2021-0048` seeks "to **eliminate 75
dwelling units** within an 85-unit residential building **through a change of use to GLA's**" — the city
treats conversion to GLA as *removing* dwelling units. And `PLN2022-0002` is an SB 330 application "to
add three dwelling units to an existing group living [accommodation]", so the two categories are
distinct in the same record. HCD's definitions point the same way (group quarters are not units) while
counting SROs as units, so GLA sits on the boundary. **34 records mention GLA**, several of them major
SB 330 projects. Project-grain adds **excluding** GLA: **634 units**.

**The 289 drops still resting on ONE label are all plainly correct categories** on inspection: 44 zoning
research letters/determinations, ~90 landmark initiations and Mills Act contracts (`LMIN`, `LMMA` — a
landmark designation is not a housing development), 82 additions/remodels/decks, 14 non-residential.

**Machinery lessons, each now in the code, not a note:** a token budget must be slack, not a ceiling
(400/record truncated 64 of 260 groups); submit must RESUME (the retry asked 658, not 2,594); collect
must MERGE (overwriting would have discarded 1,936 good readings); **packing COUPLES failures** — 4
groups burned 6,400 tokens returning *nothing*, so a stubborn tail goes out at `--pack 1`; and one
batch-state file means one batch in flight (per-`--tag` state now, after I nearly clobbered 658
paid-for readings).

---

## 2026-09-26 — CapDetail harvest: rung 3 (application ACCEPTED) becomes a dated fact

**Why:** filed→accepted had never been a fact in v2 — it was inferred from a list-view Status string,
and this session had described the interval as uncomputable. It is published. Every Planning record's
CapDetail carries PROCESSING STATUS: each department review task, **the due date the city set itself**,
the disposition, the date marked, and the staff member who marked it. Both dates means city performance
can be measured against the city's own deadline — the historical baseline for the ministerial shift.

**Running (read-only, nothing written to any DB):** 1,746 housing Planning records (the `DEV`+`HOUSING`
filter **imported** from `ingest_planning_scope_a.py`, not retyped; 100% have a `capdetail_href`).
~2h at 4.2s/rec into `scratch/2026-09-26_capdetail/` — `pages/<record>.html.gz` is the durable artifact,
the parsed JSONL is derived. Coverage before this: 14,936 capIDs held, ~95 visited, all by hand.

**New machinery:** `scripts/parse_capdetail.py` · `harvest_capdetail.py` · `reparse_capdetail.py` ·
`summarize_capdetail.py`. Full write-up + the four measured traps:
`docs/audit/2026-09-26_capdetail_harvest.md`.

**Validated, not eyeballed:** parse == the hand-captured ground truth for ZP2021-0046 exactly (6
dispositions, 0 missing, 0 extra). That file holds **6 records** at the address, not one.

**Two findings that bear on other work:**
- **Finaled ≠ completed.** The CO workflow task carries NO disposition even on finaled buildings;
  `Inspection → Finaled` does. But `B2018-04001` is a **demolition** and finals identically. Finaled =
  the permitted WORK finished; what it completed is the ADR-002 verdict layer's business. Treating
  Finaled as completion is the 1914 Fifth Street error in a new place.
- **Related Records is thin** (1 of 10 on first sample; ZP2021-0046 reads "No records found"). If that
  holds, the ZP→BP bridge is NOT there and permit-to-permit cross-references are the only non-APN edge
  for the build's structures stage. Measured rate over all 1,746 to follow — not estimated from ten.

**FINDINGS (harvest ~1,000/1,746 fetched; nothing written to any DB):**
- **Identity, not aggregation, is the product** — `docs/methodology/identity_is_the_product.md`. 100 of
  v2's dated `application_complete` events name NO record, which is WHY a project-level date had to be
  aggregated. Rung-3 identification rates: co_issued 99%, BP 95%, app_submitted 80%, entitled 65%,
  app_complete 60% — the healthy ones hang off a `permit_id`; the weak ones are Planning-side.
  MIN/MAX is a symptom of a lost referent, not an algorithm choice. Worked example: proj140's two
  anonymous events are the design review's (Desiree Dougherty) and the Zoning Permit's (Sharon Gong);
  MIN is wrong, MAX is right BY ACCIDENT, selection is right for a reason.
- **Records state their own lineage in prose.** 72 of 2,310 ZPs cite another record; 60 are explicit
  modifications. 19% of v2 projects (76/395) sit at an address with >1 ZP — mostly a CHAIN (original +
  modifications = one project, rung 3 = the root), sometimes CONFLATED (separate applications stitched
  into one v2 timeline: proj10 3000 Shattuck has filed_date from ZP2015-0229 and app_complete from the
  unrelated 9-story ZP2022-0046). Rule + 11 tests: `housing_rules/test_chain_resolution.py`.
- **The ZP→BP bridge does not exist in either candidate source.** Related Records populated on 12% of
  records (0% of Landmarks, 1% of Pre-Apps, 34% of DRC Final); and only **4 of 32,897** building permits
  cite a Planning record in 3c's full run. Connecting an entitlement to its building permit is an
  UNSOLVED problem, not a field to pick.
- **Pre-Applications publish NO workflow: 272/272** (table rendered, empty; 3 spot-checks at 30s on
  fresh sessions). All 8 Appeals likewise. So rung 1 has no dated city action at all.
- **Ministerial vs discretionary shows up in the VOCABULARY, not a duration** (appended to
  `seven_rungs_and_the_ministerial_shift.md`): ZCBP = Completeness Review → Zoning Certificate → Case
  Closed, 3 tasks, only disposition `Complete` — nothing that can refuse. DRCP = 2.6 completeness
  dispositions per record, with `Incomplete Pending Applicant` 114 and `Resubmittal Pending Staff` 56.
  The instrument is a vocabulary share, NOT a clock (comparing their durations is a category error).
- **Clock decomposition needs no model** (`scripts/clock_decomposition.py`): the city names the holder —
  `Incomplete Pending Applicant` vs `Resubmittal Pending Staff`. 92/8 applicant/city of ATTRIBUTED
  waiting. ⚠ The script PRINTS ITS OWN CAVEATS because the number is easy to misquote: one party holds
  the pen, applicant time is mostly real redesign work, filing→first-disposition is unattributed, and
  only 1 span so far comes from an actual ZP.
- **Six harvest traps, each measured** (audit doc): hidden tab · placeholder-row wait · retry must
  escalate · **Accela's session dies after ~4 CapDetail views** (A/B: 4 good then all-zero at 16.7s
  each; fresh page per record = 4.4s/rec, 0 retries — the "73% retry rate" was entirely this) · an
  empty capture must never count as done (`DRCP2015-0002` cached as 0 tasks, refetch gave 5) · pages
  are durable, the parsed JSONL is derived.

**Corrections to my own work, same shape each time (a rule with no addressable referent):** LMSAP
mis-roled as a primary application · a 2-token address key collided every multi-word street · the WRONG
canon imported (`build_v2/s0_keys` is the v3 pipeline's keying; `housing_rules.address` is rule 4c) ·
the auto-loaded memory `apn-crosswalk-apn-norm` recommended the 890/892 strip-non-digits trap and a
column the June refresh deleted — rewritten · three monitor-filter failures, incl. a predicate over a
CUMULATIVE counter that fires forever (documented, then repeated minutes later).

**HELD FOR JOHN:** (1) the `--commit` go-ahead on rung-3 (write path TESTED on a throwaway copy:
rollback leaves 0 rows, idempotent, canonical DB refused the write throughout); (2) should companion
reviews be written as events at all — writing them as `application_complete` would recreate the
aggregation defect; (3) a CLAUDE.md line naming the ADDRESS canon (proposed, not edited); (4) the Jev
spend for 3 questions (pathway, is-this-housing, Void/Continued-off-Calendar comments) after 3c
withdrew 2 as answerable from the parse; (5) the structures stage is unblocked but NOT started.

**HARVEST COMPLETE 2026-09-26 18:42. `verify_capdetail_complete.py`: 1,786/1,786 accounted for
(1,500 captured · 286 verified absences · page_no_wf 0 · errored 0 · missing 0).** All 9 network
timeouts recovered on the sweep; all 40 records the corrected filter added were fetched.

**RUNG 3, measured:** 1,115 records carry a dated acceptance. 286 projects get rung 3 selected from
their primary application (13 via a modification CHAIN resolved to its root); 217 of those have no
`application_complete` event in v2 at all and 23 have one that is undated; 53 agree, 8 disagree.
**filed → accepted: median 106d, mean 150d, p90 312d. Against the city's OWN due date: median +12d
LATE, mean +53d, p90 +216d.**

**19 CONFLATED projects** — separate applications sharing one address, stitched into a single v2
timeline (proj10 3000 Shattuck: v2's 166 units are the 2022 10-story scheme, its filed_date is a
different 2015 application; proj828 has three unrelated primaries). Reported, never merged, never
written.

**A PREDICTION THAT CAUGHT A REAL BUG.** I predicted proj10 would flip from selected to conflated
once ZP2022-0046 landed. It did not — because the filed_date anchor ran even when `resolve_chain`
returned `conflated`, and ZP2015-0229 was filed the SAME DAY as v2's filed_date (0-day gap, inside
the 60-day tolerance). A date coincidence was overriding an explicit finding that the records are
unrelated. Fixed; conflated 4 → **19**, selected 301 → **286**. Fifteen projects would have been
written from proximity alone.

**CLOCK DECOMPOSITION, full set** (`scripts/clock_decomposition.py`, which prints its own caveats):
1,737 attributable spans. Applicant-held n=1,150 median 46d; city-held n=587 median 27d — **84/16** of
attributed waiting. On ZONING PERMITS specifically (the actual applications): **83/17**, 994 vs 517
spans — far more balanced than the companion-review-only 92/8 measured mid-harvest. ⚠ Caveats stand:
one party writes both labels; applicant time is largely real redesign; filing→first-disposition is
unattributed.

**RELATED RECORDS is effectively empty: 4% of 1,786** (Zoning Permits just **26/1,116 = 2%**; ZCBP and
Structural Alteration 0%). Only **4** link to a building permit — and 3c's full permit run found the
same 4 from the other side. **The ZP→BP bridge does not exist in either source; it is an UNSOLVED
problem, not a field to pick.**

**UNITS (corrected extractor):** 291 high-confidence counts; **24 program-revision trajectories**
(proj133: 283→485→456 with v2 holding 456 exactly — v2 carries the LATEST count, which is why
comparing it to an early record measures elapsed time, not error); latest-vs-v2 agrees 57, differs 48
(candidate only — prose extraction is the fragile layer).

**Next:** John's calls, in this order — (1) the `HOUSING` fix is in the canon but
`ingest_planning_scope_a.py` already wrote 1,188 planning events with the BROKEN pattern, so v2's
Planning events carry the same hole: that re-run is a separate gated write and should be settled
BEFORE adding 286 rows on top; (2) then the rung-3 `--commit`. DBs are `chmod a-w`; nothing written.

---

## 2026-09-28 — Planning records load into the build (`fa33f52`, `4453b82`) — live v4 REBUILT with them

32's CapDetail harvest is now a declared input: `data/raw/accela_capdetail/capdetail_2026-09-26.jsonl` (1,786 records,
sha256 2f911aae…) + `pages_manifest_2026-09-26.csv` (sha256 + bytes for each of the 1,786 raw pages, 164 MB). Pages go
to the T7 (John's choice): `scratch/2026-09-28_evidence/copy_capdetail_pages_to_t7.sh`, run from Terminal.app (iTerm
lost removable-volume access); it verifies every file against the manifest. **DONE, VERIFIED 2026-09-28: raw pages at `/Volumes/T7-2026/berkeley-data-raw/accela_capdetail_pages_2026-09-26/` (1,786 files, 0 mismatched, 0 extra; manifest copied alongside).** The scratch copy is kept until John says otherwise.
`stage_methods.load_planning` (JN-C): 1,786 `planning_filed` + 8,927 `planning_task` events (dated tasks only; pending
ones stay in the record's payload), 64 city-staff actors as written, 8,927 marks; no stage meaning at load;
`classify_all` skips planning events. 249 of 277 keyed documents now match a planning record. **Chain from raw:** gate
4,323 / 5,288 unchanged; structural gate halts on events only (147,232 vs live 136,519 = the 10,713 planning events),
completion set identical. **DONE (John unlocked): live v4 rebuilt** from the verified chain build (snapshot `keep_snapshot_2026-09-28_pre-v4-planning-rebuild.db` = sha 27c3e7e9, 136,519 events). Live sha **6edb337e** == build; integrity ok; 147,232 events; completions 4,072 / 4,323, BP 5,288; verifier PASS; **structural gate PASS** (events equal, 895-permit completion set equal). John to re-lock.

---

## 2026-09-28 — Stages look (read-only) + JN-A fills `raw_address` (build fix; live v4 not yet rebuilt)

Joining the 1,116 primary Planning applications to 32's 1,187 structures (live v4, read-only;
`scratch/2026-09-28_stages/join_planning_structures.py`, parcel identity incl. former APNs + canonical address): 323
applications reach a structure (279 parcel+address agree, 22 parcel only, 14 address only, 8 DISAGREE). Of 69 structures
with 5+ units: 35 reach exactly one application, 9 reach several (needs `capdetail_select`), **25 reach none** — 14 have
2014-16 permits whose approvals predate the harvest (Jan 2015 on); 11 recent ones (Logan Park 2352 Shattuck, 2150
Kittredge 169u, 2137 Dwight 58u, 2016 Ashby 50u, 2067 University 50u, +5) have no approval in the harvest — cause
unverified (ministerial? filtered? older numbering?). **Found:** JN-A never filled `events.raw_address` (0 of 89,108; the
CPRA files split the address). **Fixed:** `ADDRESS_PARTS` in JN-A's vocabulary composes StreetNumber/Name/Type when no
single address column exists → 89,032 filled (76 have none in the source). Chain from raw: all checks, gate 4,323 / 5,288,
structural gate PASS vs live. **Next:** rebuild live v4 (John); then look up the 11 missing approvals in the full Planning list.

---

## 2026-09-28 — Affordability: 22 projects sourced from the city's documents (John approved groups 1-3)

32 listed every attachment on 105 Planning records (1,419 files; its pager first read page 1 only, fixed in
`scripts/accela_grid.py`); Sonnet picked likely statements by filename, record and size; 32 fetched tier 1 (145 PDFs,
82 MB, `scratch/2026-09-28_affordability/tier1/`, sha256 in `tier1_all_manifest.csv`); Sonnet read them per project
(`read_tier1.py`, ~2.9M input tokens) for stated units by income level with page + quote. Each figure's source was then
chosen BY HAND (approval document first, else the latest city/applicant statement). **Ledger
`corrections/v4/affordability_rulings.csv`: +34 rows (A013–A046) over 22 projects:** group 1, 9 projects where the
documents agree with v2 (85 VLI); group 2, 5 approval documents that differ (e.g. 2128 Oxford 6 ELI + 34 VLI, not 47 VLI;
1367 University 5 VLI, not 39); group 3, 8 pre-approval statements (e.g. 1701 San Pablo 12/20/48 ELI/VLI/LI, not 110
VLI). 8 unknown rows `superseded`. **Held (still unknown):** 2720 San Pablo (documents describe a 25-unit building, v2 has
113), 2127 Dwight (BMR vs replacement units), 2538 Durant (the extracted figure contradicts its quote), 2001 Ashby (only a
feasibility analysis; not in the ledger). **Stored (John: "R2"):** all 145 source PDFs uploaded to R2 `affordability_forms/` with `scripts/upload_pdfs_to_r2.py` (now `--prefix`/`--out`, and its same-content test compares the MD5 ETag, not size); every public URL checked (145/145 sizes match; 5 sampled sha256 match). List: `data/derived/affordability_documents_r2_2026-09-28.csv`; the 34 ledger rows now carry `source_url`. The r2.dev host refuses Python's default user agent (403) — send a normal UA when checking links. **Open:** tier 2 (16 large files) for the held projects.

---

## 2026-09-28 — Planning milestones: `housing_rules.planning_record.milestones(record)` (John approved the rule)

Per Planning record, from the city's own Processing Status: **accepted** = the FIRST "Application Complete" (Completeness
Review/intake; `ACCEPTED`/`ACCEPT_TASK` now defined here and imported by `capdetail_select`); **entitled** = the ruling of
the HIGHEST body that ruled (City Council, else ZAB, else staff), and a denial there means DENIED, not entitled; the end of
the appeal period and the case closing stay separate dates; anomalies are FLAGGED, never corrected. Over live v4's 1,116
primary applications: accepted 959; entitled 888 (staff 800, ZAB 56, Council 32); denied 7; withdrawn/void 135; flags:
ended after entitlement 13, accepted before filed 6, closed "Approved" after denial 4, decided before accepted 4, entitled
without acceptance 1. Tests: 8 real records in `test_planning_record.py` (8/8; a staff-first rule fails 2). **Which
application speaks for a project** is still the selection in `capdetail_select`, and waits on 32's buildings and projects in v4.
John: skip capID discovery for the 4 stale permits absent from the list dumps (6 units).

---

## 2026-09-28 — Buildings stage: John's ruling on borrowed completions (middle option)

32's fold (`build_structures.py` @ `ca32762`) against today's chain build: 1,189 masters → **1,187 structures**;
1,236 non-masters attached; units counted once **5,439** (109 double-counted removed); Logan Park South fixed
(one structure, block-scoped); the "47 units / 40 permits with no parent" is absent (0 non-masters carry units).
It dated 22 structures (179 units) complete from an ATTACHED revision's final while the master never finaled.
**John, 2026-09-28: "adopt the middle option"** — a structure completes on its OWN master permit; a revision/-DEF
final never completes a building; where the master has an APPROVED "Building Final" inspection (3 of the 22)
that date is the completion; the other 19 are a named HELD set (not counted, not dropped). Basis: HCD's phase
rule. **John, same day, on Building Final results:** "Approved with Conditions" counts as approved (1 structure); "Partially Approved" does not (7 structures); any other result stays not-complete. 32 encoded the first ruling in `build_structures.py` with baseline `structures_baseline_2026-09-28_completion-ruling.json` (`0a2b9d5`: 2018-2025 851 structures / 4,005 units; NOT_YET_COMPLETE 197 / 945u; STALE_NEEDS_SOURCE 74 / 147u, of which the city lists 52 Closed Expired, 18 Issued, 0 Finaled) and is adding the second; then a JN stage and a
gated write. I exported the evidence file's parent links for 32's fold:
`scratch/2026-09-28_evidence/permit_parents.csv` (694 Sonnet-read parents new to it).

**DONE (`0a2b9d5`, dev).** The ruling is in `build_structures.py` (`completion_for`, comment citing John
+ the date) and the baseline is written: `data/baselines/structures_baseline_2026-09-28_completion-ruling.json`.
**2018-2025 at structure grain: 851 structures / 4,005 units**, against 860 / 4,099 under
MAX-over-all-events — the ruling removes 9 structures / 94 units that were credited to a finaled revision.
Basis across all 1,187: `master_finaled` 895, `master_building_final` **21** (not 3 — the 3 were the subset
of the 22 borrowed-completion cases; applying the inspection rule to EVERY master with no finaled event
finds 21). Not-complete is **271 structures / 1,092 units**, not 19 — the 19 were the rest of those 22,
whereas the ruling's set is every structure whose own master has neither a finaled event nor an approved
Building Final, a much larger class the 22 never bounded. Split by name (3c's point: "held" reads like the
deliberate +147 hold, and this is not that):
- **NOT_YET_COMPLETE** 197 structures / 945 units — master permit 2022+, plausibly still building. Nothing to fix.
- **STALE_NEEDS_SOURCE** 74 structures / 147 units — master permit pre-2022, still no completion of its own.
  (The 147 is a digit coincidence with the +147 held units; unrelated.)

**The stale tail is mostly LAPSED permits, not missing evidence** — answerable from data already held, before
any fetch. The Accela Building list dumps cover 70 of the 74, and the city's own status is **52 Closed Expired,
18 Issued, ZERO Finaled**. v4's inspection events add: 30 never inspected (36 units), 16 inspected with no
Building Final (75 units), 28 with a Building Final that was NOT approved (36 units; 54 Disapproved, 8
Rescheduled, 7 Partially Approved, 7 Cancelled, 3 Site Cancellation). 42 of 74 have a later master on the same
site, i.e. plausibly re-permitted. A read-only CapDetail pass (John approved queueing it) covers what only
CapDetail carries — current status, workflow dates, Related Records — into
`scratch/2026-09-28_stale_structures/`; raw pages kept, one retry each, no DB write and no ledger row.

**For John's ruling list, small:** `'Approved with Conditions'` is a Building Final result the ruling's wording
does not cover; the code matches `result == "Approved"` exactly. Exposure **1 structure / 1 unit**, so nothing
changes today. `'Partially Approved'` (7 structures / 7 units) sits behind the same wording and is treated as
not-complete.

**Baseline machinery, two fixes it needed:** a `--label` so a rule change APPENDS a same-day baseline instead
of editing one; and recording the parent-lane file's sha as part of the baseline's **identity** — without it
the checker compared a with-parents baseline to a without-parents fold and reported "the fold changed
behaviour on the same data — a code regression", a false failure of exactly the kind `CLAUDE.md` warns erodes
trust in checking. Parent lane imported: suffix 1019, model parent 163, cross-reference 59, net +5 attachments,
**316 cases claimed by both lanes with zero disagreement**.

---

## 2026-09-28 — Affordability statements: the listing was reporting 10 when the truth was up to 123

`scripts/list_affordability_statements.py` (`389f018`) lists which of the 33 projects with unsourced affordable
units have a statement on file. Read-only; **downloads nothing**. It reuses `harvest_plansets.py`'s proven
`read_rows`/`find_next`/`grid_size_bytes` + `IFRAME_ID` and deliberately NOT its `classify` (tuned to plan sets
at >=5 MiB, would reject a 0.08 MB statement).

**The bug 3c caught, and it was blunter than a stall.** 33 of 105 records came back at exactly 10 attachments
against 3 at 9 — a cap signature, not a distribution. The loop **tested `find_next` and never fired it**: no
`__doPostBack`, so the grid could not advance, and the content-compare guard (added after an earlier run
inflated one record to 80 by reading page 1 eight times) then correctly saw an unchanged page and stopped. The
guard against inflation was kept while the advance it guarded was dropped. Hand check first: ZP2022-0021 has
**46** files over 5 pages, ZP2023-0057 **51** over 6, ZP2024-0029 **21** over 3 — each listed as 10.
**Both halves are needed:** fire the pager, then require the grid's first row to CHANGE before reading a new
page. And the grid publishes its own page count in its numbered links, so a short read now **raises** instead
of returning a plausible short list — that silence is what hid this.

**Re-run:** 1,352 files across 104 records (was 562); nothing at exactly 10; CANDIDATEs 45 → **125 across 22
projects** covering 493 affordable units, 430.5 MB if all were fetched. `PLN2023-0033` retried clean (2
attachments). One record still errors — `ZP2022-0144` (proj12) — and it is the new guard firing. A model judges
which candidates are real sources; the script does not.

**ONE GRID WALK (`745f66c`).** The walk now lives in **`scripts/accela_grid.py`** — `open_grid` (the tab must be
activated with `handlePortletNavigation`; a plain `click()` does nothing and an un-clicked tab shows only the
upload widget, which LOOKS like "no attachments"), `declared_pages`, and `walk()` as a GENERATOR (a caller that
downloads must act while on the row's own page). `list_affordability_statements.py` imports it; so does the
fetcher. **`ZP2022-0144` then listed clean: 67 files.** Final listing: **1,419 files across 105 records, zero
errors.** Sonnet's judgment was made against 1,352 minus that record, so proj12's 67 files are unjudged.

**TIER 1 APPROVED AND FETCHING (John: "fetch tier 1").** `scripts/fetch_affordability_statements.py` — 140
files / 47 records / 76.4 MB into `scratch/2026-09-28_affordability/tier1/<record>/<filename>`, manifest
`tier1_manifest.csv` (project_id, record, filename, listed_bytes, bytes, sha256, likelihood, fetched_at,
status, local_path). **Tier 2 (16 files, 388 MB of ZAB reports/NODs) NOT fetched** — later, only for projects
tier 1 leaves unresolved. EXACT filename match, never fuzzy: fetching an unnamed file is fetching what was not
approved. Accela's filenames mostly carry **no `.pdf` extension**; magic bytes verified `%PDF`. Size checked
against the listing — a mismatch is reported rather than silently accepted, because a saved error page is
otherwise a "successful" download.

**DONE (`43f75fe`): 145/145 files, all verified real PDFs by magic bytes** — 140 from the main list (47 records,
76.3 MB) plus proj12's 5-file addendum on `ZP2022-0144` (5.9 MB), re-judged once that record listed clean.
Manifests: `tier1_manifest.csv`, `tier1_proj12_addendum_manifest.csv`. **Tier 2 not fetched.**

**⚠ MY SIZE CHECK WAS WRONG TWICE, and the lesson is the useful part.** The listed size is NOT measured: it is
the grid's DISPLAYED size (`"3.42 MB"`) converted back to bytes, so it carries that display's rounding — up to
~5 KB when MB was shown. A flat 2 KB tolerance flagged **21 correct downloads** as `SIZE-MISMATCH`. I then tried
to INFER the display unit from the value, which is **vacuous** — 0.01 KB is 10 bytes, so nearly any integer looks
like a 2-decimal KB value — and the same 21 failed again at a 7-byte tolerance. Now: size is a **1% sanity band**
(worst real delta 4,928 bytes on 1.2 MB = 0.39%) and the **integrity test is the file's own `%PDF` magic bytes**,
because a saved HTML error page is a "successful" download of nothing that no size rule can see.

---

## 2026-09-28 — Ashby BART affordability → UNKNOWN with provenance (APPLIED)

**John, verbatim "yes, mark Ashby BART unknown with provenance".** v2 asserts **309 VLI + 309 ABOVE_MOD** on
proj151's 618 units — a **50% planning target** carried in by `migrate_v1_to_v2` (2026-05-07), not an entitled or
cited figure. The site is pre-entitlement and the CapDetail harvest found **no Berkeley planning record on either
station parcel** (`053-1597-039-04`, `053-1703-009-00`), so there is no document to source a tier from.
**CLAUDE.md rule 1**: record unknown with provenance, never a filled figure. Ledger row **A900** already carries
the ruling; this is the v2 side.

**`scripts/migration/mark_ashby_bart_affordability_unknown.py`** (`43f75fe`, `--preview` / `--apply`):
`unit_program_affordability` id 137 (VLI) and 138 (ABOVE_MOD) → **`UNKNOWN`(6)** with provenance appended;
nothing deleted, 309+309=618 preserved (the SPLIT is what was never sourced), so a restore is two category ids.
`UNKNOWN(6)` is the established convention — 712 rows already use it. It ALSO rewrites
`project_versions.description`, which publishes the same unsourced claim (`"618 units, 50% affordable"`) — marking
the DB unknown while the explorer keeps printing 50% would leave the claim where the public actually reads it.

**Published effect, stated because it is large:** proj151 is **309 of the city-wide 1,085 VLI units (28%)**; that
total becomes **776**. `total_units` stays 618 — the units do not vanish, their TIER becomes unknown. **Table A is
unaffected** (RHNA credit is on BP issuance and Ashby BART has no BP); the explorer's affordability display is.

**APPLIED 2026-09-28** — John took the snapshot (`keep_snapshot_2026-09-28_pre-ashby-bart-unknown.db`,
19,931,136 bytes), unlocked, ran `--apply`, re-locked. Verified on a FRESH read-only connection:
ids 137/138 both read `UNKNOWN` 309u with the provenance appended, confidence 3; `v_projects_flat` proj151 reads
**total 618 · eli 0 · vli 0 · li 0 · mod 0 · market 0** (no tier breakdown at all, which is what "unknown" means
here — `market_units` also went to 0 because the 309 ABOVE_MOD half was the same placeholder); city-wide VLI
**1,085 → 776**; description rewritten; `integrity_check ok`, 1,106 projects, 909 affordability rows.
The write was transactional with per-row `rowcount==1`, refused unless each row still held the category it was
written against, and verified `vli=0 / total=618` before commit.

**Scope confirmed:** John, verbatim "yes, include the description rewrite" (relayed 2026-09-28) — which is what
was applied, so nothing to redo.

**REGENERATED, NOT PROMOTED.** `docs/explorer_data_v2_working.js` rebuilt from the corrected DB. The projects
diff is exactly one row and exactly the four expected fields:
`proj151  apn 053 165200105 -> 053-1597-039-04 · vli_units 309 -> 0 · market_units 309 -> 0 · description
rewritten`. Everything else in the projects array is byte-identical (1,099 projects, 2,254 documents,
developers 21 / architects 15 / owners 840 all unchanged). The served `docs/explorer_data.js` is untouched —
promotion is John's.

---

## 2026-09-28 — ⚠ Nine scripts were published as members of Berkeley's planning staff (`69926f1`)

Found while diffing the regenerated export, and **pre-existing — 8 of the 9 are on the live site now.**
The public Staff list is built from `project_events.observed_by`, which means *the person who marked this*.
Every ingest and fix we run stamps its own provenance token there, and the filter for that was **a list of ONE
known name** (`migration_v1_to_v2_20260507`), hard-coded in two places. So every machine attribution written
since 2026-05 has been published as staff:

| actions | projects | published as a person |
|---|---|---|
| 1,264 | 625 | `derive_inspection_events@2026-09-25` |
| 1,188 | 381 | `accela_planning_list_ingest@2026-09-25` |
| 290 | 202 | `permit_role_classifier@4eb77df+cpra_2026_ingest` |
| 289 | 289 | `capdetail_harvest@2026-09-26` |
| 78 | 63 | `cpra_master_permits_log_2026_ingest` |
| 18 | 14 | `planning_filter_gap_fix@2026-09-26` |
| 3 | 1 | `CC entitlement-event ingest 2026-07-10 (John-approved)` |
| 2 | 2 | `accela_verified` · `cc_bucket2_20260614` |

`derive_inspection_events` was **the most active "person" on the public site**, ahead of every real planner.

**A named list of one cannot keep up with writes it has never seen; a predicate can.**
`is_machine_attribution()` now serves BOTH consumers (the staff aggregation and the per-event display) and is
tested against all 10 machine shapes we have produced (`name@date`, `name@sha`, snake_case, bare `20YYMMDD`, the
words ingest/migration/classifier) and 15 real staff spellings (`Allison Riemer`, `MJ PSC`, `ADM`, `Timothy`):
**10/10 caught, 0/15 false positives.** After: 83 real names topped by `ADM` at 153 actions, and **zero events
name a machine as staff.** Nothing else in the export moves.

**ROOT CAUSE, named and left for a later step:** our writes should stamp provenance in `asserted_by`, not in a
column that means a person. The predicate stops the leak; it does not fix the semantics.

**Also noticed:** the served `docs/explorer_data.js` still carries proj151's OLD APN `053 165200105` (1099 Ashby
Ave) — the promotion predates the parcel fix (`b2cb743`). It corrects itself at the next export + promotion,
which is John's call.

---

## 2026-09-28 — John's second ruling: a conditional Building Final counts · the 74 stale structures resolved

**John, verbatim "yes, adopt your Building Final recommendation"** (`745f66c`): `Approved with Conditions`
**counts** as an approved final — a conditional final is still a pass, the city finaled the work.
`Partially Approved` **does not** — part of the work did not pass. Every other result stays not-complete.
Moved figures: **2018-2025 structure grain 852 structures / 4,006 units** (was 851 / 4,005); basis
`master_finaled` 895 · `master_building_final` **22** (was 21); NOT_YET_COMPLETE 197 / 945 unchanged;
STALE_NEEDS_SOURCE **73 / 146**. New baseline APPENDED: `structures_baseline_2026-09-28_ruling2-buildingfinal.json`.

**The fold now excludes `planning_filed` / `planning_task`.** Live v4 was rebuilt 2026-09-28 with those 10,713
planning events (sha `6edb337e`, 147,232 events). This fold is about BUILDINGS and a planning record is not a
building permit. It changes nothing — planning keys are **disjoint** from permit keys (0 overlap, 0
classifications) so none could become a structure — and the check is that **every invariant came out identical
on the rebuilt DB** (1,189 masters → 1,187 structures, 1,236 attached, units-once 5,439).

**The 74 STALE_NEEDS_SOURCE structures: read-only CapDetail pass, 70/70 fetched, zero failures**, raw pages kept
in `scratch/2026-09-28_stale_structures/` (`queue.csv`, `local_evidence.csv`, `stale_structures_capdetail.csv`):
| structures | units | category |
|---|---|---|
| 29 | 31 | expired, later master permit on the same site (re-permitted) |
| 23 | 35 | expired, no successor found |
| 10 | 66 | Issued and still inspected 2024+ — genuinely still building |
| 8 | 9 | Issued then quiet before 2024 |
| **0** | — | finaled-but-missing-from-CPRA |
The "still building" 10 hold 66 of the 141 units; the largest is **B2021-04232, 2902 Adeline, 54 units, last
inspected 2026-09-22** — a live construction site, not a data problem. CapDetail's status agreed with the list
dump on **all 70**. Four of the 74 are absent from the Building list dumps (`B2017-03768`, `B2018-05100`,
`B2018-05101`, `B2019-00017`, 6 units) — they need capID discovery, a separate step. **No DB write, no ledger
row:** John rules on what changes.

**A near-miss worth recording:** my workflow lookup searched for tasks named "final" and "expiration" and
returned **zero on all 70** — building records have neither. The closing tasks are **`Certificate of Occupancy`,
`Inspection`, `Issuance`**. A wrong key returns a silent zero, the same shape as the pager bug; re-derived from
the saved pages, no refetch. What they say: **CO has NO disposition on all 70**, `Issuance` reads Issued on all
70, `Inspection` is blank or Auto-Closed. So the workflow adds no completion evidence here — consistent with the
2026-09-26 finding that the CO task carries no disposition even on finaled buildings.

---

## 2026-09-28 — Regex permit classifier RETIRED (step 1 complete)

Every consumer of `housing_rules.permit_role.classify` was switched to the model-read evidence
(`housing_rules.permit_effect`, HCD definitions) one at a time, each compared before and after:
`multiunit_master_list` (`9d2913b`, census 287 → 309 projects), `derive_co_from_inspections` (`3a57761`),
`adu_mh_cohort` (`b3fb851`, 874 → 868 ADU parcels), JN-I (`f836219`, new baseline), JN-J (`00f4c97`,
new baseline), JN-C's display cells (`62ec2fd`) and `stage_methods.classify_all`'s unused regex branch
(`d2c0bbf`). JN-D and the one-time 2026 v2 ingest were sequestered (`f46a3b6`; `26cb42f` untracked five
files that commit swept in). Then `permit_role.py` + `test_permit_role.py` moved to
`scripts/superseded/housing_rules__*.py` (SystemExit banners); `housing_rules` no longer exports
`classify`/`net_units`; `gate_canon_uniqueness` now names `permit_effect.py` as the one home of "permit role".
**Verified each step by the chain from raw:** JN-A 4/4, conservation verifier PASS, baseline gate
4,323 / 5,288, structural gate PASS vs live; 50 unread events unchanged (inspections on permits absent
from the CPRA feed). Smoke tests pass.

**Still regex, deliberately:** the v3 curriculum (`scripts/build_v2/`, `housing_predicates`, `cpra_dedup`) —
teaching material, Tier C. v2's `@112cb03` verdict layer is a separate, older classifier.
**Then (John: "do a, b"):** the four applied one-time migration scripts that still carried their own `HOUSING`
regex (`ingest_planning_scope_a`, `preview_accela_planning_ingest`, `ingest_master_permits_log_2026`,
`fix_planning_filter_gap`, all already run) sequestered to `scripts/superseded/migration__*.py`;
the "housing filter" check now passes. **Correction (same day):** `gate_canon_uniqueness` has SIX checks, and "address key" still FAILS (pre-existing: `modules/address_normalizer.py` and the v3 curriculum's `scripts/build_v2/s0_keys.py` define their own); I misread a truncated output as "5/5". **Resolved same day (John):** both copies are outside live machinery (the Feb-2026 teaching notebooks' `modules/` package; the v3 curriculum), so the gate now names them as exceptions per rule (`ALLOWED`); it passes 6/6, and a planted new copy still fails. Ashby BART's affordability row (A900) corrected to the station
parcels (`ae519bc`); status stays unknown, no planning record exists on either parcel.

---

## 2026-09-28 — Affordability tiers sourced · `corrections/v4/affordability_rulings.csv`

v2's 47 affordable-tier rows sorted by sourcing. **Approved (12 rows, 255 units):** group A (10 rows, 180u, checked in
June vs Accela Density Bonus Eligibility Statements / an Affordable Housing Compliance Plan) + A2 (3000 Shattuck VLI 17,
1974 Shattuck VLI 58 — model reading of the stored DBE statements, quotes kept). **Unknown with provenance (12):** Ashby
BART's 309 (a planning target, John) + group B's 11 projects, whose stored forms are all TABULATION forms. **Finding:
Berkeley's 1.E tabulation form never states affordability** — tiers live only in the Density Bonus Eligibility Statement
or the Affordable Housing Compliance Plan. Still open: group C (17 projects, 734u, no document held) and 2550 Shattuck
(only full plan sets held). **Next source: harvest the DBE statements / AHCPs from each housing planning record's
Accela attachments** (32's harvester reaches those pages). Model reading cost ~$0.25 (28 forms, fingerprints verified).

---

## 2026-09-28 — UC and BART rulings sourced (John approved) · `corrections/v4/classification_rulings.csv`

New ledger of classification rulings, each with source document and quoted passage. **UC x4 EXCLUDED** from RHNA/APR
(2200 Bancroft, 1950 Oxford/Anchor House, 2400 Bowditch/Anna Head, 2556 Haste/Heumann House student building): HCD APR
FAQ, student-restricted housing is group quarters; UC permits its own housing. **BART x2 COUNTED** (1750 Sacramento /
North Berkeley BART, Ashby BART): the City's Housing Element counts both stations' development toward RHNA ("Pipeline
Sites"), and the City issues the building permits (B2025-05534/05535) — this REVERSES v2's unsourced bart_project
"exclude" description. Checked: no publisher ever applied the BART exclusion (only tour styling reads bart_project), and
the BART permits are not yet in the July CPRA files, so no published figure changes. **HELD (John): People's Park's
~100-unit supportive-housing building** (SAHA) — counts only if the City issues the permits; confirm the permitting
authority. Not yet wired into a build step (v4 has no projects to attach them to until the buildings stage).

---

## 2026-09-28 — v2 inventory; inspections + stored documents load into the build (`e146382`)

**v2 inventory (John approved the split):** CARRY as sourced evidence — documents, inspections, entitled program
(185 projects), affordability tiers (to ledger WITH sources), developers/architects/applicants, parcel lineage (53),
address history, **fees and people (John: keep and EXPAND — CapDetail fees section; workflow `marked_by` = staff)**.
RE-DERIVE — projects/permits/versions/stages/verdicts, planning events (from 32's CapDetail harvest), owners and
assessed values (assessor), parcels, 2026 planning queue, geometry (kml/). DROP — empty tables, quarantines, v2's
21 hand structures. **Classifications (95):** 73 name the state-law pathway (density bonus 54, SB 330 15, SB 35 2,
AB 2011 2) -> re-derive from planning records (Jev pathway question, these 73 as its test set); UC 4 + BART 2 ->
ledger rulings WITH sources (they drive the RHNA exclusion); 16 tour bookkeeping tags stay with the tours.
**Loaded (JN-C, after dedup, before classify):** 47,411 inspection events from the 1,300 harvested JSON files (2
rejected with reasons; every file's run conserved; matches v2's 47,413); 306 stored R2 documents -> new v4 table
`documents` (all belong to PLANNING records, so they link once the CapDetail harvest is in the build). v2's other
"documents" were ~1,245 attachment listings (re-derive) and 704 CPRA provenance rows (dropped). Chain in scratch:
all checks + GATE PASS (4,323 / 5,288). **Live v4 not yet rebuilt with this evidence.**
**Then (same day): parcels, assessed values, owners into the build** (`stage_methods.load_parcels`, JN-C): 29,134 assessor rows -> 29,122 v4 parcels (12 exact duplicates, 0 rejected) with APN identifiers and assessed values; owners file 28,870 rows -> 28,534 owner_of_record actions (25,523 actors: 24,199 people, 1,324 organizations), 336 not on a current parcel (re-plats), recorded with reasons. 97.4% of permits (32,056) join a parcel via the identifiers. Chain from raw: all checks + GATE PASS, counts unchanged. **Inspections now TRACKED in git (John).** **Re-plat lineage loaded** (`abbe5bb`): 25 former APNs + Logan Park condo split (candidate) + Acheson's 4 pre-split APNs as former parcels; +237 permits join; **604 permits on 166 APNs still unjoined** (`scratch/2026-09-28_evidence/unjoined_apns.csv` — mostly big buildings' condo/new parcels, e.g. B2019-03689 2100 San Pablo). **DONE: live v4 rebuilt with evidence + parcels + lineage** (snapshot `keep_snapshot_2026-09-28_pre-v4-evidence-rebuild.db`; live sha 27c3e7e9 == verified build): 136,519 events (89,108 CPRA + 47,411 inspections), 29,127 parcels, 306 documents, 25,523 owners; completions 4,072 / 4,323, BP 5,288; verifier PASS; **STRUCTURAL GATE PASS for the first time** (rebuild identical to live). John to re-lock v4. Former open item: `data/raw/accela_inspections/` was GITIGNORED ("regenerated by future runs") but is now a build input —
it exists only on this Mac; John to decide: track it (13 MB) or archive a pinned copy.

---

## 2026-09-27 — Disk headroom (boot disk ~5.8 GB free; tour recorder wants >= 20)

Done: 7 scratch v4 DB copies deleted (identical to live v4 / snapshot); `.venv-new` (stale copy) and `.venv-old`
(py3.12, pre-consolidation) deleted — active `.venv` verified. Free: 5.8 -> 7.4 GB.
**PENDING (John approved "all four"): move to `/Volumes/T7-2025/berkeley-data-archive/`** the 120 June-Aug
`databases/keep_snapshot_2026-0[678]-*.db` (2.6 GB) and pre-September `scratch/2026-0[678]*` (~1 GB): copy,
verify SHA-256 per file on the T7, then remove from the Mac. BLOCKED: writes to T7 give "Operation not permitted"
(known: iTerm updated on disk while running -> relaunch iTerm, then retry). Remaining disk use is outside the repo
(`~/cleanup_report/cleanup_report.md`).

---

## 2026-09-26b — Build inputs declared and refreshed to the July productions (John adopted)

JN-A reads exactly three files, SHA-256 pinned: the 2026-07-07 NextRequest 26-1971 productions (2018-22 and 2023-25
re-runs + the new 2025-to-2026-07-07 window). 40,243 rows -> 107,374 events (conserved, anchors re-pinned) -> 89,108
after dedup; 32,897 permits. **2018-2025 completions identical to the May inputs (4,072); +251 finaled Jan-Jul 2026 ->
4,323; BP issued 5,288 (+146 in 2026).** Baseline `reconciliation_baseline_2026-09-26b.json`; A->B->C->F reproduce it
(GATE PASS). Executed notebooks committed. Structural gate still halts vs the LIVE v4 DB (locked, old state) —
**DONE same day: live v4 rebuilt from the chain** (John unlocked; snapshot `keep_snapshot_2026-09-26_pre-v4-rebuild.db`, sha ea1bef0b; live now sha 4ef44a64 == the verified build; 89,108 events, all classified from model evidence; completions 4,072 / 4,323, BP 5,288). `verify_jn_a_conservation.py` re-pinned (inputs from the DB's sources table): PASS. 32's structures preview (1,126 structures / 5,249 units) predates this and is being re-run. John to re-lock v4.

---

## 2026-09-26 — v4 build classifies from model evidence; four regex-era layers retired (John, `212b0ab`)

JN-C default = model-read evidence (HCD definitions); JN-F = dedup47 + ledger (192 rulings) only. C2, C3 Shattuck,
C3 ADU-tail, C-multifamily -> `scripts/superseded/v4__stage_methods_regex_layers.py`, `corrections/v4/superseded/`.
**New baseline 2026-09-26** (July kept): completions 4,229 -> **4,072**, BP issued 3,945 -> **5,144** (old chain set
recovered counts on the finaled event only, so large buildings were missing from the issued side). JN-C + JN-F
reproduce it from raw (GATE PASS). **Structural gate halts vs the LIVE v4 DB** — locked, still regex state; rebuilding
it is a gated write for John. **Open:** Logan Park South +69 double (buildings stage — needs John's go to 32); 47 units
on 40 permits with no counted parent; 2000 Dwight held; permit_role.classify still used by multiunit_master_list,
derive_co_from_inspections, JN-D/I/J, ingest_cpra_2026; JN-C prose still describes the regex; the build's CPRA glob
still matches all five files (the 4,072 was computed on the two May files).

---

## 2026-09-26 — HCD definitions adopted; every permit re-read; ledger amended (John)

**Definitions = HCD's APR FAQ** (`scripts/housing_rules/reading_rules.py`): separate living quarters; group
quarters (dorms, student-restricted, assisted living/residential care as a group arrangement) are NOT units;
completions GROSS, removals separate. **Re-read under them:** Jev all 32,897 + Sonnet 5,773 routed (≈$11.60) →
`data/derived/permit_effect_evidence_2026-09-26_hcd.json` (read by `housing_rules.permit_effect`). Eval: Sonnet
**202/206**, Jev 196/206. **Ledger (John):** B2018-02623 2→3 (HCD gross; 1 removed) and NEW B2022-04366 1367
University = 39 (city note: separate kitchens per unit); checksums 191/637. **2000 Dwight HELD** (113; care
license/plans check). Mini-dorm B2018-03160 stays 1 pending John.
**Scratch v4 rebuild with model labels + ledger: 4,070** (2018–2025) vs July baseline 4,229. Gap = HCD group
quarters (2100 San Pablo −96, 2000 Dwight −113 held, 2435 San Pablo −40) + building-level cases the four
regex-shaped correction layers used to patch (they now REFUSE: C2, C3-Shattuck, C3-tail, C-multifamily) — e.g.
2510 Channing −40, Logan South counted twice +69. Diff: `scratch/2026-09-26_tierB/permit_diff_vs_live_v4_hcd.csv`.
**NEXT:** translate the four refused layers' INTENT into ledger rulings or structures-stage cases (not regex patches).

---

## 2026-09-26 — Every permit read by model: Jev (all) + Sonnet (the 4,747 that need reasoning)

**Evidence file:** `scratch/2026-09-26_llm_permit_eval/permit_effect_evidence_2026-09-26.json` — 32,897 permits
(all unique CPRA permits): Jev effect + confidence + unit range for every permit; Sonnet effect, net dwellings,
parent_permit, cites, reason for 4,747 routed (Jev said creates/demolishes/subpermit, any units, or confidence
<0.8, excluding numbered -REV/-DEF children whose parent is in the permit number). 0 errors either engine.
**Cost:** Jev $1.66 measured + Sonnet ≈ $7.50 vs ≈ $52 all-Sonnet. Jev eval: category 183/189 vs Sonnet 184/189;
found Sonnet's 5/5 hidden dwellings in 1,000 alterations. Code: `scripts/llm_permit_effect.py` (`f339acb` + resume).
**Result, per PERMIT (not yet per building, no ledger applied):** 1,174 permits create dwellings (5,444 gross);
finaled 2018–2025: 830 permits, **3,940 net units** vs v2 4,225 / v3 4,310 / v4 4,229 — the gap is expected to be
building-level (phases, expired completion permits, ledger rulings) and is the structures stage's to reconcile.
847 Sonnet answers link to another permit (edges for 32's structures stage).
**NEXT:** retirement list of regex classifiers (file by file, for John's approval); 32 builds structures on the
edges; Jev on the CapDetail harvest awaits John's direct approval to 32 (pathway, is-housing, Void/Continued comments).

---

## 2026-09-26 — Classify permits by MODEL, not regex · agreed division of work (3c + 32)

**Result (205 human-ruled permits: 190 grounded_counts + 18 v2 human verdicts + traps; claude-sonnet-5, Batch):**
definitions prompt 201/205 held-out · cold (no prompt rules) 198/206 · eight regex-style "reading tips"
195/206. Paired: definitions fixed 3 cold misses, broke 0; tips were suppressive (confirmed independently at
project grain by 32). Remaining misses need facts outside the permit record. Code: `scripts/llm_permit_effect.py`
+ `scripts/housing_rules/reading_rules.py` (DEFINITIONS only) — commit `c3d4f2d`. Eval + runs:
`scratch/2026-09-26_llm_permit_eval/` (eval_set.csv, run1, run1_norules, run2_definitions).
Full run of all 32,897 unique permits measured at **≈$52** (861 in / 146 out tokens mean).

**Agreed between sessions 3c (permit grain) and 32 (project grain), John deciding:**
1. NEXT: 1,000-permit random sample of permit_role "alteration" (~$1.60) to measure hidden units
   (400 alteration events already mention ADU); then John decides the $52 full run.
2. Store BOTH the city's unit field and the model's count; flag disagreements in their OWN structure,
   NOT v4 `divergences` (that table is us-vs-oracle only).
3. Model answers = versioned evidence file read by the build; rebuild + diff. Never write into the
   locked DBs.
4. Order: sample → John's call → full run (emits parent_permit + cites) → 32 builds the STRUCTURES stage
   using those permit cross-references as edges (not APN, which re-plats). 32 does not cluster before then.
Cautions: 32's 95% is agreement with v2, not accuracy; the filed→accepted interval needs the CapDetail fetch
(~95 of 14,936 visited), not classification. API: Batch only (serial `llm` throttled the key 2026-09-25).

---

## 2026-09-26 — Machinery repair begins: 40 scripts sequestered, v1 archived

**Why:** the full read of all 304 scripts + schemas (`docs/audit/2026-09-26_machinery_and_schema_audit.md`)
found the published outputs contradict each other because every concept is re-derived per script, rules
are enforced only in prose, and CKAN chose 413 v2 projects. Agreed direction (John, 2026-09-26): resume
the v4 plan as a BUILD (sources + corrections ledger -> DB), v2 becomes its output; repair in small,
careful, verified steps.

**Done (repo only; no canonical DB written):**
- **40 scripts -> `scripts/superseded/`** via `git mv`, each now starts with `raise SystemExit` / `exit 1`:
  destructive (`migrate_v1_to_v2.py` unlinked live v2; `update_housing_data.py`), 14 dead v1-era, 21
  applied one-time writes (incl. the 3 CKAN-anchored ADU ingests), 1 broken, + `paste_all.sh`/
  `paste_remaining.sh`. Verified: no live script/notebook/config imports or calls any; housing_rules
  tests pass; publishers compile.
- **v1 archived:** `databases/archive/berkeley_housing_analysis.db` (+2 April pre-snapshots), read-only,
  sha256 identical, integrity ok. Verified vs v2 first: projects 179/179, fees 441/441, docs 1,406 (+17 in
  `_quarantine_documents`), survey notes 9/9. **v1-only data exported** to `data/reference/v1_*_2026-09-26.csv`
  (249 SF YIMBY rows; 50 empty B2025 permit stubs). `00_config/config.yaml` repointed. Three v1 notebooks
  (MASTER_ANALYSIS, A3, F1) carry an ARCHIVAL banner. The two 0-byte root stubs (`./berkeley.db`,
  `./berkeley_housing_analysis.db`) removed.

**Held for John:** (1) `04_reporting/D2_dashboard_data_export.ipynb` (unguarded overwrite of the published
datasette DB, but linked from `docs/technical-archive-2026.html`); (2) `permitpipeline.ipynb` +
`parcels_active_housing_permits.ipynb` (destructive to berkeley.db, but the ONLY builders of `parcel_zones`).

**⚠ CLAUDE.md is now wrong in two places (needs John's OK to edit):** "there is no v2->v4 migration and
never was" (the 2026-06-26 handover planned exactly that); "units_affected is 100% NULL" (287 set).

**Write lock APPLIED (John: yes):** `berkeley_housing_v2.db`, `berkeley_housing_v4.db`, `berkeley.db`,
`parcel_facts.db` are `chmod a-w` (verified: write -> "readonly database"; reads fine). No cron/launchd/
scheduled task writes them (license snapshot writes CSV only). **To do an approved gated write:** John runs
`chmod u+w databases/<db>`, then re-locks with `chmod a-w`. The Claude Code deny rules were NOT added: auto
mode blocks an agent editing its own permissions (correctly). John adds them by hand (snippet in chat
2026-09-26); until then chmod is a visible speed bump, not a wall, since an agent could chmod back.

**Deny rules ADDED by John** (`.claude/settings.json`, backup `.bak-2026-09-26`): `Bash(chmod:*)`,
`Bash(git push:*)`, `Edit(/databases/**)`, `Write(/databases/**)`. Tested 2026-09-26: chmod, git push
--dry-run and a Write into databases/ were all refused. The lock is now a wall for the agent; John unlocks
in his own terminal.

**Acheson Commons status, verified 2026-09-26 (read-only):** four buildings, 205 units, all finaled
2022 in CPRA — A B2015-02995 37u (rehab, 2022-08-05), B B2015-02998 35u (2022-10-20), C B2015-03000 65u
(2022-10-25), D B2015-03005 68u (2022-03-04). **v4: RESOLVED** (all four new_unit masters, 205u). **v2: NOT
resolved** — B = proj900 and D = proj902 are correct; **A and C have no v2 project** (the 102 missing units);
**proj178 "2131 University" is an umbrella row** (205u, stage=completed, NO completion date, no permits,
4-APN cell, apn_normalized NULL) that overlaps B and D. Effect: CO-based outputs (Explorer, APR) are short
102u in 2022; stage-based outputs (KML, state pages, stage totals) double-count B+D (103u) via proj178.
Fix belongs to the build (project = Acheson Commons, four structures), not a v2 patch, unless John wants
the site corrected sooner.

**CLAUDE.md corrected (John: OK, `2205c78`):** v4 migration planned 06-26 and RESUMED 09-26 as the build; Acheson resolved in v4 only, left for the build's structures stage (John: no v2 patch); units_affected; v1 archive path.

**v4 REPRODUCTION CHECK (2026-09-26, throwaway `scratch/2026-09-26_v4_repro/`, canonical DBs untouched):**
copies of JN-A/B/C/F run with inputs PINNED to the two May CPRA files (the notebooks' glob now also matches
the three July reruns: 72,445 rows, 55% duplicate; an undeclared-input hazard). **Ingest + dedup reproduce
EXACTLY** (32,202 rows -> 85,793 events, 4 conservation checks PASS -> 82,923 after dedup). **Classify
differs by design:** RULE 5.5 (4eb77df, 2026-08-07, rules-v2) classifies 113 finaled conversion-ADU events;
82 were already adjudicated in the ledger, **31 permits / 33 units are new beyond the ledger.** Its commit
queued a v4 re-classification that never ran. **JN-F HALTS (guard working):** 188/190 ledger rows apply;
2 conflict with RULE 5.5 — **B2020-01591** ledger 2 ("two attached carports to ADU's") vs classifier 1
(RULE 5.5 is always +1); **B2022-03366** ledger 1 (one JADU) vs classifier 2 (from the city's UnitsAdded=2).
The ledger is right in both. RULE 5.5 defect: it asserts +1 but net_units then reads UnitsAdded.

**NEXT (small, careful) — John's ruling needed:** let explicitly-flagged ledger rows override the classifier
(amend these 2 rows with a `supersedes_classifier` note; the apply step honors only flagged rows), re-run the
chain, and APPEND a 2026-09-26 baseline whose delta is documented (RULE 5.5: +31 permits). Still held for
John: D2 notebook; the two `parcel_zones` notebooks. Throwaway DB (124 MB) kept until then.

---

## 2026-09-25 — ⚠ CORRECTION: the ingest read 1 of 5 CPRA files · 177 finaled permits still missing

**My error, caught by a parallel session.** `ingest_cpra_2026.py` reads only
`BP_Annual Permit Report-2025-2026-07-07.xlsx`. The repo also holds **2018-2022** and **2023-2025**
windows, each with a 2026-07-07 rerun, **in place since May**. I called the 2025-2026 file "the
feed" throughout, ran a membership test against it alone, and reported a whole-corpus negative as
"verified, not inference." The test was sound; the **scope** was wrong.

Consequence: I told John the 102 missing Acheson units were "a gap my ingest could not reach" and
belonged on the CPRA filing list. **Wrong — they are unlinked records in files we have held for
months. It is an ingest job, and it comes off the filing list.** B2015-03000 even carries a clean
`UnitsAdded=65`, so no classifier question arises for it.

**The real gap, across all five files deduped on permit number:**

| | |
|---|---|
| unique permits | 32,897 |
| classified `new_unit` | 1,213 |
| **absent from v2** | **321** |
| **...of those FINALED (built)** | **177** |
| units in the finaled-but-missing | **~836** ⚠ upper bound |

Largest: **B2019-05608 163u** (finaled 2024-10-24), **B2016-03894 152u** (2018-07-31),
**B2016-05125 107u** (2022-08-09), **B2022-01111 81u** (2024-04-09), Acheson C 65u.
By final year: 2018:3 2019:12 2020:10 2021:16 2022:11 2023:25 2024:26 2025:11 **2026:63**.

⚠ **836 is an UPPER BOUND, not a figure.** Several are phases of one building ("Phase 1 of 2",
"Phase 3") and a few are classifier false positives — a 3-unit solar install is in the list. It
must be de-duplicated per building before anyone quotes it.

⚠ **The five files are 55% duplicate rows** — 72,445 rows for 32,897 unique permits, because both
reruns republish their whole windows. De-duplicate on permit number before counting anything.

**The forward-edge claim still holds:** nothing after 2026-07-07 is in any file, so Aug/Sep 2026
remains genuinely absent.

**NEXT:** re-run the ingest across all five files (it already dedupes by `permit_number IS NOT NULL`
against v2, so it is additive and safe), then re-verify. **Not done — John's call.**

---

## 2026-09-25 — Stage derived from events · 214 units un-buried · zero projects now read "withdrawn"

**Applied: 16 stage moves** (`scripts/migration/preview_stage_from_events.py --commit`; the apply
path shares the preview's logic so what is reviewed and what is written cannot diverge). Snapshot
`keep_snapshot_2026-09-25_pre-stage-derivation.db`.

| stage | before | after |
|---|---|---|
| under_construction | 9 | **19** |
| **withdrawn** | **5** | **0** |
| entitled | 37 | 33 |
| in_review | 69 | 67 |
| completed | 838 | 839 |

Verified: integrity ok · 0 FK violations · **0 projects without a stage** · documents unchanged at
2,255/790 · **0 changes to co_issued_date, bp_issued_date, filed_date, entitled_date or total_units**.

**Root cause, traced: `migrate_v1_to_v2.py:257` mapped `'auto-closed'` to `project_withdrawn`.**
Accela emits "Auto-Closed" when it closes a workflow TASK, always beside a "Documents Uploaded"
status. **All 64 `project_withdrawn` events came from that line; none was a real withdrawal.** Four
projects — **214 units** — were shown dead on the public site: 2902 Adeline (inspected 2026-09-22),
2016 Ashby (2026-09-16), 2127 Dwight, 2587 Telegraph. Events were **re-typed** to `status_update`,
never deleted: the observation is correct, only the interpretation was wrong (the ADR-002 line
between append-only evidence and classification). Source mapping corrected.

**And the mapping was wrong in BOTH directions** — a genuine Accela `Withdrawn` had no entry and
fell through to the default, so real withdrawals sat buried as `status_update` while fake ones were
typed as withdrawals. `'withdrawn': 'project_withdrawn'` added. The 6 buried ones need no
correction: 2136 San Pablo (125u) withdrew a 2019 proposal and had a 2021 six-story version
**approved**; 2200 Fifth withdrew and re-filed. **A withdrawal applies to a RECORD, not a project.**

**⚠ TWO BUGS JOHN'S SITE KNOWLEDGE CAUGHT — the data asserted both confidently.**
The draft proposed marking **1914 Fifth (257u)** and **2420 Shattuck (132u)** *completed* on 2017
Building Finals. John: *"1914 Fifth Street is a parking lot; it doesn't look like any change has
occurred at 2420 Shattuck."* The permits prove him right — 1914 Fifth's finals are **"DEMO OF
EXISTING WAREHOUSE"** and **"GRADING & PAVING PARKING LOT ... BEER GARDEN PATIO"**; 2420 Shattuck's
is **"Commercial Restaurant T.I. for Giovanni's"**, a pizza fit-out. Two guards added:
1. **A passed Building Final is NOT a completion.** All five permits carry
   `completion_verdict='ambiguous'` — ADR-002 had already ruled them out and the fallback bypassed
   it, on **50 projects**. Completion now comes from `co_issued_date` alone.
2. **Evidence must postdate the project's own `filed_date`.** A project inherits the SITE's whole
   permit history; a 2017 parking-lot final says nothing about a tower filed in 2023.
Both projects correctly stay `in_review`. **Lesson: the record describes PARCELS, not projects, and
a parcel's history outlives whatever is proposed on it.**

**Also today:** inspection events derived (+1,264; construction visible on 629 projects, was 18);
`Built Year by Year` corrected — it is **private parcels only** (0/19 BART, 0/14 EBMUD, 1/52 UC,
22/197 City) and **stops at 2016** while its slider runs to 2026.

**NEXT:** re-run `export_explorer_data_v2.py` + `generate_apr_v2.py`, diff published numbers, review,
deploy. `docs/explorer_data.js` still dates from **2026-09-08**.

---

## 2026-09-25 — SWAPPED. v2 is now the corrected build; document links intact; 2026 permits complete

**Live `databases/berkeley_housing_v2.db` = the corrected build**, verified byte-identical to
`rebuild_2026-09-25_v2_corrected.db`, integrity ok, **0 FK violations**. The superseded first build is
archived at `keep_snapshot_2026-09-25_buggy_build_superseded.db`; the clean pre-ingest state remains
at `keep_snapshot_2026-09-25_pre-cpra-2026-ingest.db`.

| | BASE | BUGGY (archived) | **LIVE** |
|---|---|---|---|
| projects | 909 | 1,180 | **1,099** |
| permits | 995 | 1,323 | **1,215** |
| 2026 CO projects | 2 | 103 ⚠ | **47** |
| CO years moved | — | 5 ⚠ | **0** |
| CO before BP | 0 | 3 ⚠ | **0** |

**DOCUMENT LINKS INTACT — verified, not assumed.** `documents` links to projects directly via
`documents.project_id` (there is no join table). **2,255 documents across 790 projects, identical in
BASE and LIVE: 0 lost, 0 changed counts, 0 orphaned.** The ingest only inserted projects; it never
touched `documents`. Re-check with the per-project count diff before any Explorer regeneration.

**A symmetric PROMOTE rule was added, and it mattered.** If an explicit `UnitsAdded = 0` is
authoritative enough to VETO a new_unit, an explicit `UnitsAdded > 0` on NEW-construction work is
authoritative enough to ACCEPT one. The classifier returns `ambiguous` for text it cannot read —
2808 Ninth St's *"Construct a detached garage with a living unit above"* reads as "ADU=Yes but no
corroborating description language" — while the city's own field says 1. Without it the feed silently
omitted a **72-unit apartment building (B2023-00774)** and a finaled **2025 completion
(B2022-01596)**. 7 promoted, 4 genuinely new; the non-dwelling guard still blocks *"Temporary Power
Service for construction use"* despite its `UnitsAdded=83`.

**2026 COVERAGE AUDIT vs the Accela sweep (fresher than CPRA — runs to 2026-09-21):**
168 dwelling-creating 2026 records; **every ISSUED or FINALED one is now in v2.** The 11 flagged as
absent are all filter false positives (wall heaters, sub-panels, an EQ valve, a patio cover, a
kitchen remodel). **2026 completions = 47.**

**What is genuinely NOT modelled, and it is a design question not a bug:** **153 in-progress
applications** for new dwellings — 36 Under Review, 38 Corrections List Issued, 66 Closed, 7 Open,
4 Pending Payment, 2 Approved w/Conditions. These have no issued permit, so they are not projects
under v2's model. They include **3032 Mabel (3 new SFRs)** and **2649 Benvenue (3 ADUs)**. The
entitlement intake now lives in `planning_queue_2026` (514 rows).

**STRUCTURAL GAP: the CPRA feed ends 2026-07-07.** 59 of the 164 unmodelled records fall after it —
August and September 2026 are outside the feed entirely. Re-request, or drive that window from Accela.

**NEXT (not yet done):** re-run `export_explorer_data_v2.py` + `generate_apr_v2.py`, diff the
published numbers, review, then deploy. Nothing is published yet — `docs/explorer_data.js` still
dates from **2026-09-08**.

---

## 2026-09-25 — CPRA 2026 ingested · ⚠ LIVE DB HOLDS THE BUGGY BUILD, SWAP PENDING JOHN

**Gated by John:** full housing scope for the BP report; intake-only for the Master Permits Log plus
a re-request for its empty columns. Full record: `docs/audit/2026-09-25_cpra_2026_ingest_result.md`.

**The classifier stopped guessing.** The BP feed supplies Work Type / OccType / ADU / UnitsAdded —
over the same 8,039 rows **ambiguity falls 82.7% → 15.4%**, new_unit 184 → 447. That is the measured
case for extending the CapDetail extractor to capture the same fields elsewhere.

**A regression was caught by the evaluation, and it mattered.** The first build loaded all 447
new_unit rows. Two bugs: (1) this feed's **`ADU=Yes` marks a parcel that HAS an ADU, not a permit
that creates one**, so `CONVERT EXISTING METER PANEL` classified as new_unit with the source's own
`UnitsAdded='0'` — **100 of 447** were pools, seismic upgrades, temp power, a burned bus bar;
(2) attaching those to completed projects **moved real completion dates**, because `co_issued_date`
is MAX over finaled events — **122 Avenida Dr jumped 2018 → 2026**, 5 projects changed CO year.
That made v2 **wrong** where it had only been incomplete.

**Fixed at the ingest boundary, NOT in `housing_rules.permit_role`** (shared v4 classifier, own
tests, CLAUDE.md says import-never-redefine): 121 rows vetoed and written to
`data/reference/cpra_2026_vetoed_zero_units.csv` for review rather than dropped; permits that would
move an existing completion get their **own sibling project** on the same parcel per the
SHADOW-vs-ADU-PAIR rule. **Verified: 0 projects change CO year.**

**⚠ STATE RIGHT NOW — the live DB is the BUGGY first build.** Overwriting it was denied by the
auto-mode guard (Irreversible Local Destruction), correctly. The corrected database was built on a
separate file and verified instead:

| | live `berkeley_housing_v2.db` | `rebuild_2026-09-25_v2_corrected.db` |
|---|---|---|
| projects | 1,187 | **1,101** |
| permits | 1,323 | **1,211** |
| 2026 CO projects | 103 (inflated) | **45** |
| CO-year regressions | **5** | **0** |

**ACTION NEEDED FROM JOHN: approve replacing the live v2 with the corrected build.** Snapshots exist
either way (`keep_snapshot_2026-09-25_pre-cpra-2026-ingest.db` = the clean pre-ingest state).

**Accuracy vs the HCD oracle (comparison target, never a source):** 2024 **694 vs 707 (98.2%)**;
2025 recall holds **92.9%**, units **588 vs 491 = 119.8%**. Precision reads lower (93.9% → 79.3%)
but the projects we hold that the APR omits are largely **real and large** — 2001 Ashby, 2000
Dwight, 1367 University — so that is oracle incompleteness, not mistakes.

**Master Permits Log creates nothing.** Its unit/BMR/density-bonus/entitlement-date columns are
**100% empty** (measured). 514 rows → new `planning_queue_2026` table; 54 `application_submitted`
events only where a housing ZP/PLN record matches a known project.

**⚠ The 2024 "207%" I flagged was MY measurement error, not a data problem** — the reconciliation
was settled 2026-06 (CY2024=709/CY2025=532/CY2026=216). Three bugs in `eval_cpra_2026_accuracy.py`:
(1) **missing the UC exclusion** — proj170 1950 Oxford is 772 beds with a 2024-08-21 CO and is exempt
from APR counting, so 1,466 → **694** vs the oracle's 707 (98.2%); (2) the APR's **own duplicate
rows** summed twice (2001 Ashby and 2000 Dwight each appear twice in 2025), so oracle 2025 984 →
**491**; (3) using a row's `YEAR` when `CO_ISSUE_DT1` was blank, sweeping in 268 entitlement/BP rows.
Fixed and re-run. 2025 now reads 588 vs 491 = **119.8%** — we hold more than the APR reports, the
expected direction once the ADU tail is modelled.

**Still wrong, not hidden:** 20 rows carry a documented floor of 1 unit; 8 of 185 new projects have
no coordinates; the feed ends **2026-07-07** so Aug/Sep completions are absent; `bp_issued_date` now
populates from 213 new events so the RHNA 6th-cycle boundary needs re-checking (bar stays held).

**After the swap:** re-run `export_explorer_data_v2.py` + `generate_apr_v2.py`, re-baseline the
deploy gate, then the 2025/2026 CO tour is buildable.

---

## 2026-09-25 — Tour-grade readiness: 2025 CO tour is buildable, 2026 is blocked by an un-ingested file

**Assessment:** `docs/audit/2026-09-25_tour_grade_data_readiness.md` (read-only; nothing written).

**The capID is NOT missing — we hold 67,494 of them.** `capdetail_href` is present on **96.8% of
Building** and **99.9% of Planning** real records. The gap is that nothing visits those URLs, and the
one thing that does (the inspection scraper) keeps ONLY the inspection table, discarding CapDetail's
parcel/APN, owner, work type, occupancy type, unit counts and **Related Records**. Extending that
extractor is the highest-leverage change available: one visit would (a) make the MH Planning↔Building
join exact, retiring the tracker's address-join weakness, (b) feed the **starved** classifier —
`permit_role.classify` returns **4,321 of 4,856** finaled 2025-26 permits as `ambiguous` on
description alone, and its 22 `new_unit` hits include a 400-amp upgrade and two solar installs — and
(c) yield APN, hence geometry without address matching.

**Inspections: 206 of 7,845 issued/finaled 2025-26 permits = 2.6%.** Closing that is ~85 hours of
scraping for a signal `Finaled` already gives. Keep them **targeted** — their unique value is proving
a project is genuinely under construction *before* it finals (how we know 2808 Ninth is really being
built). Fetch for watched cohorts only.

**2025 CO tour — BUILDABLE NOW.** 98 projects, **96 geocoded (98%)**, 100% have address + units. Only
gap is stories (11%), derivable from BP description + assessor at 3.5 m/story.

**2026 CO tour — BLOCKED, and the fix is an INGEST not a scrape.** v2 holds **2** projects with a 2026
CO; Accela shows **1,136 finaled permits in 2026**. v2's permit feed stops 2025-12-11. The data is
already in the repo: **`BP_Annual Permit Report-2025-2026-07-07.xlsx`, 8,047 rows running to
2026-07-07**, never loaded. Also un-ingested: **`2026 Master Permits Log.xlsx`**, 9 entitlement sheets
carrying New Units / Demolished Units / Total Units / BMR by tier / Density Bonus / SB 9 / SB 684.

**Middle-housing tour — BUILDABLE NOW**, 31/32 geocoded (miss: 1312 Addison). Caveat to state on the
tour: footprints are generated squares at parcel centroids, and **nothing is built yet** — it is a
tour of intentions.

**Ranked next:** (1) ingest the 2026 BP report [gated write] · (2) extend the CapDetail extractor ·
(3) build the 2025 CO tour · (4) build the MH tour with Overture footprints · (5) run the extended
scraper over cohorts · (6) ingest the Master Permits Log entitlement sheets · (7) do NOT chase
blanket inspection coverage.

---

## 2026-09-24 — Middle Housing, eleven months in: 31 projects, largest is 4 units, ZERO built

**John asked for the updated list** of applications under the Middle Housing Ordinance (effective
**2025-11-01**, up to **8 units on almost any parcel**), with entitlement/BP/inspection/CO state.
Last check was 26 applications with the rest unknown.

**Answer, Accela sweep through 2026-09-19: 32 records / 31 distinct projects.** New tracker
`scripts/middle_housing_tracker.py` (re-runnable) → `data/reference/middle_housing_tracker.csv`.

**The funnel:** 17 Approved · 9 still in review · 6 withdrawn/closed/incomplete · **19 addresses with
a construction BP · 7 issued · 0 passed a Building Final.** **Zero completions, zero COs.** Three
permits at these addresses *are* finaled — two panel upgrades and a re-roof; none is the project.
That trap is why the tracker classifies permits **construction vs incidental**; the naive address
join reports "3 built" and is wrong. Real construction has started at exactly one site: **2808 Ninth
St**, setbacks and anchor-bolt inspections approved 2026-06-11.

**The finding that matters: nobody is building 8 units.** Largest proposal is **4** (2834 Eighth, a
warehouse conversion, still pre-application). **9 of 31 projects add dwellings; 21 add none; 1
REMOVES one** (2215 Grant, "decommission of one attic unit"). **Net +16 dwellings**, none built. The
ordinance is functioning mainly as **a major-addition pathway for single-family homeowners**.

**Scale check — ADUs are doing ~7× the work** in the same window: **217 ADU building records, 35
issued, 15 FINALED** vs middle housing's 0. The accessory path is delivering units today, and it
touches no commercial parcel.

**Method discipline:** Planning↔Building joins on normalised address (no shared key in the Accela
list view) — evidence of a permit AT an address, not proof of the same project; every description is
printed for eye-checking and counts are stated as "addresses with a construction permit". Unit counts
are **hand-read** into `data/reference/middle_housing_units_reviewed.csv` (a regex first pass
over-counted by 7 — it read "addition to an existing duplex" as adding units); records missing from
that file print **UNREVIEWED** rather than being guessed. Inspection coverage is partial — the
tracker prints a harvester queue (6 issued permits need fetching).

**PROJECT BRIEF written** — `notes/2026-09-24_PROJECT_least-disruptive-paths.md`: paths to new
housing that least affect the small commercial district, on four evidence streams (middle housing ·
ADUs · block-level density · Sanborn history). **Top missing join: the MH and ADU cohorts are not
mapped to the real 1,119-block layer**, so we cannot yet say which blocks absorb gentle density.
Also outstanding: `notes/Elmwood-housing-argument.md` counts the Elmwood as 93 Census blocks; on the
real layer it is **73-74** — re-baseline `JN-M_corridor_density` before publishing from it.

---

## 2026-09-24 — Sanborn maps fetched: the Elmwood strip was vacant in 1911, one story in 1950

**The historical block record we went looking for exists, and it records STORIES.** Sanborn fire
insurance sheets draw every building footprint with its story count, construction material and use.
Fetched from the Library of Congress IIIF service (public domain).

**What is free, verified not assumed** — being *catalogued* at LoC is not being *digitised*.
Probing the item API: **1911 (`g00419191102`) and 1950 (`g00419195002`) serve images; 1917 and 1929
return `resources: 0`.** The prior note's "CC can fetch all 12 editions" was wrong and is corrected.
**1929 is now the highest-value item behind John's UC / ProQuest login** — it splits the 39-year gap.

**Sheet numbers are stable across both editions here** (read off each edition's own street index):
**179** = College even side 2800–2958, **180** = College odd side 2801–2939. Sanborn block numbers
carry across too (5359, 5346, 5363–5365, 4152–4154).

**The finding — Elmwood commercial core, block 5359, College between Russell and Ashby:**
**1911 = empty lots.** Four detached dwellings set back in the block interior; the College Ave M.E.
Church on the corner across Russell; the strip does not exist. **1950 = continuously built, 2901–2953
plus the bank at 2950 — and the numeral in every footprint on that frontage is `1`.** Material grades
southward frame → brick → reinforced concrete, a build-order signature. So the strip was infill into
an already-settled residential neighbourhood, went up single-story, and **has not gained a story in
the ~75 years since.** A measured statement about built form, where the corridor debate runs on
intuition.

- `scripts/fetch_sanborn_elmwood.py` — reproducible fetch (jpgs gitignored, sha256 manifest committed)
- `scripts/gen_sanborn_elmwood_figure.py` → `docs/images/elmwood_sanborn_1911_1950.jpg`
- `data/reference/elmwood_sanborn_1950_storeys.csv` — the transcription
- `notes/2026-09-24_sanborn_elmwood_1911_1950.md` — full read, caveats, next steps

**Next:** georeference 179/180 onto the real city-block layer from `scripts/city_block_index.py`, then
historical FAR = Sanborn stories × footprint area ÷ block area, versus the modern figures. Read the
residential blocks (5333, 5347, 5332, 5364, 5363) as the control group.

---

## 2026-09-24 — DEPLOYED `49e8c21`: header states the thesis, four CTAs, Explorer tab deep links

**Shipped to main `49e8c21`** (from dev `7a3b194`), gate **18/18 PASS**. dev and main both 0/0 with origin.
Propagation lags; verify with `curl -s https://berkeleybuild.com/ | grep -c hero-cta` (non-zero = landed).

**Header rewritten — and it was WRONG on scope.** The old tagline started the pipeline at *entitlement*,
one stage too late: the site tracks `app_filed` and the legend opens at pre-application. Now
*"application, entitlement, building permit, move-in day — independently reconstructed from the city's
own records. See if what you believe about new housing matches what Berkeley is actually building."*
⚠ **That sentence lives in FOUR places** — the `<header>` plus three meta tags generated from
`site_meta.py` `DESC`. Change all four together and rerun the generator or the page and every shared
link disagree.

**Hero caption now states the thesis, not the mechanism:** *"Green is finished; blue is rising now.
Every other color is paper — approved, and not built. Purple is UC Berkeley, our largest developer,
free from city regulation. Magenta is BART."* Two corrections from the draft: **green is finished,
blue is under construction** (not "blue is built"), and **BART is magenta** — orange already means
*entitled*, the commonest paper stage. UC-largest verified: **5,010 beds / 4 projects** vs NX Ventures
1,592, Panoramic 1,177.

**Four calls to action**, always-underlined (hover-only affordance would fail the ~39% on touch):
corridors → `#tours` · **`explorer.html?tab=spatial`** · `explorer.html` · **`?tab=projects`**.
Numbers verified against the served data: **905 projects / 14,659 units are the NON-UC figures**
(909 − 4 UC; 19,669 − 5,010 UC beds). **Dropped "with plans"** — only **49 projects** carry an
architect's plan set (192 plan-set docs; 703 projects have only untyped documents). Plan-set harvest
is the real gap there.

**`?tab=<id>` deep links added to `explorer.js` — plus the fix that makes them work.** `showTab()` only
toggles CSS; Leaflet cannot size a map inside a hidden container and the lazy renderer fires on first
CLICK, so `?tab=spatial` opened an empty tab. The handler now calls `renderSpatialMap()` +
`invalidateSize()` after layout settles. Any page/email/Reddit post can now link a named tab.

**SPELLING: 69 British → American across 14 files** (colour/coloured, neighbourhood, labelled,
organis*, analysed, programme, modelling, behaviour, centred). `Colour` predated this session in
`index.html` and was propagated rather than noticed. ⚠ **`deploy_gate.py` asserted on the literal
`"Colour shows where each project stands"`** and would have failed the deploy; it now counts **both**
spellings. **Grep the gate and generators before changing any user-visible site string.** Memory:
`american-spelling-not-british`.

**Two checks queued:** (1) the traffic baseline predicts daily bandwidth falls **~90% (1.1 GB → ~100 MB)**
now the two autoplaying mp4s are gone — if not, the model in `docs/audit/2026-09-22_traffic_baseline.md`
is wrong; (2) whether the four CTAs move path-level traffic off `/` (baseline ~22 real pageviews/day,
53% on `/`). CF token expires **2026-10-22**.

**Next:** Housing Headroom rework — physical buildability independent of zoning, and a meaningful
separation of religious / industrial / government / commercial / special-agency land.

---

## 2026-09-22 — DEPLOYED: hero loop first, one shared legend, Google out of the page-load path

**Shipped to main `a637153`** (from dev `1c30f2f`), gate 18/18 PASS. Live propagation lags the push
(Fastly `max-age=600` + Cloudflare) — verify with a hard refresh, not immediately.

**The homepage problem, measured:** it autoplayed **99.7 MB below the fold** (`campanile-adeline-shattuck.mp4`
69 MB + `tour-elmwood+college+bancroft+shattuck-s2n.mp4` 31 MB — both `needs_rerecord: true`, pushpin-era,
both invisible to a visitor), and repeated the 128-word colour legend **10×** = 1,280 words, **54% of the
page's video text**.

**Done:** hero `docs/videos/hero-shattuck-loop.mp4` — 17 s / **2.71 MB** / seamless (tail crossfades into its
own head, verified first-vs-last frame), cut from the current 2026-09-07 `1-Shattuck-S-N.m4v` render at
214–232 s (2190 Shattuck + 6 boxes + street labels in frame). Muted/playsinline/poster, holds on the poster
under `prefers-reduced-motion`, sits **above the buttons** — first thing a visitor sees (John's call).
Legend → one `<details>`. Two mp4 blocks removed from the page (files untouched on disk). `id="tours"` added.
**10 YouTube thumbnails self-hosted** to `docs/img/thumbs/` — `i.ytimg.com` was handing Google every visitor's
IP + Referer on page load, before any click; `<noscript>` iframes → `youtube-nocookie`. **The page now makes
zero third-party requests on load.** First paint mobile **102 MB → 3.0 MB**; HTML −18%; visible words 2,400 → 1,866.
`docs/explorer.js` `?project=<id>` deep link (`ca03ea8`) shipped in the same deploy.

**Two gate bugs found and fixed (`scripts/deploy_gate.py`) — the real reason to run a gate, not read a diff:**
(1) the per-block "every YouTube video carries the colour legend" assertion would have **blocked this deploy**;
replaced by "exactly one shared legend, naming every stage". (2) video ids came from `youtube\.com/embed`, which
**does not match `youtube-nocookie.com/embed`** — after the privacy change that check would have passed
**vacuously**; ids now come from `data-yt`. (3) NEW check: *every local asset the page references is in the
commit* — `*.mp4` is gitignored (`.gitignore:111`), so the hero could have sat on disk, been absent from the
commit and **404'd on the homepage**, with `deploy.sh`'s untracked warning blind to it because *ignored ≠ untracked*.

**`CLAUDE.md` media rule CORRECTED** (`436cfa2`): it said every repo-tracked `.mp4` was "a stale old-approach
artifact → delete" — false, and following it literally would have deleted two videos the live site served.
Now distinguishes full-length renders (YouTube + T7 masters, never tracked) from short web-served loops
(≤20 s / ≤5 MB, tracked deliberately, need `git add -f`), with a dated inventory.

**Videos 8–12 still need RE-RECORDING** — content, not text. All five have source KMLs (`tours.json` calls
Kennedy `unsourced`; **that is wrong** — `kml/tours/panoramic-kennedy-legacy.kml` exists; re-point that entry).
#9 June Shattuck is "no-icons era" = **no labels**; #10 recorded 09-07 but `has_pushpins`; #11/#12 May 2026,
pushpins. Re-record from existing KML via `build_tour_package.py` → YouTube (that is what finally retires the
two 100 MB local mp4s).

**Also this session (not deployed):** `notes/2026-09-22_dfw_voice_video_prose_trial.md` — all 12 flyover texts
in DFW's voice, **status for-review**. Measured finding: where the original had substance the rewrite expands
1.3–1.8×; where it had a stub, **4.6–16.9×** — the voice only works where there was already a conceptual knot.
Recommendation: apply to 4 entries (UC #3, San Pablo #7, 17-Largest #10, Elmwood #12), not 12, behind a
`<details>` so the essay is opt-in. `notes/2026-09-22_save_berkeley_shops_event_survey.md` — Aug 2025 → Sep 2026
chronology; corrects **Raimi + Associates** (City's $600k CZU consultant) vs **Rohini Kumar** (SBS treasurer),
and dates the ignition to the **20 Aug 2025 corridor-specific Workshop #2**, not the generic 1 May workshop.

**Housekeeping:** permission allowlist pruned 258 → 39 rules (195 dead one-shot exact strings) + 24 read-only
prefixes in `.claude/settings.json`; `git push`/`merge`/`gh api`/`python3 -c` wildcards removed as dangerous.

**Next:** (A) re-record #8–#12 + re-point the Kennedy catalog entry. (B) decide the DFW trim-to-four.
(C) optional: deck-sentence + `<details>` two-tier text for the 7 current tours.

---

## 2026-09-21 — Multi-unit master list: three CPRA productions never fetched; Accela census refreshed to today (NOT committed)

**Trigger:** the Excalidraw stage-duration drawing shows 40 of 214 multi-unit projects — a milestone-COVERAGE
limit (`bp_issued` on 36/909, `entitled` on 59), not export staleness. Full plan + CPRA drafts:
`notes/2026-09-21_multiunit_master_list_plan.md`.

**Found (Gmail, read-only):** the July BP refresh was NextRequest **#26-1971** (the 07-03 note mis-recorded it as
#26-1972) and was **fulfilled 2026-07-07 with 3 xlsx** — never downloaded. Likewise **#26-2375** Rent Board
registry (fulfilled 08-17; the 08-27 entry below still says "pending") and **#26-2367** corridors geodatabase
(08-26). All behind NextRequest sign-in; John retrieving today → `data/raw/cpra-downloads/`, `data/raw/rent_board/`,
`data/raw/corridors/` (dirs created). #26-2321 answered 09-04: the City "does not have a way to track" streamlining
provisions — do not re-ask. Memory note `nextrequest-fulfilments-go-unfetched` written.

**Premises corrected:** CPRA BP feed = 8 yrs (2016/2018–2025), `Issued`-only — expired/cancelled absent by
construction. NO planning feed exists (~100 hand-pulled ZP/PL/DR/ZC in v2).

**Accela census (`data/raw/accela/date_range/`, built 07-03/04) carries STATUS:** 61,818 building permits
2015–2026-07 (Finaled 39,772 · Closed Expired 12,889 · Issued 7,820) + 13,230 planning (2,287 Zoning Permits).
Cross vs CPRA's 5,380 issued-not-finaled primaries: 5,204 found → **3,694 Closed Expired, 1,277 Issued, 230 Finaled**.
First-pass multi-unit universe: 132 ZP/UP ≥5u, 92 CPRA new-construction ≥2u, 23 active B records ≥2u not in CPRA.

**Sweep run today** (`sweep_recent_permits.py`, now takes `--start/--end`; defaults unchanged): 2026-07-04 → 09-21,
40/40 windows ok, 0 empty, 0 retries → +1,203 building / +196 planning records (append-only). New multi-unit filings
NOT in v2: PLN2026-0155 (2032 Francisco, SB330 40u), PLN2026-0184 (3120 Shattuck, SB35 mod 65u), ZP2026-0091
(2336-38 Dwight, 10u). Unit-count mods on tracked projects: ZP2026-0077 1899 Oxford 222u (v2: 212), ZP2026-0076
2712 Telegraph 60u (v2: 57); B2026-03228 1750 Sacramento 124u phase BP (v2: 739u, no BP date); B2026-03747 temp
power at 2442 Haste (v2 "Under Construction", `bp_issued_date` NULL). **Caveat:** the grid keys on FILING date —
older records keep their July status; a per-record status pass (~100 multi-unit records) is queued after Track C.

**#26-1971 retrieved (2 of 3 files):** `BP_Annual Permit Report-2025-2026-07-07.xlsx` (Post Date 1/1/2025–7/7/2026;
8,035 permits, 2,133 new, 2,097 issued + 1,946 finaled in 2026 — closes the 2026 gap to July 7; e.g. 2442 Haste
B2025-03529 38u issued 2026-05-20, 2016 Ashby B2024-01268 50u issued 2026-03-26) and `..._2023-2025_rerun-2026-07-07.xlsx`
(same window re-run: +278 Finaled statuses; dates did NOT move — 0 real Finaled-Date changes, 1 Issuance-Date change.
An earlier "167" here was a NaT!=NaT string-compare artifact, corrected 2026-09-22.). **No status column delivered**
→ CPRA Request B stays live. Third file RETRIEVED 2026-09-22 (`..._2018-2022_rerun-2026-07-07.xlsx`, 3.63 MB): it was never broken — the browser
click failed but the `/download` endpoint served it with a signed-in session. It is the 2018-22 re-run, identical
permit set, 0 real date changes, 6 gained Finaled Status. **All #26-1971 files are now on disk; no re-release needed.**
Finding: `Finaled Status='Finaled'` with NO Finaled Date grew 706 -> 985 in the 2023-25 window between productions —
all 278 newly-finaled rows lack a date, so Finaled Status alone is not a completion signal.
Ledger in `data/raw/cpra-downloads/README.md`. Not ingested.

**Track C BUILT (read-only):** `scripts/multiunit_master_list.py` → `data/derived/multiunit_projects_2026-09-21.csv`
(+ `multiunit_records_`): census (Building 62,999 / Planning 14,900) + 4 CPRA productions (32,897 permits, latest wins;
roles via `housing_rules.permit_role`) + v2 matched by permit / canonical APN / `normalize_address` (+ ±10 house-number
tolerance flagged `address~10`); Planning records grouped by shared verbatim description when address-less. **390 projects
≥2u (281 ≥5u, 170 ≥50u) from 547 records; 182 in v2, 208 not.** Worklist not-in-v2 ≥5u = 151: **20 filed 2022+ with
address** (1998 Shattuck 599u ZP2022-0175 Closed; 2480 Shattuck 111u; 2159 Dwight 68u Approved; 3120 Shattuck 65u;
1652 University 26u Approved; 2330 Prince 23u In Review; 2338 Dwight 10u …), 48 filed 2022+ address-less (need the
detail pass), 83 pre-2022 (39 Approved — v2's pre-2022 coverage gap). 45 unit disagreements vs v2 flagged (description
counts vs v2, review not error). 228 active records carry a July status → per-record pass.

**All three productions RETRIEVED (evening):** #26-2367 corridors gdb — 99 component files fetched via the per-document
`/download` endpoint (needs signed-in session cookie + browser UA + Referer + ~1.5 s pacing; the tokenized email links only
open the viewer) → `data/raw/corridors/raimi_corridors.gdb/` (5.0 MB, **8 layers**: housing_element_sites 382 = the 6th-cycle
sites inventory, project_area_parcels_data 495, dev_potential 335, Opportunity_Sites 258 w/ 63 fields, rent_controlled 1,098,
use/zoning_gplu, ZoningDistricts 42; UTM 10N; README there). #26-2375 Rent Board → `data/raw/rent_board/`: **41,279
registered units on 11,618 APNs** (Unit Designation 73%, Type of Coverage, unit counts, bedrooms, tenancy start, rents) +
112,353-row tenancy history (README there). Session cookie file in `scratch/2026-09-21/` — delete after use.

**Also found + retrieved: #26-2306 Clariti/RFP production (48 files, 107 MB, released 08-13, never downloaded)** →
`data/raw/clariti_rfp/` (README there): RFP forms, Appendices C–G, scoring guide + vendor scores, draft .mpp schedule, six
competing vendors' proposals. **Missing from the production: the executed Clariti contract and Clariti's own proposal** →
follow-up on the thread. #26-1638 (06-05, closed in 80 min, no docs) unidentified — check on portal.

**Track D RUN (evening): `scripts/refresh_record_status.py`** — per-record CapDetail re-read (plain HTTP via
`record_status_scraper.parse_record_info`; the census `capdetail_href` is a complete URL, no discovery needed) on the 307
active/address-less multi-unit records: **307/307 ok, 0 failed, 25 statuses changed vs the July census** (5 Issued→Finaled
incl. 2538 Durant, 2212 Ashby; 2716 Haste Approved→**Closed Expired**; 2700 Shattuck ZP2024-0058 In Review→**Appealed**;
2955 Shattuck / 3101 Sacramento / 2455 Telegraph → Pending Final Action; 1750 Sacramento PLN2024-0010 Closed→Approved).
Snapshots → `data/raw/accela_record_status/<rec>.json` + append-only `_history.jsonl`. Master list now OVERLAYS these
(`status_source=capdetail`, work_location fills the address): **293 projects ≥2u** (was 390 — address-less Planning rows
merged), **194 in v2 / 99 not (55 ≥5u; 24 filed 2022+)**, address_missing 157→2, needs_status_refresh 228→77.

## 2026-09-25 — CROSS-SESSION REVIEW: a classify() defect, bounded; the real target is LINKING

A peer session (johngage-b3) challenged the CO harvest's role gate. Six exchanges, both sides read-only on
canon, every claim checked by the other. Net: **one script fix made, two canon fixes recommended but NOT
made, one filing item cancelled, and three of my own figures retracted.**

**FIXED (commit f65dcdc, my script only):** a permit carrying ADR-002 `completion_verdict='completes'` can no
longer be excluded by the role gate. Two real completions had been reported as `final_but_not_housing` —
proj179 Logan Park North (237u, B2019-05574) and proj164 1752 Shattuck (72u, B2023-00774), both `completes`
with EVIDENTIARY basis. Both now classify `agrees`, inspection date matching v2's `co_issued_date` TO THE DAY
(2022-01-14, 2026-05-26). 1914 Fifth correctly REMAINS excluded (no `completes` permit — it is a parking lot),
so the override did not reopen that false positive. Role preserved as `ambiguous+verdict_completes` so the
disagreement stays visible. 47 permits honoured this way. `final_but_not_housing` 67 projects/1,081u -> 28/722.

**ROOT CAUSE — two defects in `housing_rules.permit_role.classify` (canon, NOT patched):**
1. **A dirty ADU flag outranks structured evidence.** B2023-00774 carries `ADU='Yes'` (a feed data error on a
   72-unit building) alongside `WorkType='New'`, `UnitsAdded=72`, `NumberUnits=72`, OccType R-2. RULE 5 fires
   on the flag and returns `ambiguous`, discarding all three.
2. **`NumberUnits` is never read.** B2019-05574 has `UnitsAdded` blank but `NumberUnits=135`.

**BLAST RADIUS, measured — much smaller than first reported:**
- **Published CO figures: UNAFFECTED.** `v_projects_flat.co_issued_date` gates on the MATERIALIZED
  `completion_verdict` column; a SQL view cannot call `classify()`. STEP 3's CPRA-evidentiary re-derivation
  (85 ambiguous->completes) independently caught what the classifier missed. Of a 74-permit/829-unit envelope
  of finaled-but-suppressed permits, only **5 match the defect signature, ~1-2 genuine misses, 1-2 units.**
- **The master list is NOT exposed to defect 1.** `net_units` short-circuits: `'ambiguous'` is not in its
  zeroing list, so a present `UnitsAdded` returns immediately. B2023-00774 IS in the master list with its
  correct 72 units; the misrating costs it a label, not its count.

**THE TWO CANON FIXES — John's call, ranked:**
- **FIX 1 (ADU precedence): DO NOT.** 43 permits relabelled, **0 units recovered**, and it re-labels roles
  ADR-002 materialized its verdicts against. All risk, no yield.
- **FIX 2 (read `NumberUnits` when `net_units` returns None): worth doing, TRACKED PROJECTS ONLY**, with a
  **same-building MAX guard** (not a `-DEF`/`-REV` filter — B2019-05575 and B2021-03302 are distinct master
  permits on the SAME South Building, both carrying NumberUnits=69; proj157 has the same shape at 52 each).
  Full recovery set 210 permits/1,848 units: 4 permits/242u collide, 35/642u clean, **171/964u (52%) are not
  linked to any v2 project** — where no within-project guard can fire.
  **Untracked remainder: QUEUE, DO NOT COUNT**, per the settled precedent in
  `docs/audit/2026-06-14_step3_cpra_evidentiary_rederivation.md` ("69 CKAN-only held as ingestion-backlog
  findings — NOT adopted"). Tracked-only scope ~884 units. Happy-path test B2015-02998; regression test the
  Logan Park South pair.

**CANCELLED FROM TOMORROW'S CPRA FILING: the 102 Acheson units.** A claim originating with a third session
(berkeley-data-32) held that none of the five Acheson permits was in the CPRA feed, making them a records
request. **False.** Per-file test: B2015-02995 (A, 37u), B2015-02998 (B, 35u), B2015-03000 (C, 65u) and
B2015-03005 (D, 68u) are ALL in `BP_Annual Permit Report-2018-2022.xlsx` (held since May) and its 07-07 rerun;
absent only from the 2023-2025 and 2025-2026 windows. 32's membership test was sound — it tested the
2025-2026 file, whose window starts 2025-01-01 — but its quantifier generalised one file to the whole feed.
**It is an INGEST job, not a records request.** 32 may have scoped other work on the same wrong belief.

**MY OWN FIGURES RETRACTED:**
- "the most consequential finding of the day" — overstated; it does not reach published figures.
- "multiunit_master_list EXPOSED" — wrong; `net_units` short-circuits.
- **"150 of 726" was built on an OccType R-2/R-3 filter that is UNSOUND IN BOTH DIRECTIONS** — B2019-05575
  types an eight-story mixed-use residential building as "A-2 Assembly: Food or Drink Consumption".
  **Do not rebuild any housing filter on OccType.** Every OccType-gated count I quoted is a floor, not a scope.

**WHAT THIS ACTUALLY POINTS AT: the LINKING backlog.** Acheson Bldg C carries a perfectly good `UnitsAdded=65`
and never enters any recovery set — its 65 units are missing for one reason, that no v2 project is linked to
it. The peer's 102 Acheson units and my 564 untracked permits are one problem from two sides, and it is worth
more than either classifier fix.

**Feed hygiene note:** the five CPRA files hold **72,445 rows but only 32,897 unique PermitNumbers — 55%
duplication**, because the reruns republish whole windows. Always `drop_duplicates('PermitNumber', keep='last')`;
the peer's inflated 263/2,344 came from omitting it.

**Still open for John:** (a) the two canon fixes above; (b) the N1 notebook vs `c90b7f2` contradiction —
N1 says "Finaled = CO", c90b7f2 says "a passed Building Final is NOT a project completion", and N1 produced
the published CY2024 = 709; (c) **124 published COs never audited by the inspection trail** — the largest
untouched piece, which the peer explicitly declined to claim.

---

## 2026-09-23 (later) — PHASES 2 + 2b COMPLETE: 1,300 inspection files; 128 ADU completions no units-list could find

**Phase 2: 743/743 succeeded.** The 6 network timeouts that tripped the consecutive-failure guard ALL succeeded on
retry — the CLAUDE.md retry rule doing exactly what it says (a failure is not evidence until retried).
**Phase 2b: 288 succeeded, 21 skipped (`requires_auth` — Accela gates those records behind a login).**
Inspection files **117 -> 1,300**.

**`data/derived/co_from_inspections_2026-09-23.csv` — 653 projects from 1,300 permits:**
| class | projects | units |
|---|---|---|
| fills_gap | **52** | **745** |
| agrees (+-7d) | **530** | 2,259 |
| disagrees_small / large | 5 / 15 | 121 / 526 |
| no_building_final | 51 | 1,443 |

**The agreement HELD as the sample grew 4.5x** (388 -> 530 projects, still essentially all exact-day). ADR-002's
`permit_role_classifier @ 112cb03` is independently corroborated at scale. The trail's value is gaps + conflicts.

**PHASE 2b PAID OFF — the ADU blind spot was real.** Of 299 harvested ADU permits carrying a BLANK `UnitsAdded`
(invisible to every units-based target list), **139 have a Building Final row and 128 an APPROVED one — 128 dated
ADU completions**, spread 2018-2026 (2024: 22, 2025: 21, 2026: 15). None would have been found by filtering on
`UnitsAdded`. This is the ADU/infill tail that CLAUDE.md flags as the reason the RHNA bar is coverage-limited —
now with dates.

**564 harvested permits are not in v2 at all** (up from 197 -> 361 -> 564 as the harvest grew).

**Next:** the gated write, proposed as ONE step: build the `inspections` table (Layer A, designed 2026-05-23, never
built — 1,300 files still homeless), add approved `Building 1200 Building Final` as ADR-001's top completion tier,
backfill the 52 gap-fills. Then John reviews the 6 single-permit conflicts and the untracked completions.
Still open from 2026-09-21: the PUSH decision (rent-board PII on a public repo) and 5 CPRA sends.

---

## 2026-09-23 — PHASE 2: the inspection trail VALIDATES the verdict layer (382/388 exact-day)

**Phase 2 ran overnight under `caffeinate -ims`.** 505 succeeded, then the orchestrator's safety guard tripped
(5 consecutive `ERR_TIMED_OUT` — a network/Accela blip, not blocking: aca-prod answers 200 in 0.14 s this morning).
Guard worked as designed. The 6 timeouts were requeued per the retry rule and the remaining **238 are running now**.
Inspection files **117 -> 774**.

**`data/derived/co_from_inspections_2026-09-23.csv` — 502 projects from 774 permits:**
| class | projects | units |
|---|---|---|
| fills_gap | **48** | **741** |
| agrees (+-7d) | 388 | 2,116 |
| disagrees_small / large | 5 / 14 | 121 / 525 |
| no_building_final | 47 | 1,439 |

**THE HEADLINE IS THE AGREEMENT, not the corrections.** Of 388 projects where both v2 and the inspection trail
carry a date, **382 are the EXACT SAME DAY** (mean |delta| 0.05 d, max 6). The ADR-002 verdict layer
(`permit_role_classifier @ 112cb03`) is independently corroborated to the day in 98.5% of overlapping cases.
The inspection trail's value is therefore NOT replacement — it is the **gaps** and the **conflicts**.

- **48 gap-fills close 44 of the 72 `Completed`-with-no-date projects** (741 units) — 61% of the APR gap.
- **14 `disagrees_large`, 8 of them multi-permit** = the multi-building problem, not error: proj179 Acheson
  (+1061 d), proj226 1837 Berkeley Way (+1337 d), proj544 1157 Francisco (+1203 d), proj91 2009 Addison (+556 d).
  The **6 single-permit large disagreements are the real review set**: proj154 2001 Ashby 87u (v2 2025-06-01 vs
  insp 2025-02-24), proj385 1222 Carleton (v2 date **1,319 days AFTER** the final), proj903, proj624.
- **88 permits v2 does not track have approved building finals — 483 units** (22 adding >=2, 10 adding >=5),
  spread across CO years 2018-2026 (15 already in 2026): B2019-05608 **1951 Shattuck 163u CO 2024-10-24**,
  B2022-01111 2000 University 81u, B2015-03000 1900 Walnut 65u, B2021-02423 40u. **Completed housing absent
  from the serving DB** — this is the same population as the master list's not-in-v2 set, now with dated COs.

**ADUs verify identically** (76 ADU permits harvested, 48 with a Building Final row, 45 Approved; same full
sequence). **BUT: 2,765 of 3,351 ADU-flagged primary permits carry a BLANK `UnitsAdded`** and so fall outside
every units-based target list, including Phase 2's. `housing_rules.classify` rates **320 of them confident
`new_unit`** (real housing) and 2,445 `ambiguous` (dirty flag). **Phase 2b = those 320 (~3.4 h), queued after
Phase 2 finishes** — a second Playwright process now would double the load on Accela.

**CLARITI (#26-2306) — two findings from the appendices we already hold:**
1. **The `_vfinal` appendices ARE Clariti's own responses** (C Features, D Reporting, E Interfaces). Earlier note
   that "Clariti's proposal was not produced" was too broad: the **executed contract** and the **narrative
   proposal** are what is missing.
2. **Appendix D requires the new system to PRINT a Certificate of Occupancy AND a Temporary CO**, with named
   fields (permit no., address, APN, owner, occupancy group, construction type, sprinklers, occupancy load, code
   edition; TCO adds outstanding items + completion deadline). Clariti committed to both. So the replacement
   system **is specified to issue COs** — which sits oddly beside our working assumption that Berkeley issues none.
3. **ZERO open-data requirements.** Searched all four City-authored appendices for open data / Socrata / CKAN /
   bulk export / public API / machine-readable: **no matching requirement**. Appendix E's interface list
   (CitizenServe, Alameda Assessor, Consumer Affairs, RealQuest, BuildingEye, SAIRA, Accela, ERMA, FUND$) has no
   public bulk-data feed. **A $5,359,128 permit-system replacement was specified without one.** Citable fact.

**Written:** `docs/methodology/verifying_a_large_multiunit_project.md` (the six checks: identity/parcel set by
assessor block, entitlement, BP via `net_units`, inspection trail, dated CO per PERMIT, assessor corroboration;
what each can and cannot settle; escalation ladder). CPRA note gains **Request C** (does the City issue COs; if
not, confirm in writing that the building-permit final is the operative occupiable determination — converts OUR
rule into THE CITY'S) and **Request D** (contract data-ownership/export terms, BuildingEye feed continuation, and
the **Accela cutover date** — when Accela goes dark the census and inspection trail may go with it).

**Flagged:** the AgencyCounter/BuildingEye JSON API (the 2026-08-27 "data-source breakthrough") now returns **0
records** for addresses that certainly have permits — it changed with the buildingeye -> agencycounter rebrand.
Not blocking; needs its own look.

**Next:** finish Phase 2 (238 running) -> Phase 2b (320 blank-UnitsAdded ADUs) -> the gated write (build the
`inspections` table = Layer A, never built; add approved Building Final as ADR-001's top tier; backfill 48 gaps)
-> John reviews the 6 single-permit conflicts + the 88 untracked completions.

---

## 2026-09-22 — CO FROM THE INSPECTION TRAIL: the completion signal the CPRA feed cannot give (read-only)

**The problem John named:** the APR needs a CO year per project, but `Finaled Status='Finaled'` carries NO date on
2,060 primary permits (706 -> 985 in the 2023-25 window between two productions), 402 of 915 units-adding permits have
no `Finaled Date`, and `Completed`/`Completed Date` ship empty. **v2 marks 72 projects `Completed` with NO
`co_issued_date` at all — 1,200 units with no year to report.**

**THE RULE (proposed, NOT yet written):** Berkeley finals permits rather than issuing a CO, and the occupiable moment is
an inspection — **`Building 1200 Building Final`, result `Approved`**, dated. Two traps encoded: only `Approved` counts
(the row can be `Site Cancellation` — the 2026-05-19 recon note caught one), and inspections-without-a-building-final is
reported as a FINDING, never guessed (CLAUDE.md).

**Why it waited:** it was named four times — the 2026-05-19 recon, the 2026-05-23 ingest sketch (Layer C: *"'Building
Final' -> completed ... why deferred: its own design conversation"*), CLAUDE.md's harvester rule, and the 2026-06 large-
building runs (used as CORROBORATION, staged-not-written). **Layer A was never built either — v2 still has no
`inspections` table**, so 6,303 records sat as loose JSON for four months. The real blocker was a phantom cost estimate:
30,764 permits x 38s = 320 h. **Only 915 of 28,390 primary permits add a unit** — so it is a 95-minute job.

**Built:** `scripts/derive_co_from_inspections.py` (per-project reconcile: fills_gap / agrees +-7d / disagrees_small /
disagrees_large / no_building_final) and `scripts/build_co_inspection_queue.py` (Phase-1 queue for the Playwright
harvester; CapDetail URLs from the date-range census, no discovery pass; own queue DB, `cic_recon_queue.db` untouched).

**Phase 1 RUN: 152/152 succeeded, 0 failed** (108 multi-unit UnitsAdded>=2 + 44 ADR-002 `ambiguous` verdicts).
Inspection files 117 -> 269. `data/derived/co_from_inspections_2026-09-22.csv`:
| class | projects | units |
|---|---|---|
| **fills_gap** (v2 has no CO date) | **43** | **736** |
| agrees (+-7d) | 62 | 1,788 |
| disagrees_small / large | 2 / 6 | 118 / 517 |
| no_building_final | 24 | 1,418 |

**39 of the 72 `Completed`-with-no-date projects are now fillable** — 54% of the APR gap, from one harvest.

**Findings needing eyes (flagged, NOT acted on):**
- **4 projects not marked Completed but carrying approved building finals** — proj4 1914 Fifth (257u, "In Review",
  THREE permits finaled Jul-Sep 2017), proj13 2420 Shattuck (132u, "In Review", two 2017 finals), proj160 2344 Fulton
  (18u), proj132 1627 Jaynes. Either nine-year-old stale statuses or finals belonging to unrelated permits at the address.
- **Every `disagrees_large` is a MULTI-BUILDING project forced into one date field** — proj179 Acheson (North 2022-01-14
  vs South 2023-08-08, +1061d), proj91 2009 Addison (+556d), proj150 3030 Telegraph (+79d). The known Frankenstein
  problem, now visible per permit.
- **13 projects marked `Completed` have inspections but NO building-final**, incl. proj126 2427 San Pablo (78u, no v2 date
  AND no final) and proj137 2000 University (82u, v2 date `2024-01-01` — the ONLY Jan-1 date in v2, i.e. a placeholder,
  not a pattern: checked).
- **29 permits v2 does not track at all have approved building finals — 424 units, 22 of them adding >=2 units**:
  B2019-05608 1951 Shattuck 163u (CO 2024-10-24), B2022-01111 2000 University 81u, B2015-03000 1900 Walnut 65u,
  B2021-02423 40u, B2024-05284 2307 Piedmont 10u... These are COMPLETED HOUSING absent from the serving DB.

**Next:** (A) Phase 2 — the remaining ~767 units-adding permits (6-8 h background). (B) **Gated write, proposed as ONE
step so this is not a fifth deferral:** build the `inspections` table (Layer A, never built), add "approved Building
Final" as the top tier of ADR-001 completion precedence, and backfill the 43 gap-fills. (C) John reviews the 4 status
anomalies + the 29 untracked completions before any of it lands.

---

**Next:** (A) ~~John downloads the 3 productions~~ done except #26-1971's third file (ask for re-release) → verify sizes/sheets → README ledger. (B) `scripts/multiunit_master_list.py`
→ `data/derived/multiunit_projects_<date>.csv` (ZP + B + census status + CPRA dates + units + `not_in_v2`). (C) send CPRA
Request A (Master Permits Log 2018–2025, named artifact); hold Request B (all-status BP report) until #26-1971 is read.
(D) per-record status pass. (E) gated v2 ingestion from the list; re-export; the drawing grows. Also uncommitted from an
earlier session today: `docs/explorer.js` `?project=` deep link + `scripts/excalidraw_stage_durations.py`.

---

## 2026-09-16 — Bond map answers Friedman: rate 2×2, six-base bill decomposition, % of bill (NOT committed, NOT pushed)

**Trigger:** E. Friedman's 2026-09-15 review of the bond map (Gmail `1a0a6d4c1ebdc604`; captured with the
response in `notes/2026-09-16_bond_map_friedman_comments_and_tax_bases.md`): show the bond as a PERCENT, let the
reader pick the denominator (whole bill / City levies / existing City GO), and our $67 is not the counterpart of
the City's $22.14 — on the City's own $15.2M avg debt service, today's base gives **$49.81**.

**Finding — the six bases of a Berkeley bill (37 FY25-26 SFR bills, `scratch/2026-09-16/third_base_test.txt`):**
the old "$1,170 unmodelled" residual = **lot-area charges + service fees**. Clean Storm Water = $0.00911/lot-sqft
(CV 0.000); EBMUD wet weather 3 lot tiers ($159.90/$249.72/$570.70 at 5k/10k); 2018 storm water 2 tiers
($60.74/$73.44 at 10k); ZERO WASTE = garbage cart ($544–1,214 by cart size — a household choice, NOT a tax, not
derivable); street lighting ~$16 by zone; lead abatement $10 on pre-1978. **34/37 bills within $1** ex service fees
(the 3 misses: 2 known sqft-mismatch parcels + 1 lead anomaly). Median SFR bill: **ad valorem 64% · building-sqft
30% · lot 3% · flat/unit 2% · service fees 3%.** Existing City GO levy = **$49.00/$100k** (TRA 13-0).

**Built:**
- `scripts/tax_incidence/decompose.py` — THE decomposition function (av, bld sqft, lot sqft, units, build year →
  $ by base + `bill` / `city_levies` / `city_go` denominators), issuer tags for the City-only subset. SFR only.
- `data/baselines/measure_u_reconciliation_baseline_2026-09-16.json` — APPENDED (never edited): `rate_today_avg_100k`
  = 49.81, `existing_city_go_rate_100k` = 49.0. Generator now globs the latest baseline.
- `scripts/gen_bond_incidence.py` → `docs/maps/bond_incidence.html`: rate row is the honest 2×2 (**today avg $50**
  DEFAULT · today peak $67 · city avg $22 · city peak $35); new mode **"% of your tax bill"** with denominator
  toggle (whole bill / City of Berkeley levies) on 16,918 SFR parcels; popup shows all three percentages; the
  GO ratio is a constant (both ad valorem: $50/$49 = 102%) so it is stated, not mapped; **"Which rate is right? →"**
  overlay carries the 2×2 table + `bond_tranches.svg`. Median SFR at today's avg: **2.7% of bill · 13.6% more to
  the City · 102% more City GO tax** (Friedman's own bill: 2.5–3.4% / 10.6–14.3% / 102.7–138.7%).
- Rendered + checked headless (`scratch/2026-09-16/shots/`, 0 page errors). Preview: `http://localhost:8766/maps/bond_incidence.html`
  (server left running in `docs/`).

**Note:** default rate changed $67 → $50, so the headline "median parcel" moves $465 → $348. John's call.

**Next:** (1) John eyeballs → commit tranche script + svg + decompose + baseline + generator + map + note on dev.
(2) fold lot-area tiers + Zero Waste into `derive_rate_schedule.py` and retire the "$1,170 unmodelled" line in
`docs/methodology/berkeley_property_tax_structure.md`. (3) 3+ duplex + 3+ apartment bills for non-SFR rates.
(4) an "exempt AV" figure for Friedman's parcels-leaving-the-roll point (seed: the 372 public parcels).

---

## 2026-09-15 — `berkeley.db` gains `taxable_sqft` (City per-parcel building/lot sqft); Prop 13 block map now derivable

**Gated write #1 on `berkeley.db`:** new table **`taxable_sqft`** (29,167 rows; City of Berkeley
Taxable Square Footage, `data.cityofberkeley.info` 9a47-nj4i, City-updated 2026-08-14; raw at
`data/raw/berkeley_taxable_sqft_2026-09-15.csv`). `apn_raw` + `apn_normalized` (via
`housing_rules.to_canonical_apn`) + `county_apn` (29,113 matched to `parcels.APN`; 54 unmatched =
County-lag tail, kept with NULL). Snapshot `keep_snapshot_2026-09-15_pre-taxable-sqft.db`. Additive,
no existing table touched. This is the sqft the City's 11 per-sqft parcel taxes are levied on
(validated 35/37 exact vs bills, `docs/methodology/berkeley_property_tax_structure.md`) — so it feeds
BOTH the city parcel-tax layer and a per-parcel Prop 13 discount score.

**Findings (scratch, read-only, `scratch/2026-09-14/`):**
- **No purchase-date field exists.** `LatestDocumentDate` re-confirmed NOT tenure (retracted 2026-08-14).
  Prop 13 benefit is measured WITHOUT it: each SFR's AV/sqft vs its block's p90 AV/sqft.
- 14,972 SFR on 638 blocks (>=8 SFR): **median house assessed at 42% of block market level**; 33% under
  25%. Within-block AV/sqft max/min **median 30x**. Implied ad-valorem benefit ~**$189M/yr** SFR-only.
  HOEX owner-occupied median discount 62% vs 45% non-HOEX.
- County AV tax p90/p10 **14.8x** vs city sqft-taxes **2.7x** on the same 15k parcels — reproduces the
  37-bill methodology figures (14.6x / 2.8x) citywide.
- Publicly owned parcels (owner name in `addresses_arcgis`, all use code 0300): **City of Berkeley 209
  parcels** (193 acres excluding the 4,378-ac Marina/tidelands parcel 60-2545-1), UC Regents 53 / 506 ac,
  BUSD 35 / 103 ac, BART 19 / 19 ac, EBMUD 14 / 22 ac, BHA 8. John wants the City-owned set tracked
  (buildable? water/power use? area).
- Wallman quality-of-life attributes: 7/10 derivable now (address, type, owner_occ via HOEX,
  grocery/drugstore/retail via `licenses` NAICS, campus distance, transit via GTFS fetch); GAPS =
  `date_built`, `parking_spaces`. Table: `scratch/2026-09-14/wallman_attributes_table.md`.
- Doc error to fix: `berkeley_property_tax_structure.md:45` says UseCode 1150 = SFR w/ 2nd unit; County
  legend (`scratch/2026-09-14/usecodes.tsv`) says 1150 = Historical residential; ADU codes are
  1200/1201/2501/2502.

**Built (same day):** `scripts/tax_incidence/score_prop13.py` (16,852 SFR-lot parcels scored, 651
blocks with n>=8 -> `data/derived/berkeley_prop13_by_block_2025-26.csv`; parcel rows to scratch only)
and `scripts/tax_incidence/city_owned_parcels.py` (372 publicly owned parcels ->
`data/derived/berkeley_public_owned_parcels.csv`: City 204 / 4,570 ac incl. Marina, UC 53, BUSD 35,
EBRPD 31, BART 19, EBMUD 14, BHA 8). Uncommitted pending John's review.

**Bond map upgraded (same day, `scripts/gen_bond_incidence.py` -> `docs/maps/bond_incidence.html`, NOT pushed):**
three new views — **Prop 13 vs neighbors** (per-lot discount vs own block, scoring IMPORTED from
`score_prop13.py`; 651 block rings, minzoom 13.5), **Sold 2023–25** (true County ownership transfers),
**per-building-sqft alternative** sub-toggle ($0.23/sqft raises the same $20.3M; median $462 vs $465
ad valorem). Popup adds sqft, Prop 13 line, sale year+price. Generator basemap re-synced to the published
Esri fix (it had drifted back to broken CARTO tiles). **KEY VERIFICATION:** ownership transfers WITH a
recorded price sit at market (98% of block p90); transfers WITHOUT one are indistinguishable from unsold
(43% vs 40%) = trust/family changes that do not reassess -> ONLY priced transfers count as sales
(1,219 = 4.4%; 2,001 unpriced shown separately). **Result: SFR bought since 2023 pays median $992/yr
vs $442 for the rest — 2.2x.** Rendered + checked headless via Playwright (`scratch/2026-09-15/shots/`);
Chrome extension connection was unavailable. Local preview: `python3 -m http.server 8765` in `docs/`.

**Next:** (1) John eyeballs the three modes -> commit generator + map + scripts + derived CSVs on dev.
(2) block polygons instead of rings (needs block polygons — union parcel geometry per
book-page). (2) GTFS fetch for transit-headway attribute. (3) fix the 1150 doc line. (4) facility/park
flag for City parcels (City open data "City-owned properties" layer, if it exists) before any
"buildable" call.

---

## 2026-09-07 — R2 hygiene: bucket root emptied, colon keys retired, a duplicate proven and dropped

**All non-conforming R2 keys are gone.** 3 root-level objects and 2 colon keys -> **zero of each**.
Bucket now **314 objects / 10.36 GB**.

- **`2026-02-18_RESUB_UP MOD PLANS_2190 Shattuck.pdf`** (142.4 MB, spaces, bucket root) — a hand
  upload. **A plain rename was impossible**: `architect_plans/proj35_2190-shattuck_2026-02-18.pdf`
  already existed at 141.5 MB and is what `documents.2148` publishes. Re-keyed with the
  disambiguating token the uploader itself specifies (`_up-mod-plans`), then **proven redundant and
  deleted** (below). Nothing referenced the root key: 0 `documents` rows, and the `explorer_data.js`
  hit was 2148's TITLE, not a link.
- **Two `architect_plans:proj15_...` colon keys** — the scar `upload_pdfs_to_r2.py:26` documents.
  These WERE live (`documents` 615/617 + the site). Sequence: copy to slash keys -> **gated DB
  write** -> regenerate explorer -> confirm both replacements HTTP 200 -> **only then** delete. The
  published URL never pointed at a deleted object. Snapshot
  `keep_snapshot_2026-09-07_pre-colon-key-fix.db`; rowcount asserted ==2 in-transaction; 2,255
  documents / 306 r2_urls unchanged. Commit `44a25b3`.
  - **Preview caught a predicate bug**: `LIKE '%architect_plans%3A%'` matched **3** rows because `%`
    is a LIKE wildcard and `documents.2258`'s hash `3f03a426` contains "3a". A no-op, but wrong;
    `instr()` gives 2. **This is what the read-only preview step is for.**

**THE TWO 2190 SHATTUCK FILES WERE THE SAME DOCUMENT.** Opened both: **44 pages, 482 annotations,
271 images, and text identical on every page (0 differing)**. The 879 KB delta is entirely a
**macOS Preview re-save on 2026-05-01** (`Quartz PDFContext, AppendMode 1.1` -> the `/Prev` trailer)
of the Bluebeam original from 2026-02-18 08:15:38. **The re-save added nothing**, so the duplicate
was deleted; local copy kept at `scratch/2026-09-07/shattuck_compare/`.

**PRIMARY-SOURCE ARCHITECT READING.** The 2190 Shattuck title block reads **"consent of SDT
ARCHITECTS"** with `2421 Fourth Street, Berkeley` / `TrachtenbergArch.com`. Job **2129**; sheets
**A0.0-A2.2**; revisions **10.22.2025** (SB330 / UP Modification) and **02.13.2026**.
**CORRECTION (same day):** an earlier draft of this entry said v2 had been crediting proj35 from the
applicant field. **Wrong** — verified in the DB: proj35 already carried an `architect_design` row
asserted by **`planset_title_block_2026-09-02`**, i.e. someone had already read it off the drawings.
It *also* has a separate `applicant` row from `tabulation_form_applicant_2026-09-02`. So this
extraction **corroborates an existing drawings-based reading**; it does not replace a guess.

**THE FINDING THAT MATTERS IS ABOUT PROVENANCE, NOT THIS PROJECT (from berkeley-data-65, scope
verified here).** Of **50** architect rows in `project_participants` (roles 5/6): **44 are
`migration_v1_to_v2_20260507`**, only **6 are `planset_title_block_2026-09-02`**. Checked against
plan-set title blocks, the split is stark:

| provenance | agree | DISAGREE | unread |
|---|---|---|---|
| `migration_v1_to_v2_20260507` | 13 | **9** | 1 |
| `planset_title_block_2026-09-02` | 6 | **0** | 0 |

**Every disagreement is a migration row (~41% wrong); every drawings-sourced row is right, 6/6.** So
the defect is bounded and fixable: **the v1->v2 migration's architect attributions are unreliable;
re-derive from the drawings.** ~21 migration rows covering **5,374 units** have a plan set on R2 and
are unchecked — at the observed rate roughly **nine more are wrong**. The 6/6 doubles as validation
of the OCR method. **QUEUED, John's call — a content correction, not a migration side effect.**

**boto3 / the R2 write path is now fully exercised** — `copy_object` + `delete_object` against live
142 MB objects, each verified by ContentLength and public HTTP 200 before any deletion. That closes
the last untested dependency from the working cycle except `sodapy` and `openpyxl`.

---

---

## 2026-09-07 — Phase 0 done: golden-output baseline captured for the Python-environment consolidation

**Plan:** `notes/2026-09-07_python_env_consolidation_plan.md` (rev 2, uncommitted). Decisions
**D1-D7 SETTLED** by John: one uv-managed `.venv`, **Python 3.14.0**, **pandas 3.0.5** (staged via
2.3.3), canonical import `from scripts.housing_rules import ...`, PEP 723 for `scratch/` one-offs,
drop the vestigial stack (TF/Keras, duckdb, tabula-py, sqlite-utils - all zero import sites),
`fitz`->`pymupdf`, `fuzzywuzzy`->`rapidfuzz`.

**Why:** three envs (`.venv` py3.12/pandas 3.0.5, conda `jupyter_env` py3.12/pandas 2.3.3, conda
`base`) plus two more found later (a stray py3.14 `scratch/2026-09-04/svgvenv`, Homebrew 3.14). The
split tracks nothing. Measured dependency surface is **29 packages, not 239** - both envs ~85%
ballast. Conda earns nothing here: all domain packages (`geopandas`, `pyogrio`, `pyarrow`,
`datasette`, `pymupdf`) are already PyPI-installed *inside* the conda env.

**Phase 0 (this step) - baseline captured, `data/baselines/env_migration_baseline_2026-09-07.json`.**
5/5 core generators reproduce. **No tracked file left modified.** Six findings, three load-bearing:
- **F1** Every generator embeds a generation timestamp. The gate **must normalize timestamps** - a
  raw byte hash would be a permanent false-failure generator (exactly the anti-pattern CLAUDE.md
  warns about). Hashes in the baseline are normalized.
- **F2** `docs/pipeline-state.html` needs a **TWO-STEP** build: `gen_pipeline_state_page.py` **then**
  `site_meta.py`. Running only the generator silently strips **19 lines** of canonical/OpenGraph/
  Twitter metadata from the served page. Previously undocumented.
- **F5** `export_explorer_data_v2.py` writes `docs/explorer_data_v2_working.js`, **not**
  `docs/explorer_data.js` as CLAUDE.md states. Byte-identical today, so a copy step exists outside
  the script - worth locating before Phase 4.
- F3 `site_meta.py` also rewrites `docs/og-card.png` + `apple-touch-icon.png` non-deterministically
  (restored; excluded from the gate). F4 `data/apr/2025/` is stale vs the live DB - RHNA tier
  allocations were redistributed after Jul 10 (Very Low 1786->2446, Above Mod 4668->3664, total 8934
  unchanged); the regenerated set in `data/baselines/apr_2025_regen_2026-09-07/` is the baseline.

**Verified by execution, not inference:** full stack installs and imports on **Python 3.14.0** (all
27 modules, zero failures); reads the Overture parquet (62,651 rows - the file `.venv` cannot open
today), `v_projects_flat`, and a geopandas reprojection. Benchmarked on `parcels` (29,134 rows):
pandas 2.3.3 -> 3.0.5 gives **36.2 MB -> 16.1 MB deep memory (-56%)**, load 0.49s -> 0.21s, string
ops 0.023s -> 0.009s. pandas 2.3.3 also confirmed to have a working cp314 wheel, so the staged plan
is viable.

**Phase 1 DONE (same day).** `pyproject.toml` + `uv.lock` (139 pkgs resolved) authored; `uv sync
--no-install-project` into **`.venv-new`** = **Python 3.14.0 / pandas 2.3.3 / numpy 2.5.3, 132 pkgs**.
All four gates pass: **imports 29/29**; `housing_rules` **test_smoke + test_permit_role (19+9) PASS**
under the D2 canonical form `python -m scripts.housing_rules.*`; **Playwright chromium launches** off
the shared cache with no re-download; real data OK (Overture parquet 62,651 rows, `v_projects_flat`
909, geopandas reproject 3,000 parcels). Kernel `berkeley-data` registered. **`.venv` (114 pkgs,
inode-verified) and `jupyter_env` (208 pkgs) UNTOUCHED.** `.venv-new/` gitignored.

**Phase 2 DONE (same day) - GATE PASSES 11/11.** `jupyter_env` (py3.12.8) vs **`.venv-new`
(py3.14.0)**, same DB, same code, pandas held at 2.3.3 in both: every artifact byte-identical under
normalization (explorer, pipeline-state, measure-u index+artifact, both headroom CSVs, all 5 APR
outputs). **The environment is output-neutral.** Baseline APPENDED as
`data/baselines/env_migration_baseline_2026-09-07_rev2.json` (rev 1 kept, never edited).

**A concurrent writer confounded the first attempt - worth recording.** Session `berkeley-data-65`
merged duplicate `organizations` rows (DB write **14:59**, between my Phase-0 capture at 14:50 and
Phase-2 run at 15:03) and committed `67d03cc`/`ec8a9cc`/`492614a`/`29034ab`, legitimately changing 4
of the 5 golden generators. 4 artifacts differed. **Isolated by re-running the BASELINE env against
the SAME post-write DB**: 7 of 8 then matched, proving the diffs were data, not interpreter. That
one-artifact residue was real and is F8 below.

**New findings (F7-F14, in the rev-2 baseline):**
- **F8 `kaleido` was missing from the first `pyproject.toml`.** It is **never imported** - plotly
  calls it internally for `fig.to_image()` - so **AST import-scanning cannot see it**. Without it
  `gen_measure_u_site.py` silently degraded `team/measure-u/artifact.html` from 88KB static-SVG to a
  **4.8MB inlined-Plotly** build the Artifact platform refuses to share. Only a WARNING. Now pinned
  `kaleido==1.3.0`. **Lesson: the S1.1 import-derived dependency set has a blind spot for runtime-only
  backends.**
- **F9 `plotly` must be PINNED (`==6.5.0`)** - it is **inlined into** the output HTML, so its version
  is a controlled input, not a free-floating dep. uv resolved 7.0.0, whose `plotly.min.js` differs by
  ~545KB.
- **F10 `artifact.html` is nondeterministic within a SINGLE interpreter** - plotly stamps random SVG
  element ids per render. The normalizer now strips them; without that the gate false-fails forever.
- **F11** `gen_measure_u_site.py:690` conda plotly glob **FIXED** (Phase 4.1 pulled forward), verified
  output-neutral under `jupyter_env` before keeping.
- **F12** Checked and NOT needed despite living in `jupyter_env`: `xlrd` (0 `.xls` files), 
  `python-levenshtein` (fuzzywuzzy's backend, dropped by D7), `sqlite-fts4` (datasette, out of scope).
- **F13 (from berkeley-data-65)** `gen_pipeline_state_page.py` emits **date-derived** "years waiting"
  figures, so that page **cannot byte-match across days** even with timestamps stripped. Same-day gate
  was unaffected; needs field-wise compare or an `--as-of` pin before cross-day use.
- **F14** A peer reported `site_meta.py` `main()` sys.exits on missing Pillow, making the two-step a
  no-op. **Not true in either env here** - Pillow 11.0.0 / 12.3.0, and Phase 0 observed `main()` write
  `og-card.png` and stamp 15 pages. Live code, unreachable branch.

**Phase 2b DONE (same day) - GATE PASSES 13/13, gate WIDENED on John's call.** pandas **2.3.3 ->
3.0.5** as the single variable (interpreter held at py3.14.0 on the new side): **every artifact
byte-identical**, including all four pandas-sensitive ones. **No diffs to diagnose.** Baseline
appended as `env_migration_baseline_2026-09-07_rev3.json`.

**Gate widened 11 -> 13** by adding `gen_ownership_map.py` + `gen_headroom_map.py` - the only
genuinely pandas-heavy classification path in the repo, previously unmeasured.

**Triage split (verified by AST, after BOTH sessions' greps failed):** 9 artifacts come from
generators that import **no pandas at all** (`export_explorer_data_v2`, `generate_apr_v2`,
`gen_pipeline_state_page`, `site_meta`, `gen_measure_u_site`) - a diff there would have been a RED
FLAG, not a pandas artefact. Only 4 are pandas-sensitive (`block_headroom` = pandas+geopandas+numpy;
the two maps = pandas+geopandas). `block_headroom.py:41` is `import numpy as np, pandas as pd,
geopandas as gpd` - a combined import that BOTH sessions' regexes scored as zero. **Lesson: parse,
don't grep - and derive the scan SET from the gate, never from memory.**

**Invariants asserted field-wise under pandas 3.0.5, not just byte-hashed:** owner classification
19,997 individual / 6,412 trust / 1,724 investor / 737 institutional = 28,870, **0 nulls, 0 NaN-
tripwire rows**; block_headroom 1,522 rows / 29,029 parcels / 52,278 units / 104,866 by-right /
166,622 bonus / 205,928 corridor; neighborhood 24 / 1,516 / 29,016 / 52,223; the three cross-file
identities hold; the deliberate remainder stays 6 blocks / 13 parcels; 0 numeric nulls throughout.

- **F15** pandas 3.0.5 is output-neutral - consistent with S1.5's measured **zero** breaking-pattern
  hits across 196 pandas-importing files. The code never used the idioms 3.0 changed.
- **F16** The NaN tripwire in `gen_ownership_map.py` did NOT fire (0 nulls / 28,870 rows, both
  versions). **Still latent**: `str(name).upper()` maps NaN -> `'NAN'` -> INDIVIDUAL, the class
  EXCLUDED from the players page and greyed on the map, so it fails toward silent under-counting.
  Credit berkeley-data-65.
- **F17** pyarrow-backed strings - pandas 3.0's headline change - altered no serialized output; the
  generators write via json/csv, which normalize dtype away. The 56% memory win is real but invisible
  at the artefact boundary.

**Phase 3 DONE (same day) - 107 sys.path insertions removed, 15/15 gate still green.** Commits
`7252802` (package markers) + `e7edc0c` (the rewrite, 83 files, 75+/156-).

- **5 `__init__.py`** added (`scripts/v4`, `migration`, `finance_curriculum`, `tax_incidence`,
  `build_v2`) - verified purely additive before proceeding.
- **Editable install** into `.venv-new`; `from scripts.housing_rules import ...` now resolves from
  ANY cwd.
- **Rewrite: 107 sites gone** (87 lines - 20 `build_v2/` files carried TWO per line), **76 imports
  re-pointed**, 0 syntax errors, 0 residual sites. **Done by AST, not regex** - the parse caught
  **6 aliased `import sys as _sys`** and **9 function-local** sites a literal rewrite would skip.
- **8 of 9 function-local sites deleted, 1 preserved**: `tour_staleness.visible_change_for()` has a
  real `except ImportError` + degraded return + a comment recording why ("A checker that fails
  quietly is worse than no checker"). Guard untouched; only the path line and import target moved.
- **D6 done**: `import fitz` -> `import pymupdf as fitz`, 3 files / 4 sites (two function-local, so
  an anchored sed missed them first pass). **D7 needs no action** - `fuzzywuzzy` survives only in an
  archived notebook that pip-installs it on demand, never in `scripts/`.

**THE SEQUENCING TRAP THAT NEARLY BROKE EVERYTHING (found by testing, not assumption):** running
`python scripts/foo.py` sets `sys.path[0]` to **`scripts/`, NOT the repo root**, so the rewritten
`from scripts.x import y` fails with `ModuleNotFoundError: No module named 'scripts'` under any
interpreter WITHOUT the editable install. A rewrite before the swap would have broken every
generator for the other live session. **The plan's Phase 3-before-Phase-4 order was WRONG.**
Resolved on John's call (option 1) by putting the repo root on `jupyter_env`'s path:
**`/opt/miniconda3/envs/jupyter_env/lib/python3.12/site-packages/_berkeley_data_repo_root.pth`**
- ONE file, fully reversible, **zero dependency changes** (freeze-diffed: only `berkeley-data==0.1.0`
appears, every real package identical). **DELETE THAT .pth at Phase 5** when jupyter_env retires.

**Verified both interpreters:** both `housing_rules` suites pass, and all 15 gate artifacts reproduce
the rev-3 baseline byte-identically under `.venv-new` AND `jupyter_env`.

**Phase 4 DONE (same day) - THE SWAP IS LIVE.** Commit `b543e54`.

**`.venv` is now Python 3.14.0 / pandas 3.0.5 / 137 pkgs**, built from `uv.lock` with the project
installed editable. **Rebuilt from the lock, NOT renamed** - 52 console scripts hardcode the venv
path in their shebangs, so `mv .venv-new .venv` would have silently broken `jupyter`, `playwright`
and 50 others. Old env preserved as **`.venv-old`** (gitignored). Kernel `berkeley-data` re-pointed.

Retired: **13 `Run:` banners** -> `.venv/bin/python`; `MASTER_ANALYSIS.ipynb` kernelspec (the ONLY
notebook pinning an env); **`requirements.txt`** rewritten as a pointer (it listed 14 packages against
real envs of 114/239 - fiction); `block_headroom.py`'s false "the repo .venv has geopandas" claim;
3 handover notes; `build_jn_measure_u.py`'s run instruction.

**NOT done, deliberately:** `.claude/settings.local.json` still names the conda path. Stale entries
only cause extra prompts; **adding allow-rules widens what runs without asking - John's call**, not a
migration side effect.

**Verified after the swap:** both `housing_rules` suites pass; **all 15 gate artifacts reproduce the
rev-3 baseline byte-identically** under the new `.venv`.

**THE FIFTH-INTERPRETER PROBLEM IS GONE:** bare `python3` is Homebrew 3.14.0 - now the SAME version
as `.venv`. Typing the obvious command and using the project env no longer diverge.

**Next: Phase 5** - decommission, after a full working cycle (an APR/explorer regeneration + a harvest
+ a JN rebuild) proves the new env in anger. Then: delete **`.venv-new`** (now a redundant 3.14
duplicate - itself a fifth-interpreter hazard, so worth removing sooner), **`.venv-old`**, the
`_berkeley_data_repo_root.pth` in jupyter_env's site-packages, and finally `jupyter_env` itself.
**Still queued and NOT a migration side effect:** `docs/housing-audit.html` is regenerable again
(`build_audit_page.py` needs pandas, which bare python3 lacked) - it is pinned to
`reconciliation_baseline_2026-07-03i.json` and its 4,229/4,099 figures are a published claim, so
**John calls that regeneration.** Superseded next-step (Phase 4) - was: retirement. 13 `Run:` banners still name the conda interpreter; `MASTER_ANALYSIS
.ipynb` kernelspec; `requirements.txt` (still fiction - 14 packages vs a real 29); the wrong
`.venv`-has-geopandas note at `block_headroom.py:37-38`; `.claude/settings.local.json` permission
entries; and the **`.venv` -> `.venv-old`, `.venv-new` -> `.venv` swap**. Then Phase 5 decommission
(including that .pth). **Also queued**: `scripts/v4/build_audit_page.py` is now runnable again, so
`docs/housing-audit.html` becomes regenerable - it is pinned to `reconciliation_baseline_2026-07-03i
.json` and its 4,229/4,099 figures are a published claim, so **John calls that regeneration; it is
not a migration side effect.** Superseded next-step (Phase 3) - was: editable install; rewrite the 92 `sys.path` sites to `from scripts.housing_rules
import ...` (D2); add `__init__.py` to `scripts/v4`, `scripts/migration`, `scripts/finance_curriculum`;
D6 `fitz`->`pymupdf` (5 sites); D7 `fuzzywuzzy`->`rapidfuzz` (2 sites). Then Phase 4 retirement
(13 `Run:` banners, MASTER_ANALYSIS kernelspec, requirements.txt, the `.venv`/`.venv-new` swap) and
Phase 5 decommission. **A FIFTH interpreter exists**: bare `python3` = Homebrew 3.14.0 with NO Pillow,
which is what berkeley-data-65 was using - it silently no-ops `site_meta.py`'s `main()`. Phase 3 makes
`python3` and the project env converge. Superseded next-step (Phase 2b run) - was: bump `pandas==2.3.3` -> **`3.0.5`** in `pyproject.toml` (the ONE variable), re-run
the same 11 artifacts, and diagnose every diff. A diff here is EXPECTED and must be explained, then
appended as rev 3 - never hand-edited. After that: **Phase 3** (editable install; rewrite the 92
`sys.path` sites to `from scripts.housing_rules import ...`; add `__init__.py` to `scripts/v4`,
`scripts/migration`, `scripts/finance_curriculum`; D6 `fitz`->`pymupdf`; D7 `fuzzywuzzy`->`rapidfuzz`),
then Phase 4 retirement and Phase 5 decommission. Superseded next-step (Phase 2 run) - was: re-run the Phase-0 generators under `.venv-new` and compare NORMALIZED hashes
against `data/baselines/env_migration_baseline_2026-09-07.json`. Expect byte-identical (modulo
timestamps); any diff is diagnosed, not accepted. Remember **F2**: `pipeline-state.html` needs the
TWO-STEP build, and **`gen_measure_u_site.py:690` will FAIL** on `.venv-new` - it globs a hardcoded
conda plotly path (Phase 4.1 fix, may need pulling forward). Then **Phase 2b** bumps pandas to 3.0.5
as the only variable. Superseded next-step (Phase 1 authoring) - was: author `pyproject.toml` (draft at Appendix A of the plan), `uv lock`/`sync` into
**`.venv-new`** at py3.14 + pandas **2.3.3**, verify imports + `housing_rules` smoke tests. Nothing
switches over. Then **Phase 2** reproduces the baseline above; **Phase 2b** bumps pandas to 3.0.5
with pandas as the only variable. `jupyter_env` and the old `.venv` stay untouched until Phase 5.

---

---

## 2026-09-07 — the ownership layer has machinery at last: county assessor feeds, and what they can't say

**The owner-name file was never refreshable, and the reason is now settled.** `data/reference/
berkeley_parcel_owners_2026-08-13.csv` (the spine of the ownership dot-map and of `parcel_facts`)
came from the **City of Berkeley ArcGIS `TaxParcel` layer** — the source URL commit `ef84640`
recorded as "unknown — maps-session asset". Found it:
`services1.arcgis.com/IYiCpZoSIq9lAxi8/.../TaxParcel/FeatureServer/0`. Its `editingInfo.lastEditDate`
is **2017-11-09**. The layer is FROZEN. The known caveat ("its `LatestDocu` is a stale 2017 extract")
understated it: **the whole layer is 2017, names included**, so the live map's owner names and its
70/23/5.7% owner-type split are a nine-year-old roll. Refreshing from that source would buy nothing.

**The county publishes no owner names — verified three ways, not assumed.** Parcels layer: no name
field. Secured roll: HAS an `Attention_Name` column, populated on **0 of 29,163** Berkeley parcels.
Transfer list: rows typed TRANSFEROR/TRANSFEREE with **no name column at all**. Names remain a
Regrid/Recorder acquisition (the Regrid free-access offer expired; John has sent a new request).

**But the county does maintain most of what the names were WANTED for, in two tables nobody had
found** (same org as the Parcels feed, 226 services on it):
- `Assessor_Office_Secured_Tax_Roll_<vintage>` — one per roll year 2019-20 onward. **Mailing address,
  HOEX/OTEX, TRA_Primary/Secondary**, Latest_Document prefix+series+date. TRA and exemptions are
  items #1 and #3 of the bond-map open list, which the notes said needed an Auditor-Controller
  acquisition. Also on the org: `Property_Tax_Rates_2020..2025` (the rate book).
- `Assessor_Office_Ownership_Transfer_List` — two-year rolling, **4,392 Berkeley documents**
  2023-03-31..2025-03-17, with `doc_prefix`+`doc_series` (the Recorder key) and a transfer-tax-derived
  **price on 1,286 of them**. This is the transfer history that was queued as "needs Regrid/Recorder".

**NEW MACHINERY: `scripts/refresh_parcel_owners.py`** (preview by default; `--commit` snapshots,
writes transactionally, verifies in-transaction, rolls back on failure). Writes four NEW tables into
`parcel_facts.db` — `assessor_roll` (29,163), `ownership_transfers` (4,392), `owner_signals` (29,163),
`source_provenance` — and never touches the `parcel_facts` table `build_parcel_facts.py` owns.
Snapshot `keep_snapshot_2026-09-07_pre-owner-signals.db`. Gates: roll-count invariant, the **net-AV
identity** (land+imps+fixtures+bpp+hpp-hoex-otex == total_net_value) at **100.0000% of 29,163**, and
two stable oracles — 2811 Benvenue (HOEX $7,000, mails to itself) and 1146 Keeler (HOEX $0, mails to
**Los Gatos**, the Lindheim parcel). Signals: **16,148 owner-occupied by filed HOEX · 6,317 absentee
mailing · 7,002 parcels in a multi-parcel mailing group.**

**THE FINDING THAT GOVERNS HOW THIS MAY BE PUBLISHED: mailing-address grouping conflates OWNER with
AGENT.** Validated against the 2017 names (whose proper role turns out to be **validator, never the
map's spine**): 2180 Milvia = 176/178 CITY OF BERKELEY and 1111 Franklin = 52/53 UC REGENTS, both
clean — institutions mail to themselves, and grouping even absorbs name variants for free. But
**2278 Shattuck is 25 DISTINCT owners behind 44 parcels** and 2941 Telegraph is 31 behind 42 — those
are property managers' mail drops. "One owner holds 47 parcels on Shattuck" would be false. So every
key is classified and the class travels WITH the row: **1,175 single_owner · 1,334 agent_or_servicer ·
798 mixed · 3,695 unverified · 22,161 single_parcel**. Only `single_owner` may be described publicly
as one owner's holdings. An **evidence floor** (>=3 names and >=30% coverage) was necessary: PO Box
4747, Oak Brook IL — 173 parcels, exactly ONE 2017 name — first classified `single_owner` on that
single row; the floor moved 1,532 parcels out of confident classes.

**Two traps recorded in the script, both previously paid for here:** (a) the roll is a **VINTAGE**,
published 2025-07-07 and a year behind the live Parcels feed (Keeler reads $1,123,631 vs $2,411,800
live — the exact staleness Dan Lindheim reported) — historical panel, NOT a current-value source;
`berkeley.db` stays that. (b) `Mailing_Address_Effective_Date` **IS NOT TENURE** — it equals
Latest_Document_Date, and reads 2021 on 2811 Benvenue, owned since 1988. Same artefact as the
2026-08-14 "years held" correction. True years-owned still needs the Recorder deed index WITH
document type. Also added: retry-with-backoff on the county API after a transient HTTP 304 arrived
mid-pagination on a fetch that had just succeeded twice (harvester rule: retry before believing).

**NAMED-OWNER LAYER WIRED IN (same session).** The county publishes no names, but the CITY does:
`data/raw/business_licenses_20251115.json` holds **3,286 rental business licences, every one carrying
an APN**, and a rental licence is filed BY the owner. Validated before use — across 2,945 parcels
present in both, **78% of licence names share a name token with the 2017 assessor name**, independent
confirmation that the licensee is the owner and not a tenant. Now on `owner_signals` as
`named_owner` + **`named_owner_source`** (`business_licence_2025-11-15` or `none` — unknown WITH
provenance; a 2025 licence and a 2017 extract are different claims and must never render alike):
**2,925 parcels named** (2,298 residential / 627 commercial), **1,137 of them on keys mailing-address
grouping could not resolve**. Also parsed `licensed_rental_units` from the licence description
('RES. RENTAL - 4 UNITS') on 1,640 parcels — an independently-sourced unit count for the rental
stock, useful to the ghost-units work. It works: on the 2941 Telegraph mail drop the layer returns
KURDYS DOUGLAS, NENE RANCH LLC, S & C LLC and T AND W PARTNERS on separate parcels — proving
separate owners behind one manager, which is what the classifier could only infer.

**Cross-checked the Rent Board extract too** (`data/reference/rent_control.csv`): it carries
`Owner_Name` AND `Manager_Name` as separate fields — the distinction we had to infer — and confirms
the mail drops independently (2941 Telegraph: 3 different owners, ONE manager, Sam Sorokin). Only 139
parcels, so it is a partial extract. **This raises the value of pending CPRA #26-2375** (the full Rent
Board registry): it carries owner and manager names for the rental stock, which is exactly the cohort
the county withholds and the one that breaks portfolio grouping.

**TWO CPRA DRAFTS WRITTEN (not sent).** `notes/2026-09-07_cpra_assessor_roll_with_names.md` and
`notes/2026-09-07_cpra_recorder_grantor_grantee_index.md`. The Assessor one is deliberately tiny: we
already ingest **every other column** of that exact published table, so it asks for **one added field**
(assessee name) on a dataset the county already publishes — and we can show we load it correctly.
The Recorder one turns on a single rule: **ask for the INDEX, never the IMAGES** — Gov. Code § 27301
restricts document *images* online but not the index, and images are where the cost and the objections
live. **Document type is the prize**: it separates a grant deed (a sale) from a deed of trust (a
refinance), which is the only way to get true years-owned — the figure this project has now got wrong
TWICE from two different fields (the 2017 `LatestDocu`, and `Mailing_Address_Effective_Date`, which
says 2021 for a parcel owned since 1988). Both drafts flag that the CPRA was recodified in 2023, so
the § 6250-series numbers in every online template are stale; verify sections and current officeholders
before sending. Expected pushback (bulk-personal-information; images) is answered in the Recorder draft:
the index is already sold in bulk to the aggregators who supply Zillow and the Chronicle's map.

**OPEN / NEXT:** (a) **`aff877f` back-port — a regeneration trap.** That commit edited three served
map HTMLs but only ONE generator (`gen_bond_incidence.py`); `gen_ownership_map.py` and
`gen_yearbuilt_timelapse.py` never got the clipboard handler or the Regrid link, so **re-running
either silently reverts a shipped feature.** Must be fixed BEFORE any data refresh touches those two
maps. (b) Re-base the ownership map on `owner_signals` (owner-occupied / absentee / classified
portfolios / 2023-25 turnover) and label the 2017 names honestly, or retire them from the spine.
(c) The gated refresh cascade (assessor -> parcel_facts -> maps -> explorer -> promote) plus a
maps-staleness check in `deploy_gate.py`, which today guards `explorer_data.js` only. (d) Regrid, when
the new request lands, narrows to exactly two things: **names**, and history **before March 2023** —
check the licence terms against the standing publish-all-names decision (`gen_bond_incidence.py:40`).

## 2026-09-06 — historic Panoramic buildings added to v2 (reconstructed_secondary)

**Update:** UC Storage (proj918) + 2130 Center (proj919) also added as NON-RESIDENTIAL
entities (0 units, tagged non_residential + reconstructed_secondary) per John — total 909.

12 pre-2018 Panoramic Interests buildings (506 units) added as full project entities (ids 906-917,
Completed), the housing subset of the Kennedy tour's 14 historic buildings; the 2 non-housing
(UC Storage, 2130 Center) excluded. They predate the CPRA feed, so each is tagged with the NEW
`reconstructed_secondary` classification + confidence (MEDIUM developer-site / LOW tour-caption) +
an as-built version description naming the source — every metric can filter them, every record shows
its origin. Affordability captured where known (GAIA 19 LI, Fine Arts 20, Acton 20, Bachenheimer 7).
Snapshot keep_snapshot_2026-09-06_pre-panoramic-historic-entities.db; view-verified; v_projects_flat
895 -> 907. Explorer re-exported + promoted (shown on site per John). RHNA unaffected (all completed
pre-2022, no BP events). Also this session: 12 tabulation-form structures written; Accela probe/
harness fixed; Clariti requirements doc; branch-hygiene exact-mirror deploy.

**Still open:** harvest the 4 construction-era Accela B-records (Fine Arts B2006-04062, UC Storage
B2008-00223, 2130 Center B2010-02709, Shattuck Studios B2016-05441) for documents to attach — needs
the Building-module doc harvester (harvest_plansets is Planning-only).

## 2026-09-05 — JN-L §8b: the itemized per-permit fee layer (live AgencyCounter total_fee, gated)

**The gap JN-L named is now filled.** §8 has always carried v2's *aggregate* fee layer — one
un-itemized "total paid" per project ($14.1M / 57 projects) — and flagged the per-permit itemized
fees as "NOT MATERIALIZED in v2 (data gap)". `scripts/harvest_permit_fees.py` swept the 112
reportable non-UC projects (>=20u) through the AgencyCounter JSON API and pulled `total_fee` per
building permit into a **dated, frozen snapshot** `data/reference/permit_fees_2026-09-01.csv`:
**131 fee-bearing permits across 60 projects, $1.76M**. The fiscal signal is clean —
**new-construction Building Permit fees carry 87% of it** ($1.53M / 42 permits; the 124-unit
1750 Sacramento tower alone was charged ~$665K), while 36 demolition permits are $204K and 53
other-trade permits $26K.

**New JN-L §8b** (`build_jn_l.py`) reads the frozen snapshot, classifies BP/demo/other, plots the
top-15 charges (plotly), and **links the fee stream to JN-J §4b**: the big BP fee is charged at
permit issuance, so the 2024->2026 large-project *application* collapse is a leading indicator of a
coming BP-fee-revenue decline. The text-sandwich after-note is honest about the limits —
`total_fee` is populated on only a MINORITY of records (complementary to, not a replacement for,
the $14.1M aggregate), no cash-flow timing, and **no party names** (the who-pays->city network still
needs the Accela CapDetail *Contacts* harvest — queued next step).

**Discipline held.** 4 gated figures added (`itemized_fee_permits` 131, `itemized_fee_projects` 60,
`itemized_fee_total_k` 1763, `itemized_bp_max_k` 665); baseline **appended**
`data/baselines/fiscal_flows_baseline_2026-09-04.json` — all §2-§8 figures UNCHANGED (v2 sha drift
only, from this session's UC bed-count + Jaynes writes, which don't touch COs/valuations/fees), per
the `append_note`. Notebook executes clean (30 cells), gate PASSES in-notebook, all 4 plotly figures
survive HTML export (added `pio.renderers.default='notebook_connected'` to setup, same fix as JN-J).

---

## 2026-09-06 — branch hygiene fixed; Kennedy video shipped; deploy is now an exact mirror

**The tangle was mostly an illusion, and nothing was lost.** Local dev held everything (the new
Kennedy video committed 2026-09-05 as `ded45ec`), but was 54 commits ahead of a 3-day-old
origin/dev and 256 ahead of main — so the "disappeared chat" had simply committed locally and never
pushed. Pushed dev → origin (`8b7b82f..ded45ec`); origin/dev is current and the work is backed up.

**The real bug: `deploy.sh` was additive.** `git checkout "$DEV" -- docs kml` updated and added but
never DELETED files dev had removed, so main accumulated every tour package ever deployed — 398 dead
KML files, 2.4M lines, none referenced by the live tours.json. Fixed: it now `git rm -rq docs kml`
then restores dev's exact set, so **main === dev for docs/+kml, deletions and all**. No exclude
list.

**Measure U decision (reverses the earlier caution):** John re-read
`docs/berkeley2050/evaluation-1-measure-u.html` and confirmed it is legitimate to keep PUBLIC — in
the Vision 2050 context it is a coherent historical comparison to the 2022 Measure L bond, not
advocacy. The selective-push machinery that was meant to withhold it never actually did (it was live
all along). With nothing to withhold, the deploy rule collapses to "public site = all of dev's
docs/+kml." `team/measure-u/` stays deliberately non-deployed (internal evidence site, distinct from
the published evaluation).

**Deployed (`94beaff..e81a533`, pushed):** the new Kennedy/Panoramic video `9t5bdNZwhFA` replaces
the old cut, and the 398 dead packages are dropped. All 16 gate checks pass, including "every
catalog package exists on disk." main now mirrors dev exactly (blank docs/+kml diff). Cloudflare
redeploys from origin/main on its own; propagation can lag a few hours.

**The clean workflow, going forward:** dev = the whole world, push freely as backup. `main` = a pure
exact mirror of dev's docs/+kml, regenerated each deploy via `scripts/deploy.sh` (deliberate publish
step, gated, no auto-publish of half-finished work). No private repo, no exclude list, no selective
push.

---

## 2026-09-04 — owner join reached the site; the label engine's placement faults found and fixed

**The owner join had never been published.** `export_explorer_data_v2.py` writes
`docs/explorer_data_v2_working.js`; `docs/explorer.html` -- the page every link on the site points
at -- reads `docs/explorer_data.js`. Promotion between them is a manual copy nobody had run. The
live explorer was serving data whose own header read **2026-08-10**: 28 owners populated out of
895 projects, against 852 in the working file. The export prints a cheerful success line about a
file nobody serves, and `deploy_gate.py` passed 15/15 while shipping month-old data.

Promoted and deployed (`db51945`, main `2129539`, pushed): owners 28 -> 852, architects 44 -> 49,
plus 2128 Oxford's corrected 456 units / 27 stories. Shape was checked BEFORE copying -- both files
declare the same `DATA` variable and the same 9 top-level keys -- rather than discovering a break
after. The deploy also carried `docs/methodology/geometry_and_tours.md` and the recovered
`kml/tours/panoramic-kennedy-legacy.kml`, both committed earlier and never published.

**A gate check now blocks it (`2001854`), negative-tested against the real pre-promotion file** --
it FAILS and names both dates and the two commands that fix it. A gate that has never fired is not
evidence of anything.

**The same bug was in the labels, and had already shipped a wrong number.** `gen_svg_labels.py`
cached on "does `<slug>.png` exist" -- a filename no data change can touch. `2128-oxford-st.png`
was rendered at 11:19 saying *485 units / 26 stories*, ninety minutes before the write that made it
456 / 27; any tour built after would still have shown 485. The cache now hashes the SVG into a
`.sha` sidecar and re-renders when and only when something DISPLAYED changes. All 894 re-rendered.
SCALE 1.20 -> 1.60 (John: "still hard to read"); John also set Earth to Large, so size is settled --
do not raise it again without asking.

### Four placement faults, all found by John watching, all real bugs rather than tuning (`145899a`)

- **`orbit_of` was EMPTY in `--all` mode.** It was built from `targets` AFTER the `--all` branch
  replaces them with proximity entries carrying `(None, None)`. So `being_orbited` was false for
  every building *including the one being orbited*: the subject moved on the every-other-leg cadence
  meant for distant pass-bys, and `--orbit-focus` never fired. The comment directly above claimed
  the spans were "retained and used for cadence below" -- they were retained in `spans`, and nothing
  read them. **A comment asserting a fix is not the fix.** 2190: 15 placements -> 59.
- **A label now places on the leg it lights.** The static placemark sits at the centroid at roof
  height (`LIFT_FRACTION 1.00`) as a fallback for the animation to override, but a label lit on an
  odd leg was not moved until the next even one and showed there first. 2420 Shattuck (roof 59.5 m)
  is lit so briefly that the fallback was most of what was on screen.
- **A pass-by is placed once, from closest approach.** The still rule existed for short spans but
  could never apply in `--all`, whose targets carry no span to measure.
- **The climb is rate-limited**, as the bearing already was.

### The radial pump (`6796d35`) — worth remembering, because the obvious fix is wrong

2700 Shattuck's label breathed in and out **four times per orbit, once per corner**, 36 m to 77 m.
Everything else was smooth: 59 placements over 59 legs, bearing at 6.4 deg/leg against a 12 deg cap.
`SOFT_M` cannot fix it -- it rounds corners over a 3 m scale and the swing is 41 m. **The
oscillation is the shape of the support function itself**, not a corner artifact: half-width 36 m,
half-diagonal 77 m.

**The constraint is one-sided, and that is the whole lesson.** The label must stay OUTSIDE the
footprint or Earth depth-tests it away behind the building, so reach may only be smoothed UPWARD.
Blending toward the mean -- the obvious move -- sinks it into the mass at the long ends. Fully
smoothed upward IS the circumradius circle, already rejected 2026-09-02 for standing 71-79 m off a
short face. So: a floor at **0.75 of each site's own max reach** plus a **3 m/leg radial limit**.
2700 swing 41 -> 24 m; 2190 30 -> 18 m. **Damped, not eliminated** -- `REACH_FLOOR_FRAC` is the
taste dial (0.85 would give ~11 m swing at ~12 m further off short faces).

Also fixed (`a17b4c6`): geometry names are matched to v2 addresses on a normalised key, so
2099 M L KING JR Way ("2099 MLK Jr Way" in the geometry) stopped being silently dropped.

### Where it stands

`kml/tours/packages/shattuck-s2n-path-labelled__geom-a3d103322890.kmz` -- 60 labels, 9.2 MB, with
John to record. **First package built on current geometry**; every other package is still
`geom-3b3f51826e15`. Its inner tour was renamed "Shattuck Ave S-to-N · LABELLED · 60 buildings"
because the unlabelled package carries an IDENTICAL tour name and Movie Maker would list two
indistinguishable rows.

**Queued, in order:** (1) `svg_label_tour.py` should write the package directly -- sha name,
distinguishing tour name -- instead of scratch/ + Desktop needing hand-placement (John: after he
records). (2) The 2274/2276 overlap: two real buildings 21 m apart, both labelled, boxes likely
colliding; fix is a vertical stagger for close pairs. (3) Six tours still on the OLD engine and the
smaller labels: private-200, bancroft-e2w, uc-dormitories, san-pablo-n2s, durant-w2e,
university-880-uc. (4) 2190 Shattuck's 452 units still unverified against its plan set. (5) JN lane
must append a new baseline -- proj133 is 456, not 485.

---

## 2026-09-04 — 2128 Oxford corrected to the ZAB-approved plan set (485 → 456), and v2's first real second version

The three competing numbers turned out to be three different quantities, not a disagreement:

| Figure | What it actually is |
|---|---|
| **485** | the **2023 SB330 application** count. Entered via `migration_v1_to_v2_20260507` with **no source document**; its version description is verbatim the application text ("26-story… 485 dwelling units (includes 5 ELI and 42 VLI)"). Both affordability rows carried confidence 3. |
| **463** | the **density-bonus ceiling**, not a count. Base 333 units at max residential density + 130 bonus units (12% VLI = 40 units, earning a 38.75% bonus). |
| **456** | the **proposed and approved** total — seven under its own ceiling. |

**456 is confirmed by two independent primary sources:** the City's own **1.E Tabulation Form**
(doc 2350, 2023-11-03: "Number of Dwelling Units — existing 16, proposed 456") and the
**ZAB hearing plan set** (doc 2188, 2024-09-12, zoning-compliance table). The downloaded PDF was
identity-checked by SHA256 against the stored hash for doc 2188 — exact match.

The same zoning table also corrected the height: **27 stories / 285'-4"** (v2 had 26 stories and a
null height_feet). Zoning allows 180'; the excess is a state density-bonus waiver. The level
schedule corroborates (L01, L1.5, L02, L03-05, L08-22, L23-24, L25, L26).

**This is the first genuine second version in v2.** Rather than mutating version 130, the write
APPENDS `project_versions` id **906** ("ZAB-approved plan set", type 3 *entitled*, sourced to doc
2188, confidence 1) and repoints `projects.current_version_id`. Version 130 survives untouched as
application-era history — which is exactly the modelling gap the 2026-09-02 architect-scoping entry
flagged as unfilled. It is now filled for one project.

**Affordability HELD at 47 VLI / 409 market by John's instruction.** The approved density-bonus
table names 40 VLI, but that is the *qualifying minimum* for the 38.75% bonus, not a cap on
delivery. 47 is itself unverified (the application's 5 ELI + 42 VLI, collapsed to VLI by the
migration), so those two rows carry **no source document and confidence 3**, while `total_units`
above them is confidence 1. A version whose total is verified and whose split is not — recorded as
such rather than smoothed over.

Snapshot `keep_snapshot_2026-09-04_pre-proj133-zab-version.db`; integrity_check ok before and after.
Two attempts rolled back cleanly first (the partial unique index
`idx_one_current_version_per_project` requires demoting the old `is_current` *before* inserting the
new row; then a placeholder-count error) — the guarded-write pattern caught both with no partial
state. Guards after commit: one `is_current` flag, affordability sum 456 = unit_program total 456,
zero orphaned `current_version_id`.

**Effect on the ≥200-unit cohort:** 21 projects, **10,925 → 10,896 units**. No project crossed the
threshold. For the 15-project subset reported to John on 2026-09-02: **4,558 → 4,529**, entitled
**2,735 → 2,706**.

**Plan-set verification status of the four largest private projects (this arc's other output):**
- **1974 Shattuck — 599 CONFIRMED**, plan set matches v2 exactly.
- **2700 Shattuck — 359 CONFIRMED**, 2026-08-20 scope: "8-story mixed-use residential development
  with 359 dwelling units… with State of California density bonus".
- **2190 Shattuck — consistent but unverified on units.** Feb-2026 scope confirms the 34-story
  density-bonus increase and the architect v2 already carries; the 452 count was not independently
  checked.
- **2128 Oxford — corrected, above.**

**For the JN lane:** this one DOES move derived figures (total_units, height, market_units on
proj133; any ≥200 or citywide unit sum). A new timestamped baseline must be appended —
`total_units` for proj133 is now 456, not 485.

**Not yet done downstream:** `docs/explorer_data.js` re-export, the 2128 Oxford label PNG
(units, stories and height all appear on it), and re-recording any tour that flies it.

---

## 2026-09-02 — architect rows version-scoped (and what that does not fix)

The 6 plan-set architect rows now carry `project_version_id`, so a later revision can record a
different architect without either row becoming ambiguous. Snapshot
`keep_snapshot_2026-09-02_pre-version-scope.db`; integrity_check ok. The 34 `applicant` rows are
deliberately left unscoped for now — same treatment is available if wanted.

**What this does NOT capture, and it matters.** Every one of those six projects has exactly ONE
version in v2, all labelled "Initial migration". So scoping buys future safety, not history:
2190 Shattuck has had **four** architects across its schemes (WRNS, Trachtenberg, SDT design,
Myefski of record) and v2 has nowhere to put three of them. Recording that history needs real
`project_versions` rows per scheme, which is a modelling job, not a field edit. Until then every
architect row means "as of that plan set's date", which is what each row's note says.

**For the JN-L lane:** this write changes no figure JN-L derives — it sets a foreign key on six
existing rows and adds no units, valuations or parcels — so it should NOT trip the conservation
gate the way the owner join did. Flagging it rather than leaving it to be discovered.

## 2026-09-02 — the 1.E hunt is CLOSED: the corpus is as complete as Accela allows

**Result: 25 records enumerated, 0 tabulation forms.** The negative is worth more than the hunt.

**How the number collapsed.** 847 active projects have no tabulation form; 768 had never been
visited by any harvest. But **752 of those have <10 units** — the CO-only ADU cohort (713
`completed`, matching CLAUDE.md's 713): no Planning entitlement record, no inclusionary trigger,
so no 1.E exists. Six more are **UC/BART, agency-exempt**: 2200 Bancroft, 2400 Bowditch, 2556
Haste, 1950 Oxford, Ashby BART — the four largest never-visited projects by unit count, which
look like the richest targets and are impossible ones. **Actionable set: 13.**

**Discovery then harvest.** `experiments/accela_scrape/harvest_address.py` ran live for the
FIRST time (its docstring warned the ACA selectors were unconfirmed) — **it works, fill_ok=True.**
5 of 13 projects resolved to 25 Planning records; 8 returned zero, retried with street-name
variants, still zero — real absence, not a query artifact. All 25 enumerated: **25/25
NO-PLANSETS.**

**Renumbering finding.** None of the 25 carry `ZP/AUP/DRCP/DRCF`. Berkeley Planning now issues
**`PLN`** (12), with `ZCBL` (8), `ZCBP` (3), `DRSA`/`DRSL` (2). A harvest keyed to the old
prefixes will silently miss every current record.

**Standing conclusion:** the 1.E gap is NOT a harvesting gap. Do not re-run without a new
source — a CPRA request, not the scraper.

---

## 2026-09-02 — nine 1.E forms were filed as "other" (GATED WRITE — this entry was lost once)

**The write.** 9 rows re-typed `document_type_id` 23 -> 25 via
`scripts/fix_tabulation_doc_types.py` (transactional, per-row rowcount==1). type-25 **71 -> 80**,
projects with a tabulation form **41 -> 45**. Snapshot
`keep_snapshot_2026-09-02_pre-tabulation-retype.db`; integrity_check ok. Committed `0367cab`
(the script only — see the collision note below).

Among them **2190 Shattuck (452 units) and 1974 Shattuck (599 units)**, the two towers the
homepage calls the tallest in the pipeline. Their affordability tabulations were in hand all
along, filed where a coverage query could not see them.

**NOT a blanket update.** type 23 is a catch-all: `documents` id 1412 is a Phase I
**Environmental Site Assessment** appendix. A sweeping `UPDATE ... WHERE document_type_id=23`
would have relabelled an environmental report as an affordability form. Excluded by id, and the
transaction ASSERTS it is still type 23 before committing.

**STANDING LESSON: measure 1.E coverage across document types, never on type 25 alone.** A
target list built on 25 alone counted three already-covered projects as missing.

**⚠ CONCURRENT-LANE COLLISION (2026-09-02, ~15:40–16:30).** This entry was written twice and
lost twice to another session editing `PROGRESS.md` at the same time. The first loss was
silent and dangerous: `git add PROGRESS.md` staged nothing because the other lane had already
overwritten the file, and the commit still reported success because a second file in the same
commit had changed. **The DB write and the scripts were never at risk — they were committed.
Only the narrative record died.** If you edit PROGRESS.md while another lane is running, write
and commit in one step, then VERIFY the commit actually contains the file.

---

## 2026-09-02 — applicant and architect written; ⚠ JN-L NEEDS ANOTHER BASELINE APPEND

**For the JN-L lane** (your session name rotated and the socket I replied to is gone, so this is
the durable channel you named): **v2 changed again — 40 participant rows — so JN-L's gate will
halt and want another appended baseline.** Snapshot
`keep_snapshot_2026-09-02_pre-applicant-architect.db`, integrity_check ok.

    34 applicant rows      (role 18, was 0)
    6  architect rows      (5 architect_design, 1 architect_record)
    24 organizations created

Role coverage now: `owner_current` 852, `architect_design` 49, `developer_of_record` 39,
`applicant` 34, `architect_record` 1.

**Your tabulation-form tip was right about the field and wrong about who is in it**, which
matters if anything downstream reads it. 34 of 45 forms fill *Applicant's Name*, but on these
forms the applicant is usually the **ARCHITECT filing on the owner's behalf**, not the developer
— ISAIAH STACKHOUSE appears 9 times, Studio KDA staff 7 times; only a minority are development
entities (Riaz Capital, Gilbane, Laconia, Core Berkeley Oxford). They are written to role
`applicant`, NOT `developer_of_record`, and each row's note says so. **Do not read applicant as
developer.** `developer_of_record` is unchanged at 39.

Useful side effect: several applicants independently corroborate the architect. 2190 Shattuck's
form says "Isaiah Stackhouse, SDT Architects" — a third confirmation after the plan-set title
block (STACKHOUSE DE LA PEÑA TRACHTENBERG ARCHITECTS) and SFYIMBY's "SDT Architects". SDT is
the initials.

The 6 architects came from plan-set title blocks, written to the role each block actually states
(`DESIGN ARCHITECT` vs `ARCHITECT OF RECORD`), with document id and plan-set date, and
**confidence 2 rather than 1** for the two whose evidence is a name on the sheet rather than a
labelled field (1974 Shattuck, 2352 Shattuck).

**Confirmed dead end, do not re-test:** the CPRA `BP_Annual` feed carries no applicant, agent,
contractor or professional column — the JN-L lane read both header rows directly. Lenders and
equity have no repo source; CTCAC staff reports cover the LIHTC subset, market-rate needs
fee-based recorder data.

## 2026-09-02 — 5.44 GB reclaimed from `scratch/`, verified against R2 first

**Why.** The startup disk hit 100% (118 MB free of 228 GB) mid-session and commands
began failing with ENOSPC. Cache clearing bought 6.9 GB; this was the durable half.

**What was deleted.** 128 harvested plan-set files under `scratch/2026-08-23/`
(`harvest_stage_phase2`, `harvest_stage_batch2`, `extract25`, `extract`) and
`scratch/2026-08-22/plansets`. Every one verified three ways before removal:
sha256 matched a `documents` row carrying an `r2_url`; HTTP HEAD on that URL
returned 200; `Content-Length` matched the local byte size. All 128 passed, no
failures. Recovery manifest (path, bytes, sha256, r2_url) is committed at
`notes/2026-09-02_r2_verified_deletion_manifest.tsv`, and the recovery path was
PROVEN after the fact by re-fetching a deleted file and matching its hash.

**What was deliberately KEPT — 17 files, 463 MB.** These are NOT in R2:
5 harvested plan-set PDFs (3030 Telegraph 2023-06-08; 2115 Kittredge 2022-10-31
and 2023-01-27; 2700 Shattuck 2026-06-30 and 2026-08-20) plus 12 derived PNG/txt
crops. **The 5 PDFs are a real gap in the mirror and should be uploaded.**
`experiments/accela_scrape/upload_harvest_to_r2.py` reads its manifest from
`/tmp/harvest_stage/manifest.csv` — and macOS purges `/tmp` on restart, which is
the likely reason the August harvest was never uploaded. Fix the path when uploading.

**Gated write, same day.** The 5 kept PDFs were uploaded to R2 and registered:
`documents` 2250 -> 2255 (ids 2389-2393, all `document_type_id 2` plan_set), r2 coverage
301 -> 306, `integrity_check ok`. Snapshot `keep_snapshot_2026-09-02_pre-r2-plan-set-docs.db`.
New machinery: `scripts/upload_pdfs_to_r2.py` (file-driven, not manifest-driven; reads
`.env.r2`; address slug from the DB; verifies every upload; refuses `/` or `:` in a key).
**It caught a real collision:** `proj12_2115-kittredge-st_2023-01-27.pdf` was already held by a
DIFFERENT document — the 141 KB Zoning Tabulation Form, `documents` id 2307 — because 2115
Kittredge filed a tabulation form AND a revised plan set on the same date and the
proj+address+date convention maps both to one key. A plain upload would have destroyed 2307 and
silently broken its published URL. Verified intact at 140,886 B.

**1.E status (asked 2026-09-02): no new ones found.** The 1.E corpus is 71 tabulation forms
across 41 projects, **all 71 already in R2**. A follow-up audit of the 64 small PDFs that the
first sweep's 1 MB threshold had skipped found **zero** unmirrored. The open question is
COVERAGE, not mirroring: the August 1E harvest visited 118 projects and only 19 came away with
a form. The harvest was correctly aimed (1,020 ZP records queried vs 36 B), and 93 of the 99
projects without a form WERE queried on a ZP record and returned nothing — so this is absence
at the source, not mis-targeting. Per the retry rule in CLAUDE.md a 0-result is not evidence of
absence until retried, so those 93 are a re-harvest candidate, not a closed finding.

**Still open (not done):** the 18 v4 snapshots in `databases/` (2.1 GB, of which
~1.8 GB is 15 intermediate pre-write states from the 28 Jun – 3 Jul arc). These are
GITIGNORED — no backup — so they are held pending John's call on whether v4 restarts.
Note `berkeley_housing_v4.db` has not been modified since 2026-07-02, while CLAUDE.md
still calls v4 "the ACTIVE" track; that line likely needs a correction either way.

---

## 2026-09-02 — owner of record for 824 projects, from data we already had

**John was right and I was wrong.** I looked only at `berkeley.db.parcels`, found no
owner column, and told him the assessor carried no owner names. It carries them in
`data/reference/berkeley_parcel_owners_2026-08-13.csv` (28,850 APNs) and in
`berkeley.db.addresses_arcgis` (64,887 rows with `OwnerName`). A wrong conclusion
from looking in one place.

**The write.** Joined through `housing_rules.apn.to_canonical_apn` — the CSV holds
hyphenated assessor APNs (`59-2289-30-1`), the ArcGIS table space-separated ones
(`016 142505700`), and neither joins to v2 raw. 813 organizations created, 824
`project_participants` rows at role `owner_current`. **Coverage 28 → 852 of 895
active projects (3% → 95%).** Snapshot `keep_snapshot_2026-09-02_pre-owner-join.db`;
integrity_check ok. Assessor capitalisation preserved (source-faithful), and each
row records that APNs are not stable identifiers, so this is current-as-of the
2026-08-13 file rather than a historical claim.

**The 43 still without an owner** are mostly UC and institutional land — 2556 Haste
(People's Park), 1950 Oxford (Anchor House), 2131 University — plus a few whose APN
has no row in the parcel file. Those need the re-plat check, not another source.

**Still open: architect and developer.** Coverage is 44/895 and 39/895. Three
sources, ranked by cost:
- **Plan-set title blocks** carry `OWNER:` and `ARCHITECT:` as labelled fields —
  proven by extracting *Studio KDA* for 2449 Dwight. 301 R2 documents cover only 71
  projects (the rest are resubmissions), so it is 71 downloads at ~54 MB each,
  ≈3.8 GB from our own bucket. Would fill about 41 architects.
- **Accela** yields Owner in plain HTML with NO JavaScript — verified on a live
  record. Its value is `Licensed Professional`, which is where an architect appears.
  But only 2 permits carry a `source_url`, so anything wider needs capID discovery
  first. That is a real build, not a script tweak.
- **SFYIMBY** names both architect and developer, including firms no city record
  holds (2190 Shattuck: SDT design, Myefski of record, Landmark Properties owner).
  Secondary source, and projects change architects between versions — 2190 has had
  four — so it needs recording with a date and a provenance flag, never as primary.

## 2026-09-01 — image labels shipped; three of six corridors re-recorded

**The label system.** KML cannot fold text — Earth renders a `<name>` as one line
however long — so a label is now a rendered PNG carrying four lines: address;
beds or units and status in the status colour; stories, height, floor area;
architect and date. `gen_svg_labels.py` writes the SVG directly (it is just XML)
and rasterises with `qlmanage`, which is already on the machine and preserves
alpha. No image library is installed. Dates print to their RECORDED PRECISION —
a year-precision `filed_date` prints as "filed 2024", never an invented day.

`svg_label_tour.py` applies it to any tour: it finds the orbits from the camera
track (or from gen_dorm_tour's BUILDING markers, which are preferred because the
heading heuristic merges all four dorm orbits into one), lights each label by
proximity capped at the nearest five, and **moves the label to the camera's
bearing at the footprint's circumradius plus 14 m on every leg**. That last part
is the general fix: Earth DEPTH-TESTS icons against 3D geometry, so any fixed
anchor is swallowed as the camera closes. Riding the near side needs only a
centroid and a bounding radius, so it works for a slab, an L of two blocks, or
the thirteen buildings of North Berkeley BART.

**Re-recorded and published (unpushed):** Durant `OVluqsM-QzQ`, UC dormitories
`y4jJtWDL8lA`, University `lAdvfKcatk0` — all 1920×1080 @ 29.97, encoder quality 3.
**Remaining:** Bancroft, San Pablo, and Shattuck.

**SHATTUCK IS BROKEN AND I DO NOT KNOW WHY.** Movie Maker hung twice at 2.0 and
2.5 min of a 7:40 render — 39 minutes with zero bytes written at 205% CPU. Things
RULED OUT: the label volume (University rendered clean at 718 repositions against
Shattuck's 800); pre-warming (Shattuck was warmed before both failures, and UC
dormitories rendered clean with no warm at all); machine memory (the rate
recovered while swap was higher and free memory lower); sleep (`caffeinate` held
it awake). The only Shattuck variant to get past the failure point was
ORBITS-ONLY at 176 repositions — which also contains the new `--orbit-at` pair
orbit, so that is not obviously the culprit either. Next test if it recurs: the
cruise variant, which has no orbits.

**The write rate is a poor health signal.** University ran 10 → 6 → 8 → 1.5 → 8
MB/min and finished; cost per frame tracks scene complexity along the route, not
machine health. Only a flatline of many minutes has ever predicted a real
failure. I twice drew wrong conclusions from a slow rate — including advising a
cancel that would have thrown away a good render.

**I crashed Google Earth 19 times.** `prewarm_tour.py` addressed Earth over
AppleScript while it was still starting, in a loop calling `osascript` every 4 s;
each call segfaulted it inside `aeProcessAppleEvent` and the call relaunched it.
19 crash reports in 73 seconds. The script now REQUIRES Earth to be already up
and answering, and stops dead rather than retrying. It must never launch Earth.

**Standing operational notes.** Earth's disk cache is pinned at its 2048 MB
maximum and full, so loading a second corridor evicts the first — record one at a
time. Never kill Earth between recordings (60 MB when idle, and the cache is on
disk); deleting Temporary Places is the part that matters, because every package
draws the same 196 buildings. Movie Maker settings persist only once a render
runs; `ResolutionPreset = 0` is the Custom slot.

## 2026-08-30 — ⚠ INFRASTRUCTURE LANE: your update_legend.py edit was destroyed

The old `scripts/deploy.sh` reset the working tree on its failure path, discarding the
infrastructure lane's unstaged edit to `scripts/update_legend.py` (the wiring to
`scripts/viz/stage_legend_svg`). Not recoverable — it was never staged. `scripts/viz/` and
`docs/svg/` survive untouched. Details and the one hunk I could recover verbatim:
**`notes/infrastructure/2026-08-30_update_legend_edit_lost.md`**.

Cause removed in `97b2e7c`: deploy now builds its commit in a throwaway worktree and moves
`main` with `update-ref` — it never checks out a branch and never resets. Its guard also no
longer blocks on files outside `docs/` and `kml/`, so one lane's in-flight work cannot stop
another's deploy.

## 2026-08-29 — UC harvest: Bancroft corrected from the Regents, Bowditch deliberately left unsettled

All four UC projects now carry a source document. Before today only Anchor House did.

**2200 Bancroft — the bed count was right, two other fields were not.** UC Regents
item F3, 19 March 2025, is the approved scope: ~583 units containing ~1,625 beds
(508 triples, 21 doubles, 21 singles, 28 RA units, five staff apartments),
~353,000 gsf / 222,000 asf, ~500-seat dining commons, budget $443,503,000,
construction Jan 2026 → summer 2028. Corrected `height_feet` 253 → **263**,
`building_sqft` null → **353,000**, unit placeholder 550 → **583**. v2 had also
never recorded the **ten-story Durant wing** (~134 ft) — the building is
L-shaped with two heights, not a single 23-story tower.

**2400 Bowditch — left at 1,500 on purpose.** UC Capital Strategies says "more
than 1,500 beds"; **SOM, the design architect, says "up to 2,000"**. The project
holds only preliminary-plans funding ($10,130,000) with no approved scope, so
nothing is settled. v2 keeps 1,500 as the **documented lower bound**, both
sources are recorded so the disagreement stays visible rather than being averaged
away, and confidence drops to medium. `building_sqft` null → 550,000. The site
description was also wrong: bounded by Channing, Bowditch and Haste — **not
Telegraph**, which is People's Park's western boundary copied onto the wrong
project. `height_feet` 280 is flagged in-description as unverified; neither UC
nor SOM publishes a height in feet.

Both affordability rows dropped to confidence LOW — filing UC dormitory beds
under ABOVE_MOD is a migration artifact, not a finding.

*Pattern worth keeping:* every one of these errors came from a V1 migration
record whose figures nobody had ever checked against a source. Where a
description existed it was usually right and the FIELD was wrong (Haste 1,113 vs
1100; Bancroft's Durant wing). **Read the description before trusting the field
on any `migration_v1_to_v2` row.**

**Still open:** the People's Park SAHA building has no record of its own, so both
polygons read "1113 beds · Under Construction". 2400 Bowditch's bed count needs
re-checking when the Regents approve scope.

## 2026-08-29 — People's Park: 1,113 beds and a second building v2 never modelled

John asked whether 2556 Haste is really 1,100 beds across both buildings. It is
not. v2 already contained the evidence against itself — the version description
read "1,113 beds ... Includes supportive housing component" while `total_units`
said 1100, a V1 migration record with no source document, permit or event. The
absence of a permit is expected, not a gap: **UC is exempt from city permitting**,
so the CPRA stream carries other Haste addresses (2211, 1947, 2110) and nothing
at 2556. For UC projects the city record cannot corroborate anything; UC's own
documents are the primary source.

**The facts** (documents id 2384, type `official_source`, same pattern as the
Anchor House FAQ): student building = Judith E. Heumann House, 148 apartments,
1,113 beds, opening autumn 2027. Second building = ~100 permanent supportive and
affordable apartments, Satellite Affordable Housing Associates, construction
beginning only after Heumann House opens. **1,113 beds PLUS ~100 apartments.**

**Written** against snapshot `keep_snapshot_2026-08-29_pre-proj177-peoples-park-beds.db`:
`total_units` 1100→1113; `unit_program` 556→148 apartments at 7.52 beds (the 556
was a placeholder the row itself called "1BR for schema compliance" — and it is
what the page had been printing as "556 units"); affordability count follows with
confidence LOW, since filing UC dormitory apartments under ABOVE_MOD is a
migration artifact. First attempt rolled back on a CHECK constraint and re-ran.
UC total 4,997 → **5,010 beds**.

**A correction of my own:** the page copy I "fixed" earlier the same day said
"just under 5,000: 4,997 beds", derived from the bad figure. John's original
"over 5,000" had been right. Corrected to 5,010 with the SAHA building named
separately. *Lesson: deriving from v2 is not the same as verifying — v2's own
description contradicted its own field, and I read the field.*

**OPEN, needs a modelling decision not a field edit:** v2 holds ONE project for a
two-building site, so both polygons read "1113 beds · Under Construction" —
right for Heumann House, wrong three ways for the SAHA building (not 1,113, not
beds, not under construction). Hand-editing the label is undone by the next
`sync_status_from_v4.py`; the second building needs its own record. The same
question applies to 2200 Bancroft and 2400 Bowditch, whose figures are also
unsourced migration records that merely happen to agree with their descriptions.

## 2026-08-29 — the deploy gate now blocks the push

**What was wrong.** The gate was a heredoc inside a shell pipeline. A pipeline
exits with its LAST command's status, so a failed assertion never reached
`set -e` and the push went ahead regardless (2026-08-28, caught only by reading
the output by eye). A check that cannot stop anything is decoration.

**Now.** `scripts/deploy_gate.py` is a script that exits non-zero, reads the
**staged** tree (`git show :path`, not the working tree — the working tree is not
what gets pushed), and prints all 15 checks pass-or-fail before its verdict.
`scripts/deploy.sh` runs it as a plain command under `set -euo pipefail`, with a
trap that restores the tree and leaves main untouched on any failure.

Verified in both directions, not just the happy one: three deliberate violations
(advocacy content from `notes/` staged; a video added with no legend and no
catalog entry; a catalog entry naming a package not on disk) each returned exit 1
with main still at `origin/main`; a clean deploy returned 0.

**What the gate found on its first honest run.** Patrick Kennedy (`2mVF8kdjY-U`)
and the Adeline–Shattuck YouTube version (`LAW1WIUF_ks`) are on the homepage but
had no catalog entry — nothing recorded what geometry they show. Both now have
one, with `recorded_geometry_era` written as **UNKNOWN rather than guessed**:
they predate the catalog and no tour KML in the library corresponds to them, so
the generation they show cannot be recovered, only replaced by a re-recording.
Both carry `needs_rerecord: true`.

**Still open:** re-path Ashby (26.1° RMS weave) and Adeline (16.1°); redraw
University's west end to start west of I-80 (the published EAz7HmY0y-Q still has
the 490 m doubling-back); re-record University and the three May/June videos; the
Bay/marina tour awaits John's drawn path.

## 2026-08-28 [geometry/tours] — 🎬 swoops on all 21 corridor tours; John redrawing the weaving paths
**WAITING ON JOHN: hand-drawn paths to replace the derived ones.** Workflow proven three times (Shattuck, University, Durant): John draws a Path in Earth Pro, saves to `kml/tours/control_points/`, names the file, and tells me. Then ONE command rebuilds everything: **`scripts/rebuild_corridor.py <control-points> --slug X --name "..." --street Y --orbit "..."`** — tour, swoop, cruise, swoop, street signs, kmz, packages. It exists because the four steps have a REQUIRED ORDER and `gen_corridor_tour.py` writes from scratch, so running it after the swoop silently removes the swoop.
**WEAVE MEASURED, so the redraw list is objective** (bearing change per vertex, RMS): College-Bancroft 30.6° (mine, an L-route, worst), Ashby 26.1°, old derived Durant 25.9° (superseded), Adeline 16.1°, Bancroft 9.3°, Oxford 4.4°, Telegraph 4.4°, **San Pablo 0.6° — needs nothing, John hand-corrected those control points earlier and it shows.** Hand-drawn paths sit at 16-22°, which is the street's own geometry, not weave.
**SWOOP (John's spec):** every corridor tour opens 50 m behind the start at 75 m above cruise, holds **8 s** facing 150 m down the route (tilt 69.4°), descends 4 s onto the start; at the end climbs 50 m beyond, turns to the **reciprocal heading** and holds 8 s looking back. `scripts/add_intro_swoop.py`, marker-guarded and idempotent. Applied to all 21 generated corridor tours, orbit and cruise. **24 s of swoop is 3.5% of Ashby's 680 s but 20% of Adeline's 119 s** — watch Adeline for front-loading.
**`--orbit-at lat,lon,alt,radius[,label]` ADDED** to `gen_corridor_tour.py`: `--orbit` matches names in geometry.kml and there are **ZERO buildings west of I-80**, so the yacht harbour (and any park, pier, intersection or the Campanile) could not be orbited at all. Alt and radius are what you want to see; the flag backs out the internal `roof+10` and `rad*2.2`. Verified over open water.
**⚠ EAz7HmY0y-Q (University, the FIRST video on the homepage) NEEDS RE-RECORDING.** My west-end extension prepended three vertices in EAST-TO-WEST order, so the flight opened by running 490 m backwards then reversing — a 180° bend in a hand-drawn path. Fixed (bearings now 88/88/88/76/76/81/81/81, max bend 12.1°, true length 3.88 km not the 4.37 I reported). **John saw the U-turn, thought it charming, and left it in;** he now wants University to start WEST of I-80 instead, so that end is being redrawn anyway.
**PLANNED — a Bay tour:** start on the marina pier, orbit the yacht harbour (`--orbit-at`), end at the I-80 overpass at `-122.3095`, which is exactly where University begins, so the two cut together as one flight from pier to campus gate. **Joining two tours = concatenating their `<gx:Playlist>` elements into ONE `<gx:Tour>`; Earth has NO command to chain tours** and Movie Maker stops between them. `join_tours.py` deferred until the real pair exists. The seam needs the inner swoops stripped or the camera whips 180° between two 8-second holds.

## 2026-08-28 [geometry/tours] — 🎨 colours now MEAN the status; fill=stage + outline=agency; 61 packages
**Deployed generation `geom-d8b0ba53995b`.** The map's colours had drifted until they encoded almost nothing — 106 buildings shared one yellow holding In Review x75, Completed x18, Entitled x8, Permitted x5, and only 16 of 39 Completed buildings were green. The homepage legend was in consequence FALSE for about a third of the map. Now: **one colour per status, derived from v2's `status_label`, no exceptions** (`restyle_by_status.py`), and the **legend is GENERATED from the geometry census** (`update_legend.py`) so it can never again describe a colour a viewer cannot find — it already dropped grey and red on its own when Pre-Application and Stalled emptied.
**PALETTE IS ORDINAL:** warm = paper stages (In Review yellow, Entitled orange), cool = physical (Permitted cyan, Under Construction blue), Completed green; off-ramps red/dark-red; **agency = a double-width OUTLINE, not a fill** (John, 2026-08-28) — purple UC, magenta BART. The fill-only version cost 27 buildings / 2,928 units their status entirely, including 2200 Bancroft with excavation underway reading as "agency" and nothing else.
**UC IS LABELLED IN BEDS, NOT UNITS** (CLAUDE.md rule, 4 uc_project developments only): 2200 Bancroft 1,625 · 2400 Bowditch 1,500 · 2556 Haste 1,100 · 1950 Oxford 772. A private student project (The Valiant) is not `uc_project` and stays in units.
**HOLD_UNITS: 2036 Bancroft stays at 87** — the MAP IS AHEAD OF v2 there (87 from the plan set's own unit table; v2's 85 is a migration placeholder whose `unit_program` reads "Bedroom distribution unknown; placed as 1BR for schema compliance"). A blind sync would have regressed a primary-sourced correction. Data lane is gating the v2 fix.
**LABELS:** anchors lifted clear of their roofs (171 of 174 sat coplanar and flickered), and each placemark split into a polygon that always draws plus a label carrying a `<Region>`/`<Lod>`, so text appears only when a building is close enough to read — 125-150 labels used to compete for one screen at 2 km. 196 placemarks -> 392.
**TOURS: 61 packages**, `.kml` plus self-contained `.kmz` (the label icon is referenced by a relative href Earth cannot always resolve; a KMZ carries it inside). New corridors: **Ashby I-80→Claremont, Durant, College→Bancroft, University I-80→campus** (John's own drawn path, extended west on the ACTUAL street bearing rather than the drawn segment's, which would have landed 100 m off). Street signs for all eight corridors.
**THREE GUARDS EARNED THE HARD WAY, all now in code:** `build_tour_package.py --all` repoints the catalog AND prunes superseded generations itself (hand-pruning picked the wrong generation twice — once by frequency on a 53-53 tie, once alphabetically — each time leaving the catalog pointing at files that no longer existed); the splitter REFUSES to write a dangling `styleUrl` (a missing `_nolabel` StyleMap twin silently turned every In Review project grey and no structural check caught it); `.kmz` timestamps are pinned so rebuilds are byte-reproducible.
**LESSON WORTH KEEPING: structural checks are not evidence for a RENDERING change.** Placemark counts, well-formedness, extrude counts and round-trip equality all passed on a file whose skyline had lost its status colours. Appearance needs an appearance-level assertion — resolve the colour through the StyleMap and compare — or John's eye, which found it in one pass.

## STANDING: WHO OWNS WHAT (lanes, not session names) — read this before messaging a peer

**SESSION NAMES ROTATE MID-SESSION AND ARE USELESS AS ADDRESSES.** One session was `berkeley-data-84`, then `c9`, then `6f`, then `1d`, all in a single sitting; its peer went `60` → `99`. A ping addressed from memory BOUNCES, silently. This file already names six sessions that no longer exist (`2b`, `2c`, `07`, `da`, `b6`, `5e`) — treat every such reference below as historical, never as an address.

**Three rules that actually work:**
1. **Call `ListAgents` immediately before every send.** Never address a peer from memory or from a name earlier in the same thread.
2. **Lead every message with your LANE, not your name.** A lane survives renaming; a name does not. A message from an unfamiliar `berkeley-data-XX` that opens with a lane is a teammate.
3. **Record LANES here, never session names.** `CLAUDE.md` makes this file the first thing read at session start, so it is the only channel that survives both renaming and compaction. It is how a rehydrated agent rediscovers that the other lane exists at all.

**THE TWO STANDING LANES:**

- **GEOMETRY / TOURS.** Owns `kml/` (geometry, tours, control points, labels, the 61 tour packages `.kml` + self-contained `.kmz`), `docs/geometry.kml` + `.kmz`, `docs/tours.json`, and the homepage video blocks in `docs/index.html`. Derives building COLOUR from v2's `status_label` — never edits v2. Toolchain: `sync_status_from_v4.py` → `restyle_by_status.py` → `update_legend.py` → `build_tour_package.py --all`. Whole cycle ≈ 2 minutes per status change.
- **BUILDING DATA / HARVEST.** Owns the Accela/Clariti harvesters, CPRA ingestion, and **all gated v2 writes** (snapshot → read-only preview → STOP-for-John → guarded write). Adjudicates status. Pings the geometry lane whenever a `status_label` changes.

**The handoff contract:** data lane changes a status in v2 → pings geometry lane → geometry lane re-derives colours, rebuilds packages, re-stamps the catalog. Geometry lane NEVER infers a status change from absence of evidence; the data lane NEVER mass-flips on a permit alone (2800 Telegraph: a permit is not crews, and no permit is not no crews).
---

## 2026-08-26 [tours/cameras — session berkeley-data-2c] — 🎥 building loops: 3 were orbiting the wrong building (site-collision bug) — FIXED, 53 packages rebuilt · UNCOMMITTED, awaiting John review

**`scripts/gen_building_loop.py` indexed placemarks as `out[address] = ...`, so where several placemarks share ONE address the LAST in document order silently won.** That is not an edge case — it is precisely the multi-building projects, and it had put three loops on the wrong building:
- **1750 Sacramento (North Berkeley BART, 739 u, 13 buildings)** — the loop was orbiting **Avalon Walk-up E**, a 10.5 m three-story block, at a **14 m radius, 96 m north of the site centre**. The eight-story buildings were out of frame for the entire 59 s. Now a **site loop**: centroid of all 13, roof 28.0 m, radius 235 m (farthest corner is 107 m — every building is inside the orbit, verified).
- **Ashby BART (618 u, 5 buildings)** — was orbiting **MLK Building E**, 104 m north of centre, missing the Adeline Tower entirely. Now roof 28.0 m, radius 286 m.
- **2556 Haste (556 u, 2 buildings)** — was orbiting the shorter **South** wing (35.0 m) rather than the 40.2 m main mass. Now roof 40.2 m, radius 177 m.
- **2065 Kittredge** — height was stale at 28.0 m; the loops were generated at `7f58ba7` and **six geometry-correcting commits landed after them**, so the loop set never saw b26b561's 1.E-precedence sweep. Re-cut at the corrected **26.5 m**.

**A shared address is now aggregated into ONE SITE** (centroid over the union of rings, roof = TALLEST member — the shot must clear the tallest thing in it, radius = circumradius of the union); a one-placemark address behaves exactly as before. **Verification: regenerating all 28 loops rewrote exactly these 4 — the other 24 came out byte-identical**, so no reviewed shot was silently re-cut. Site loops are titled from the members' common name prefix (`North Berkeley BART · 13 buildings · site`), never after one member; a unit count is carried through only when every member agrees on it.

`build_tour_package.py --all` re-run: 53 packages, catalog verified (11 entries, 0 missing). It also corrected one package that had embedded a stale geometry name-stamp (`geom-cb78e26cf9fc` vs the current `geom-7acb5da80306`) — a two-pass artifact of `stamp_geometry.py` rewriting the name it hashes.

**MEASURED, NOT APPLIED — the eye-level pass uses a CONSTANT tilt of 72°, and six loops now look above their subject.** The aim tilt (camera pointed at the site's mid-height) is `atan2(radius, eye_alt − roof/2)`: ashby-bart 85.2°, 1750-sacramento 84.2°, 2556-haste 80.3°, **2150-kittredge 79.6°, 2352-shattuck 79.1°, 2065-kittredge 77.6°** — the last three are pre-existing, wide low-footprint buildings where a 121–125 m orbit already over-shot. For the other 22 the aim tilt is 61–76°, i.e. the constant 72° is close enough. **Fix would be one line — `tilt = max(72.0, aim)` — but it re-cuts 6 shots, so it is JOHN'S CALL, not applied.** The two BART site loops ship correctly framed in plan and spiral; only their final orbit sits ~13° high.

**NOT FIXED (same class, needs a different key):** **2200 Bancroft South** and **2400 Bowditch South** carry plain-text descriptions with **no `<b>ADDRESS</b>` balloon**, so `buildings()` skips them entirely — those two loops frame only the North tower of a 550/750-unit pair. Matching would have to move from address to name prefix. Flagging, not changing.

**Files (uncommitted, dev):** `scripts/gen_building_loop.py`, 4 loop KMLs, 5 packages. Nothing pushed.

**2036 BANCROFT REFIT — gated write DONE (snapshot `scratch/2026-08-26/geometry_pre-2036-bancroft-refit.kml`).** John spotted the footprint sitting inside an existing building. It was: a 11,636 sf box floating in the INTERIOR of APN 055-1894-017-04, **19 m short of Bancroft and 8 m short of Shattuck — touching no street.** The 2025-10-02 RESUB Entitlement Plan Set (local, `scratch/2026-08-23/harvest_stage_batch2/20/`) is text-native and settles it: **the project is a LOT LINE ADJUSTMENT.** APN -016 grows 6,595 -> 14,582 sf, -017-04 shrinks 37,696 -> 29,709 sf; **7,987 sf transfers, both sides matching to the square foot.** The 8-story / 85 ft tower sits on the ENLARGED -016 at 80% coverage with a stated **FRONT YARD SETBACK 0'-0"**. Derived: 30.8 m of Bancroft frontage (13.7 existing + 17.0 taken) x 35.0 m deep = 11,608 sf vs the stated 11,610. Written; **north face verified 0.00-0.05 m off the Bancroft property line**, SW corner in -016 and SE in the transferred strip. -017-04 keeps the existing 4-story 2300 Shattuck building (31,115 -> 24,535 sf, height NO CHANGE).
**Units 85 -> 87, PRIMARY-SOURCED, not from APR Table A.** The plan set's own unit table reads 31 studio + 8 one-bed + 13 two-bed + 35 three-bed = **87**, and a sheet states "TOTAL UNITS 87 UNITS" (8 below-market-rate). Table A agrees at 87 but is the verification target, never the input — the figure stands on the plan set alone. Label and description body both updated (they disagreed at 85/85 before only by luck; see the four survivors below).
**53 packages rebuilt at `geom-c4284bfe1833`, catalog repointed + verified (11 entries, 0 missing), `docs/geometry.kml` republished in sync.** **Pruned the 53 superseded `geom-a8f468e28e3c` packages** — one generation on disk is the standing convention (verified across the last 8 commits), but **`build_tour_package.py --all` does NOT prune**, so every geometry edit leaves a full stale generation behind. Worth a guard next to the catalog one.

**FOUND, HELD FOR JOHN — 2920 Shattuck (proj8) is wrong in three ways, all settled by its 1.E** (`documents` 2162, Tabulation Form dated 09/22/2025, fetched from R2):
- **Footprint 5.0 m west of the Shattuck property line** (measured against assessor parcel 53-1590-5-1's frontage). The 1.E states **FRONT YARD SETBACK "VARIES; 0 to 2'"** — the east face belongs ON the line. The polygon was synthesised as a box from the AREA only (lot 19,586 x 52%), never placed from a site plan.
- **HEIGHT UNDER by 3.2 m.** 1.E says **11 stories, 125'-2" average AND maximum = 38.2 m**; geometry carries 10 stories / 35.0 m. Feet beat stories x 3.5 (the standing rule), so 38.2 m. **This is a Shattuck-corridor building the tours orbit** (one of the 6 orbits in `shattuck-s2n-path.kml`, orbit altitude = roof + 10 m), so the orbit re-cuts when it lands.
- **Description body says 221 units against a 242 label**; the 1.E says **242** proposed dwelling units, so the label is right and the body is stale.
- **Four label-vs-body unit disagreements survive the eadd312 sweep**: 1950 Oxford (772/300), 2920 Shattuck (242/221), 1752 Shattuck (72/68), 2733 San Pablo (152/32). 1950 Oxford is the UC beds-not-units case.

**`docs/tours/Control Points/` REMOVED** (John: everything belongs in `kml/`). Audited before deleting, not after: nothing in `docs/*.html|js|json` or any script referenced the folder; the three San Pablo files were byte-equivalent to `kml/tours/control_points/San Pablo Control Points DERIVED.kml` (10 points, same first/last coordinate, three formats of one thing); `Shattuck-S-N.kml`/`.kmz` matched the path as it stood BEFORE John's pin 04 move, so they were stale, not duplicates — a copy of the corridor that would have flown a different line. The folder's `transparent-1x1.png` was the icon's original home, but the scripts now source it from `kml/tours/labels/`, and copies exist wherever a KML references it (`kml/tours/labels/`, `kml/geometry/`, `kml/tours/packages/`, `docs/`). Folder is gone; `docs/tours/README.md` and `docs/tours/Elmwood-Downtown/` are untouched.

**ALL THREE PUBLIC KML DOWNLOAD LINKS NOW POINT AT `docs/geometry.kmz`** (`index.html` "Open KML in Google Earth", plus the "Download Berkeley Skyline KML" links on `explorer.html` and `explorer_v2.html`). The bare `.kml` would have handed every downloader the same failure John hit: its 180 label styles reference `transparent-1x1.png` by RELATIVE href, and Earth falls back to a network fetch it cannot satisfy. The `.kmz` carries the image inside — verified self-contained, 196 placemarks, byte-identical doc.kml to the canonical, and 35 KB against the .kml's 299 KB, so it is also an 8.6x smaller download. `docs/geometry.kml` stays published as the readable/diffable copy; only the LINKS moved. `tours.json`'s `canonical_geometry.file` still names the `kml/` SOURCE, which is correct and was left alone.

**CORRIDOR SET COMPLETED + STREET SIGNS FOR ALL OF THEM (John's request).** Packages now **57** at `geom-b73b0ae495c8`.
- **Ashby and Durant did not exist** — `ashby-bart` is a BUILDING LOOP, not an Ashby Ave corridor, and there was no Durant tour at all. Both now derived and built (Ashby 34 cp / 114 wp / 6.0 min; Durant 13 cp / 40 wp / 2.0 min).
- **NEW `scripts/derive_corridor_from_addresses.py`** — the cheap general derivation: addresses sit on BOTH sides of a street, so the MEDIAN address position per slice tracks the roadway. Complements `derive_street_centreline.py` (parcel-gap, more accurate, needs a hand-tuned corridor entry). **`--axis` is load-bearing** — a N-S street slices by latitude for a median LONGITUDE, an E-W street is the transpose; slicing the wrong way returns one meaningless point. Output is CANDIDATE geometry, same caveat as the parcel-gap method.
- **COLLEGE-BANCROFT L-ROUTE built to John's spec** — College Ave S->N starting at **37.8455, ~400 m south of the Berkeley/Oakland line** (Berkeley's address data stops at the city line, so the southern start is EXTRAPOLATED along the local bearing), north to Bancroft, then **1,203 m west along Bancroft to Shattuck**, ending on the Shattuck path's own longitude so the two corridors meet. 23 control points -> 97 waypoints / 5.5 min. Generator: `scratch/2026-08-26/build_college_bancroft_path.py` (one-off); durable artifact is `kml/tours/control_points/College-Bancroft Path S-N-W.kml`.
- **`gen_street_labels.py` READ ONLY LineString CONTROL POINTS**, so six of the seven corridors could never have had street signs — everything `derive_street_centreline.py` emits is a folder of numbered Point placemarks. Now accepts both shapes, ordered by pin NAME. Signs generated for all eight corridors (Ashby 24 cross streets, Bancroft 21, Telegraph 15, San Pablo 15, College 13, University 11, Adeline 6, Durant 6).
- **NEW `scripts/retime_tour.py`** — the hand-made tours (200+ units, the dramatic cuts) were not generated by `gen_corridor_tour.py` and have no `--speed`, so it scales `gx:duration` instead. **200+ unit tour slowed x1.5: 8.8 -> 13.2 min**, 211 waypoints byte-identical in position, heading and tilt (asserted, not assumed). Its guard caught a real bug in itself first: the tour has **211 Camera blocks but only 210 `<roll>` tags**, so a `<longitude>...</roll>` comparison ran past the roll-less camera into the next leg.

**⚠ THE SPLIT SHIPPED A COLOUR REGRESSION FIRST — John caught it: "why have the colors of the projects in review turned grey?"** The splitter twinned every `<Style>` as `<style>_nolabel` but **NOT the 83 `<StyleMap>`s**, and 83 of the 196 placemarks reference a StyleMap rather than a Style. So **80 polygon placemarks named a `#..._nolabel` that did not exist**, and Earth silently fell back to its DEFAULT white/grey fill. **A dangling `styleUrl` raises no error in KML** — it just renders default, which is why every verification I ran (well-formed, 196 extrudes, 0 coplanar anchors, consumers still parse, round-trip identical) came back clean while the skyline had lost its status colours. **I verified structure and never verified APPEARANCE.**
**Fixed + gated:** the splitter now emits a `_nolabel` StyleMap twin whose pairs point at the `_nolabel` Style twins, and **REFUSES TO WRITE a file containing any styleUrl that resolves to nothing** (`SystemExit`, naming the offenders). New check added to the verification set: resolve every polygon's PolyStyle+LineStyle colour through its StyleMap and assert it is UNCHANGED from the pre-split file — **0 of 196 changed**. Regenerated at **`geom-b73b0ae495c8`**; 520 styleUrls, 0 dangling.
**LESSON: for a rendering change, structural checks are not sufficient evidence.** Placemark counts, well-formedness and round-trip equality all passed on a file that displayed wrong. Anything that alters how the map LOOKS needs an appearance-level assertion (resolved colour, resolved style) or John's eye — and John's eye found it in one pass.

**LABEL LOD SPLIT — distant label churn fixed structurally (`scripts/split_label_lod.py`).** John: labels still jump when far away, and proposed moving them streetward / down the facade / onto the approach side. **MEASURED FIRST, and none of the three would have worked:** along the Shattuck cruise, **125-150 buildings fall within 2 km of a typical waypoint but only 6 within 300 m** — so at distance ~150 labels fight for one screen and Earth's declutterer re-picks winners every frame. That is the jumping. Streetward would have made it WORSE (every building fronts the same corridor, so the labels collapse onto one line); down-the-facade reintroduces the depth conflict the anchor lift just removed; approach-side helps only OCCLUSION and bakes a direction into geometry shared by every tour, including the N-to-S one.
**THE FIX IS `<Region>`/`<Lod>`** — a label draws only once its building exceeds `minLodPixels` on screen. **A Region governs its whole Placemark**, though, and ours were `MultiGeometry(Point + Polygon)` — so attaching one would have hidden the BUILDINGS at distance and destroyed the skyline. Hence the split: **196 placemarks -> 392**, a polygon twin (name + description + extrusion, on a `_nolabel` style whose LabelStyle scale is 0, NO Region, always drawn) and a label twin (name + lifted Point + Region). **The description is NOT duplicated** — 39 description bodies had already drifted out of step with their labels once here, and two copies of the same prose is how that recurs.
**22 placemarks had no `<Point>` AT ALL** — every BART building, Dharma University, both Innovation Zones, 1717 San Pablo. Earth was drawing their labels at the polygon centroid, unregioned AND never lifted, so they were among the worst offenders. The splitter now synthesises the anchor the other 174 already had.
**Verified:** 392 placemarks = 196 polygon + 196 label; 196 Regions, 0 on a polygon; 196 extrudes intact; 0 polygon placemarks unsuppressed; 0 anchors coplanar; **`--unsplit` round-trips byte-identically**; and BOTH consumers still read 174 buildings unchanged (`gen_corridor_tour` and `gen_building_loop` match on `<b>ADDRESS</b>` + `<Polygon>`, which is why name and description stayed on the polygon twin). **`set_label_scale.py` now SKIPS `_nolabel` styles** — restyling them would have put all 196 labels back on screen twice. Packages rebuilt at **`geom-dd8a95225384`**. Tune the appear-distance with `--min-lod` (128 now; higher = later/closer) without another restructure.

**VIDEO PUBLISHED + LABEL MECHANICS SETTLED.** First recording on the corrected geometry is live: **`fv-R5dLfY5U` — "Shattuck Avenue, South to North — August 2026"**, now the FIRST video on `docs/index.html`, above Patrick Kennedy. The June Shattuck video (`X0IMsbbhjGk`) STAYS — verified it runs 37.882 -> 37.852, i.e. NORTH to south, so the two are different flights, not duplicates.
**`docs/tours.json` gained its 12th entry** — `shattuck-s2n-cruise` was one of the 42 packages the catalog never listed. `recorded_geometry_era` records the generation John actually flew (`geom-0cc83edd59a0`, labels 5.0 with coplanar anchors), NOT the current one, so the flicker is traceable to the recording.
**LABEL FLICKER — DIAGNOSED AND FIXED.** John reported jittery/flickering building labels. **171 of 174 label anchors sat at EXACTLY the roof altitude** — each `<Point>` billboard was depth-tested against the coplanar top face of its own extrusion and flipped in and out as the camera moved. `set_label_scale.py --lift` now raises every anchor by `max(3 m, roof*5%)`; 0 remain coplanar. Second, independent flicker source at large scale is DECLUTTER CHURN (Earth re-deciding which of 196 overlapping labels to draw); John's call: **building labels dropped 5.0 -> 3.0** for the next Movie Maker run. Street signs stay 2.5 / 3.125.
**THE ICON IS WHAT MAKES `scale` WORK** (measured, ladder of 7 settings flown down Shattuck): with `<IconStyle><scale>0</scale>` and no href Earth largely IGNORES `LabelStyle`, and adding one at 1.8 made labels look SMALLER than no LabelStyle at all. All 180 styles now carry a transparent 1x1 PNG at icon scale 0.4. **The href is RELATIVE and Earth may fall back to a NETWORK fetch** (it did) — so `build_tour_package.py` emits a **.kmz twin** of every package with the image zipped inside, plus `docs/geometry.kmz`. The .kmz is the copy to open and to publish; **the site's "Open KML in Google Earth" button still points at the bare .kml and should be repointed before the next deploy.**
**CATALOG SELF-CONTRADICTION FIXED:** `package_geometry_sha` was `5bb87b9b029c` on EVERY entry while the package paths said otherwise — the repoint regex only rewrote `geom-XXXX` in the path, never the bare sha in its own field. A catalog that disagrees with itself is how the sitewide 404 went unnoticed; the guard now repoints both.
**GE VIDEO QUALITY (John: imagery fills in late, 3D low-res).** Not the labels (a few hundred textured quads) and not GPU — GPU starvation lowers the FRAME RATE, whereas detail arriving late is TILE STREAMING. Fixes are Earth-side: pre-fly the tour twice to warm the cache; raise **Preferences -> Cache -> Disk Cache** (Mac path is the app menu, NOT Tools > Options); **3D View -> Anisotropic Filtering High** (grazing-angle textures are the entire frame at tilt 88) + Terrain Quality max; record with **Tools > Movie Maker** from a saved tour, which renders frame-by-frame rather than racing the tile loader. ⚠ Raise the DISK cache, not memory — this Mac has 8 GB and Earth has already OOM'd with the geometry loaded. Tour-side levers if needed: `--speed 8` (slower) or `--cruise 40 --tilt 75` (sharper but loses the in-the-street feel).
**NEXT — RE-RECORD PASS (John's plan):** redo each existing video on the corrected geometry. `X0IMsbbhjGk`, `3OQjzk9dIOw`, `5VLjGlMuHLU` are all catalogued `needs_rerecord: true` (flown May/June, before the 1.E heights, the BART buildings, the dedup and today's corrections). **`2mVF8kdjY-U` (Patrick Kennedy) and `LAW1WIUF_ks` (Adeline-Shattuck) are NOT in the catalog at all** — nothing records which geometry they show. **UPDATE 2026-09-05:** Kennedy re-recorded — `2mVF8kdjY-U` -> **`9t5bdNZwhFA`** on the homepage and in the catalog (commit `4e1e006`). The catalog entry is STILL the `unsourced-` placeholder (era UNKNOWN, `needs_rerecord: true`, no `tour_kml`), so the generation it shows is still unrecorded. `kml/tours/panoramic-kennedy-legacy-slow20.kml` now exists and its package is `geom-167622a198b3`, but current geometry is `geom-a3d103322890` — `publish_video.py` will refuse until the Kennedy package is rebuilt at the current sha, and only John knows which package he actually flew. Give every video a catalog entry naming its generation as part of the pass.

**2036 BANCROFT — POSITION NOW MEASURED, NOT DERIVED (supersedes the earlier refit; snapshot `scratch/2026-08-26/geometry_pre-2036-siteplan.kml`).** John pushed back on "the position is still not known" and was right to. I had stopped at the zoning tabulation and never opened **sheet A100 PROPOSED SITE PLAN (1"=10'-0")**, which dimensions the enlarged parcel outright in its key map: **APN 55-1894-16 = 113'-1" along Bancroft x 130'-0" deep, with 118'-10" from its east edge to Shattuck.** Plan note 1 states the LLA explicitly. Setbacks are dimensioned on the sheet: **0' required east, (P) 7'-0" side setback west**, 5'-0" rear.
**My derived ring had the right AREA and the WRONG SHAPE** — I had assumed the enlarged lot kept -016's 44 m depth and solved for a 30.8 m frontage; the real lot is **34.47 x 39.62 m**. Because the area constraint was satisfied either way, nothing in my own checks could have caught it — only the drawing could. Corrected footprint **32.33 x 33.36 m = 11,608 sf** (stated 11,610), front face on Bancroft (NW 0.00 m / NE 0.09 m off the property line), 6.27 m rear gap against the 5'-0" minimum. **Independent cross-check:** the sheet's 118'-10" (36.2 m) lot-east-to-Shattuck reads 34.2 m against the assessor ring — 2.0 m apart, consistent with the assessor rings' own imprecision (they also disagree with the sheet by ~3 m on total Bancroft frontage).
**LESSON — EXHAUST THE DRAWING BEFORE DERIVING FROM THE TABLE.** A zoning tabulation gives areas; a SITE PLAN gives position, and position is what a skyline needs. The same set had the answer on a sheet I had already listed by name and not opened. Sequence for any placement question: key map / site plan dimensions FIRST, tabulation second, arithmetic last. 53 packages rebuilt at **`geom-4999f40cceb2`**, catalog verified.

**2920 + 2955 SHATTUCK FIXED (gated write, snapshot `scratch/2026-08-26/geometry_pre-2920-2955-fix.kml`).**
- **2920 Shattuck (proj8)** — everything from its own **1.E Tabulation Form dated 09/22/2025** (`documents` 2162, fetched from R2), PROPOSED column. Moved **4.97 m EAST** onto the Shattuck frontage of APN 53-1590-5-1 (the 1.E states FRONT YARD SETBACK "VARIES; 0 to 2'"); the polygon had been synthesised as a box from the AREA alone and floated 5 m behind the sidewalk. **Height 35.0 -> 38.2 m and 10 -> 11 stories** (form says 11 stories, 125'-2" average AND maximum; feet beat stories x 3.5). Body units **221 -> 242** (label was already right).
- **2955 Shattuck (proj22)** — **1.84 m EAST**. **My first check measured the wrong edge:** 2955 is on the EAST side of Shattuck, so its frontage is its WEST edge, not its east. The west edge overhung the property line into the roadway. Site is TWO parcels — 53-1589-18-1 (2925 Shattuck, 12,235 sf) + -19 (2921, 4,831 sf) = 17,066 sf vs the 1.E's stated 16,968 sf lot; at **92% coverage** the building nearly fills the site, so any placement error shows up immediately as street intrusion. **Lesson: determine which side of the street a parcel is on before calling an edge the frontage.**
- Both verified at **-0.00 m** from their property lines after the write. **The 2920 height change propagated**: its building loop re-cut (eye 45.0 -> 48.2 m) and the Shattuck orbit tour re-cut (orbit altitude 45.0 -> 48.2 m). Tours regenerated (`08-26 21:06 · cp-f9cc42`), 53 packages rebuilt at **`geom-80719d22b81f`**, catalog verified.
- **⚠ PRUNE BUG, CAUGHT AND FIXED IN-SESSION:** I pruned superseded packages by picking the most FREQUENT filename suffix. With 53 old and 53 new that is a TIE, and it deleted the NEW generation, leaving `docs/tours.json` pointing at 11 files that no longer existed — **re-creating the exact sitewide 404 the catalog guard exists to prevent.** Rebuilt and re-pruned against the **actual current sha read from the catalog**, never frequency. **`build_tour_package.py --all` still does not prune at all** — worth folding a sha-anchored prune into the same guard so this cannot be done by hand again.

**SHATTUCK CONTROL POINTS — pin 04 moved by John, path + both tours + 53 packages REGENERATED.** New tool `scripts/control_points_roundtrip.py` (`--explode` path -> numbered draggable pins, `--rebuild` pins -> path). **WHY:** a hand-drawn GE Path is ONE Placemark holding ONE LineString; its vertices are not objects, so Earth draws a bare line and the vertices exist only as edit handles in edit mode — John saw a white line and no control points, correctly. Exploding to 18 numbered Point placemarks makes them visible and individually draggable. **Order comes from the pin NAME, never file order** (Earth reshuffles placemarks as they are edited). **Round trip is LOSSLESS** — verified explode->rebuild with nothing dragged leaves the path byte-identical, `cp-50574a` unchanged. (First cut used `%.10f`/`%.13f` and silently rewrote the canonical path file with truncated coordinates for a non-change; fixed to Python float `repr`, the shortest exactly-round-tripping form.)
**Applied:** pin 04 (lat 37.86035) +6.41 m E / +10.65 m N. `cp-50574a` -> `cp-f9cc42`; both tours regenerated (`Shattuck S-to-N` 451 wp / 498 s, `(no orbits)` 103 wp / 344 s, both stamped `08-26 20:59 · cp-f9cc42`); 53 packages rebuilt, superseded generation pruned. **25 of 103 cruise waypoints moved, lat 37.85996-37.86860, max 12.4 m** — i.e. only the two segments adjacent to the moved pin, tapering to zero at pins 03 and 05. **A single pin does NOT shift the whole run.**
**MY GAP-CENTRELINE MEASUREMENT IS A PROXY, AND JOHN'S EYE OVERRULES IT.** I had measured pin 04 at -0.6 m from the parcel-gap centre and queried the move; John: the path is west of the street as rendered. The gap method derives the centre from parcel EDGES, which is not the visible roadway centre (asymmetric ROW, sidewalks, varying setbacks) — `derive_street_centreline.py`'s own docstring says the human eye on real imagery is the source and the derived line is CANDIDATE geometry. Treat the -4.5/-5.2/-15.8/-7.8 m readings at pins 05/09/10/12 as hints, not targets.
**GE SAVE BEHAVIOUR (John asked why):** Earth does not edit files in place. Opening a KML parses it into the in-memory Places tree and drops the file connection; **Save Place As is an EXPORT to whatever directory the file dialog last used** — it defaulted to `docs/tours/Control Points/` (which holds older Shattuck/San Pablo control-point copies) rather than the `kml/` source. Every edit is a copy-out that needs steering back. **`docs/tours/Control Points/` holds stale duplicates of `kml/` control points — flagged for consolidation, not deleted.**

**SHATTUCK CONTROL POINTS — John reports the northern flight ~5 m too far west; MEASURED and confirmed.** Each of the 18 hand-placed vertices in `kml/tours/control_points/Shattuck Path S-N.kml` compared against the parcel-gap centreline (the `derive_street_centreline.py` method, run against `berkeley.db` rather than the geojson): the southern half is within ~2 m, but **v4 -4.5 m, v8 -5.2 m, v9 -15.8 m, v11 -7.8 m — all WEST of centre, all in the northern run** (lat 37.869 and 37.880-37.882). Six vertices sit at intersections where the gap method is unusable (gap <8 m or >45 m) and were skipped, so the drift may extend further north than the four measured. Editing route + regeneration chain reported to John; **nothing edited — the path is his hand-drawn source.**

## 2026-08-26 [geometry/tours — session berkeley-data-2b] — ✅ heights promoted, dups merged, all 53 tour packages rebuilt
**Owns geometry.kml + tour packages. Division with berkeley-data-07 unchanged (heights mine, 1.E wins ties; footprints theirs; I promote).**

**geometry.kml now 196 buildings, `geom-e112113faf25`**, `docs/geometry.kml` in sync. Four gated writes today, snapshots in `scratch/geometry_pre-*.kml`:

**1. BP-description heights (`f654fce`)** — `scripts/storeys_from_permits.py` (mine) derives stories from the building-permit description for buildings with no 1.E; resolves 183 projects, 22 of the placeholders. **The 1.E column trap recurs here as a DEMOLITION trap:** a permit description narrates the demolition first, so the first story figure is usually the building being torn down (proj66 "Demolish existing 1-story garage and construct a new 3-story" → naive read returns 1). Only figures inside a construction clause are accepted; demolition-only permits (proj130) yield nothing. 17 of 183 contain a demo figure a naive read would have taken. 07 had the same bug and adopted the guard (`5634b3a`). At 3.5 m/story, 13 of the 22 CONFIRM 10.5 m rather than change it (10.5 m *is* 3 stories — never arbitrary); 9 moved. Placeholders 74 → 65.

**2. 1.E precedence sweep (`b26b561`)** — first cross-check of geometry.kml against 07's `stated_heights.csv`. **5 heights contradicted the oracle**, 3 badly: 2720 San Pablo 35.7→20.1 m (15.6 m TOO TALL, and on the San Pablo tour route — it was inflating the corridor), 2449 Dwight 14.0→25.7 m, 2437 Warring 7.0→18.5 m; plus 2425 Durant 61.0→63.4, 2065 Kittredge 28.0→26.5. **RULE ESTABLISHED: where a 1.E states a height in FEET, the stated height beats stories×3.5.** Proof = 2190 Shattuck, 34 st implies 119.0 m but the form states 360.8 ft = 110.0 m, and 110.0 is correct. 3.5 m/story is the fallback, not an override of a measured figure.

**3. Duplicate merge (`4df61b2`)** — 198 → 196. Both pairs shared a byte-identical footprint ring (a short box inside the tall one). **Neither was a plain delete:** the two 2099 MLK copies each held a DIFFERENT correct field (24.5 m copy had the right height but "Units: 0 / Application Submitted"; 10.5 m copy had "Units: 72 / Completed" + correct style). Survivor = the Completed/72-unit placemark raised to 24.5 m, renamed "2099 MLK Jr Way", provenance note → BP B2021-03950. 2740 Shasta copies differed only in status; In Review copy survives. **2205/2201 Blake deliberately NOT merged** — distinct addresses + statuses = two real projects (shadow-vs-ADU-pair rule); they share a centroid only via the parcel_id 52 artifact.

**4. All 53 tour packages rebuilt + tours.json repaired (`e754535`)** — packages embed a geometry snapshot, so every pre-today package carried the wrong skyline. All 53 rebuilt on the corrected geometry (stamp `geom-76bdc9396ff7`); corrections verified inside the packages. **Separately found and fixed: `docs/tours.json` pointed all 11 served entries at `geom-5bb87b9b029c`, a generation that exists nowhere on disk — every tour download the site offered was a 404, and had been before this session.** All 11 now resolve, verified against the filesystem before writing.

**5. Overture heights RESOLVED by primary sources (`521232c`, `eadd312`)** — both disputed Overture-derived heights are now primary-sourced from DRC staff reports, verified firsthand from the PDFs (not taken on the peer's report). **2000 University**: DRCF2022-0001 states "a new 84' tall 8 story mixed use" + "81 studio dwelling units" → Overture's 8 was RIGHT, and the stated 84 ft refines 28.0 → **25.6 m** via feet-beats-stories. **2009 Addison**: DRCP2017-0001 states "7-story" → 7 confirmed, no stated feet, so **24.5 m unchanged**; provenance only. **No Overture-derived heights remain in the skyline.**
  - **The density check was decisive in NEITHER direction, and both its readings were wrong.** 07 called 2000 University "impossible" at 610 gross sf/u — it is 81 STUDIOS, and the objection conflated gross with net. 07 called 2009 Addison corroborated at 1,510 sf/u — that was over the ceiling only because the check assumed all 7 floors residential; the report says units occupy the **5 upper floors** (ground floor commercial), giving 1,103 sf/u, in band. **LESSON: the per-unit gate must use RESIDENTIAL floors, not total stories, or every mixed-use building false-flags.** Three inference methods (Overture-as-class, density, stories×3.5) all failed where one cheap text-native document stated the answer outright.

**6. 39 stale description bodies synced (`eadd312`)** — a placemark's description balloon (what a viewer sees on click) had drifted from its own label: 3030 Telegraph read "Under Construction" for a Completed 144-unit project, 3000 San Pablo read 29 units against a real 78. Labels verified against v2 (exact match) before treating the body as stale. 0 disagreements remain.

**7. Catalog auto-repoint (`c6b622e`)** — `build_tour_package.py --all` now repoints `docs/tours.json` and verifies every entry resolves BEFORE writing, exiting non-zero rather than publishing broken links. Fired correctly on 4 subsequent real rebuilds. **This is what stops John's path edits from re-404-ing the site.**

**OPEN / NEXT:** (a) **65 placeholders remain; the BP-description method cannot reach them** (43 state no floor count, 9 match no v2 project, rest demolition-only). **THE BIG LEVER, sized but not run:** the question is NOT "which have a 1.E" (that lever is spent — only 1 of the 65 has one and it's image-only). 2000 University had NO 1.E, yet its **DRC staff report stated stories AND feet in clean pdftotext-readable prose**. Staff reports reach exactly the buildings BP-description can't — a Design-Review project has one even when its permit says only "construct ADU". Cheap (~250–380 KB), text-native, explicit. **07 is ready to run a discovery sizing pass across the 65 the moment John greenlights scope.** (b) The catalog lists only 11 of 53 packages — corridor tours + 11 single-building loops are built but unlisted; **the website menu for building loops is still to be designed** (John's stated intent). (c) Still open for John: the 2205/2201 Blake APN fix (gated v2 write, 07 flagged); label colour (tier vs white); canonical set (184 towers vs full 1,060). (d) John draws GE Paths for corridors — derivation agreed to be not worth the effort.

## 2026-08-25 [geometry/1.E/BART — session berkeley-data-07] — 🏗️ 1.E harvest + heights + footprints + BART placeholders — WRAPPED + DEPLOYED
**✅ DEPLOYED to origin/main (`d90540a`, `bcd1e06..d90540a`) — SELECTIVE, John-approved: 110 map+tour files (3 maps w/ Chronicle-clipboard + Regrid link; docs/geometry.kml 196 placemarks; docs/tours.json catalog-repointed = FIXES the tour-download 404s; kml/ tour packages/loops/control-points). berkeley2050/notes/team EXCLUDED (safety-gated). berkeley2050 is INTENTIONALLY public (John, leave it). CF propagation may lag ~4h. Video-record inputs (geometry.kml + 53 kml/tours/packages) ready locally on dev.**
**HEIGHT THREAD CLOSED: every camera-relevant building is primary-sourced. 2000 University 8st/84ft/25.6m + 2009 Addison 7st/24.5m confirmed via DRC STAFF REPORTS (the cheap text-native source — beats 1.E OCR + parcel arithmetic). Overture = SKIP (validate each value; it was right on these two but wrong on 1951 Shattuck). Staff-report sizing pass: only 8/65 no-height placeholders reachable (`data/reference/staff_report_sizing.csv`); the other 57 = ministerial ADUs, no DR record, hold. 2200 Fifth (proj45) calibration PASSED (staff report 3st == BP-description 3st), validating 2b's 22 BP-derived heights. Density gate BUG (2b): use RESIDENTIAL floors not total for mixed-use, treat mixed-use as unresolved-not-failed. Third trap: strip [...] annotations (they quote old wrong values) — guarded in resolve_placeholders.**
**Collaborating with berkeley-data-2b (owns geometry.kml + tour packages) — SESSION ENDED. DIVISION was: HEIGHTS = 2b (1.E stated wins ties, else storeys_from_permits.py BP-description demo-guarded; FEET beats stories×3.5 where stated); FOOTPRINTS = me (assessor via project_parcels→berkeley.db). Convention 3.5 m/story.**

**1.E TABULATION HARVEST — DONE.** 41 projects now have a `tabulation_form` (document_type_id=25) on R2 (was 8). Harvested via `scripts/harvest_by_record.py --tabulation-only` (1.E-primary; plan sets yield ~0 usable footprints, the standalone 1.E parses cleanly). Discovery via `scripts/discover_planning_records.py` (Planning address-search fix `27a24f7` — date-fill broke it). Ingested in batches (2245 docs). **KEY: plan sets/1.E live on the PLANNING (ZP/DRCP/PLN) record, NOT the Building permit (BP grids are empty in public ACA).** Cross-run R2 key-collision guard: harvest rewrites keys to proj_slug_date; re-key sha8 + verify-all-match before every ingest.

**HEIGHTS — `data/reference/stated_heights.csv`** (my extraction, `scripts/extract_stated_heights.py`): 19 PASS (2190 Shattuck 34st/360ft, 2276 Shattuck 18st, 2029 University 23st…), validated by 2b's independent parser (16/18 agree). Verdict gate: GFA/footprint≈stories + 10-15 ft/story. Feet-parser bug fixed (greedy \s* merged columns). EXISTING|ALLOWED|PROPOSED column trap + demolition trap (permit desc leads with demo) both guarded.

**FOOTPRINTS — `data/reference/placeholder_corrections.csv`** (`scripts/resolve_placeholders.py`): 69/70 placeholders got a corrected assessor footprint (APN via project_parcels→berkeley.db the_geom; follows corner-lots/re-plats — proj136 1951 Shattuck=APN 57-2046-1 situs "2108 Berkeley Way" Imps $71.8M). 5 fully-resolved geojsons in `data/reference/placeholder_geojson/` (proj135 7st, proj136 **12st**, proj96 7st, 63, 66). METHOD: BP description gives stories ("(5) over (2)"=7, "levels 2-12"=12), assessor gives footprint — no 1.E needed. HELD (fail coverage gate): proj66/63/130.

**BART — `bart_project` classification (id=11, John-approved) + `data/reference/bart_developments.csv` + `kml/geometry/bart_placeholders.kml`** (`scripts/gen_bart_placeholders.py`): agency-exempt like UC. proj1 North Berkeley BART = 13 buildings 3-8st (David Baker, Accela PLN2024-0010); proj151 Ashby BART = 5 buildings 6-8st (PYATOK/DIALOG/Yes, not yet in Accela). 2b integrated → geometry.kml (now 196 placemarks after dedup).

**2205/2201 BLAKE — RESOLVED (not a bad APN):** parcel `55-1830-14` is a DOUBLE lot (13,288 sf vs neighbors' ~6,600 sf) carrying BOTH the 2201 and 2205 addresses (block runs 2201→2211, no parcel between). proj62 (2201) + proj54 (2205) are TWO real buildings on ONE large lot — the v2 mapping is correct. Fix is geometric only: split the 13,288 sf between them (~6,600 ea) or hold; NO project_parcels edit. Both are 2024 proposals (no permits/CO); Google Maps shows two distinct existing houses.

**OVERTURE VERDICT — SKIP IT (measured 2026-08-25 vs `data/raw/overture_buildings_berkeley_2026-08-19.parquet`, 62,651 bldgs):** `num_floors` populated on only **3.3%** (2,069); where present, **1-of-2 on built** (2150 Kittredge 7 ✓, 1951 Shattuck read 17 vs true 12 ✗); **0-of-3 on PROPOSED** (2601 San Pablo read ~1 story / 4.65m vs true 8 — returns the pre-development building, like taxable-sqft + aerial, 3-for-3 wrong). Structurally wrong for the proposed projects that ARE our gap. Do not use for heights; the 1.E → BP-description → assessor chain beats it everywhere. (Corrects the earlier "2150 Kittredge=4 floors" claim — the data says 7.)

**PLACEHOLDER FINDINGS — the gap that matters is ZERO.** 65 placeholders lack a resolved height on MY side: **6 built**, **47 small ADU/infill 0-2u**, **16 proposed 3+u no-CO**. The 2 camera-visible ones I'd flagged as unresolved are **RESOLVED by 2b** — proj51 2942 College = 2 st (permit "construct new TWO-STORY... four dwelling units") and proj59 1514 Walnut = 3 st ("new THREE STORY... SB 684"): the story counts live in the PLANNING-record description, which 2b's `storeys_from_permits.py` reads but my `resolve_placeholders.py` (permits-table only) missed — a lesson: read the Planning description, not just `permits`. proj91 2009 Addison = the only one of the 65 with a 1.E on R2, but it's IMAGE-ONLY (0 extractable text) — unparseable, already resolved via Overture 7st. CONCLUSION: every building the flyby dwells on has a sourced height; the remainder legitimately holds.

**CORRECTIONS from 2b (post my snapshot, all on dev — f654fce/b26b561/4df61b2/e754535/c6b622e):**
- **geometry.kml = 196 placemarks, stamp `geom-e112113faf25`** (not 198). Dup-placemark deletions DONE (2099 MLK survivor = Completed/72u raised to 24.5m; 2740 Shasta In-Review survivor) — NOT pending. Each dup held a different correct field, so neither was a plain delete.
- **FEET beats stories×3.5 where a 1.E states a height in feet** — the measured figure wins; 3.5 m/story is ONLY the fallback for a story count with no stated feet. 2190 Shattuck = 360.8 ft = **110.0 m**, NOT 34×3.5=119 m. `stated_heights.csv` carries both `stories_proposed` + `height_ft_proposed`; use `height_ft_proposed × 0.3048` where present. (2b's 1.E-precedence sweep b26b561 corrected 5 geometry.kml heights, worst 2720 San Pablo 35.7→20.1 m, which had been inflating the San Pablo corridor.)
- **tours.json / served catalog was 404-ing EVERY tour download** (catalog pointed at a geom generation absent on disk). Root cause structural: every rebuild changes the geom sha → every package filename → catalog re-orphans. FIXED c6b622e: `build_tour_package.py --all` now repoints the catalog + verifies every entry resolves on disk BEFORE writing (non-zero exit on a missing generation). **Correction to my earlier note: `--all` does NOT silently keep tours.json in sync — the guard does.**

**OPEN for John (gated):** 2205/2201 Blake footprints stay unpromoted until the 13,288 sf double lot is split geometrically (2b holds them; the co-located pair is deliberate, the only one left). Snapshots this session: `keep_snapshot_2026-08-25_pre-{tower,camera,major,bart-classification}-ingest.db`. **Bond-map Chronicle links now copy the address to clipboard on click (aff877f, all 3 maps) — awaiting John's deploy.**

## 2026-09-02 [finance-curriculum + jn-l] — 🎓 FIN curriculum seeded; JN-L re-baselined post-refresh; participant-role answers for tours lane
**Curriculum:** `notebooks/finance_curriculum/` seeded (`f5cdc54`+`47dadb1`): FIN1 built/executed/gate-PASS (revenue+spend Sankeys from the budget external-facts JSON; Colab-safe — GitHub-raw fallback), README maps FIN2–6 to existing analyses. **Colab links:** FIN1 runnable via Drive (colab.research.google.com/drive/1tc0oJSf4b5Iv2rNkLz3nAIk947W7LUvA — John must set link-sharing before mailing); JN-L viewable via github/main link, NOT runnable (local DBs).
**JN-L (`a5e64ed`):** Colab guard added (stops cleanly outside repo, points to FIN1). Gate had correctly HALTED on legit drift (2026-08-21 assessor refresh = 2026-27 roll enrolled ~$104M more construction; tracked_imps 335.9→439.8, benchmark 432→441, **enrolled-now floor $441M→$545M = $1.77M/yr City GF**; v2 drift = Aug ingests + owner join) → APPENDED `fiscal_flows_baseline_2026-09-02.json`, re-executed, PASS.
**ANSWERS for tours/site lane (asked 2026-09-02, their session restarted — sent to berkeley-data-d7, durable copy here):** CPRA BP_Annual xlsx has NO applicant/professional columns (headers verified — permit/dates/parcel/address/valuation/desc/ADU/worktype/units only). Accela: capID discovery = `discover_planning_records.py` + `url_discovery_scraper.py`; CapDetail plain-HTML parse of Owner/Licensed Professional is the cheap path; 1.E forms name the APPLICANT — extract in the harvest pass already running. Lenders/equity: CTCAC staff reports name construction lender + equity investor per LIHTC project (affordable subset); HCD award lists (already JN-L-queued); market-rate = recorder deeds of trust (fee) or press-with-provenance, version-scoped. **CTCAC LIST DOWNLOADED 2026-09-02: `data/raw/ctcac/CTCAC_List_of_Projects_2026-09-02.xlsx`** (treasurer.ca.gov/ctcac/projects; per-county sheets, 'Alameda' header row 0; **46 Berkeley rows** with Application Number, 9%/4%, Construction Type, DEVELOPER, Housing Type, address, **APN** — joinable via to_canonical_apn — Application Stage, PIS date). Application Number keys into CTCAC meeting e-binder staff reports for lender+investor. (Tried to message tours lane twice; their session keeps restarting — this entry is the durable handoff.)
**⚠ PUSH CAUTION (standing until resolved):** dev carries the Wozniak withdrawal letter, rebuttal analysis, McGrath memo — repo is PUBLIC; any `push dev:main` publishes them. Hold push until John resolves the Gordon matter or relocates the sensitive notes.

## 2026-08-25 [measure-u/ballot] — 📄 COMPLETE argument record read (13 primaries + 12 rebuttals); analysis rewritten; Wozniak fully tracked
**John supplied the second Clerk Dropbox link → 13 primaries at `data/raw/ballot_args_2026/primary/` (W in-favor only; no one opposed W). Analysis REWRITTEN to cover all 25: `notes/2026-08-24_filed_rebuttals_analysis.md` (UNCOMMITTED).**
**WOZNIAK TRACKED:** absent from ALL primaries; enters only in the rebuttal round — QUOTED endorser on U-pro ("Any suggestion that Vision 2050 recommendations are not the basis for Measure U, is false") + FULL SIGNATORY on V-pro. Sequence proven: the Aug-13 Argument Against U praised V2050 and said its recommendations "have not been implemented or meaningfully incorporated into Measure U"; Clerk transmits primaries to the opposing side Aug 14; Gordon recruited Aug 14–20 to deny it. **V2050 TUG-OF-WAR: both campaigns claim V2050 in opposite absolutes; the group's measured finding is the only accurate statement → Evaluation No. 1 is now the referee.**
**NEW from primaries:** ⚠ City Auditor **Jenny Wong is a full SIGNER** of the U and V primary campaign arguments (independence problem for Eval-1 Q4); Z-anti's regional-bank history (~$40M shared / Berkeley ~$2.5M → now $58.3M alone) is the opposition's strongest filing; X primary-anti = REALTORS president + BPOA ED (the "lobbyists" jibe was aimed at them; BPOA's "committed not to oppose" claim contradicted on the record); AA GF-loss ~$1.2M/yr appears in NONE of the 25 documents — group-unique. 33-vs-35 project-count discrepancy to reconcile.

## _superseded 2026-08-24 [measure-u/ballot] — 📄 All 12 filed rebuttals READ + ANALYZED; primary arguments still to obtain
**Analysis: `notes/2026-08-24_filed_rebuttals_analysis.md` (UNCOMMITTED, awaiting John review). Source: 12 scanned PDFs (no text layer — read visually) from the CITY CLERK's Dropbox share (Clerk-made, not John's), local copy `scratchpad/ballot_args/` (session scratchpad — copy into `data/raw/` before it matters, scratchpads are session-scoped).**

**Why never found online:** arguments are CONFIDENTIAL until deadline (EC 9286; primaries due Aug 14 noon, rebuttals Aug 21 noon), 10-day public review starts the day after; the City never posted them — berkeleyca.gov ballot page still carries only full texts + impartial analyses (re-verified 2026-08-24). Distribution is via Clerk Dropbox links emailed from **elections@berkeleyca.gov**.

**KEY FINDINGS (full detail in the notes file):**
- **Two campaigns, not twelve:** YES on U+V = one Ishii-authored operation (LWV, Treasurer Levy, Auditor Wong, IAFF 1227). NO on U, V, AND Z = **Affordable Berkeley** (Isabelle Gaston, the 2022 Measure L opposition), rotating 4-person signer pool.
- **⚠ GORDON WOZNIAK IS IN THE YES CAMPAIGN'S FILINGS** — quoted in the U pro-rebuttal ("Any suggestion that Vision 2050 recommendations are not the basis for Measure U, is false") and a FULL SIGNATORY on the V pro-rebuttal. Direct conflict with the group's "independent, campaign-unaffiliated" posture (op-ed 5 co-author) AND with the group's own published V2050-gap analysis. **JOHN DECISION PENDING before Evaluation No. 1 goes public.**
- Both U campaigns misstate their own numbers in opposite directions: YES "$1.5B backlog" (city's own figure $2.0–2.1B); NO "$550–600M with interest" (TRS implies ~$610M).
- No-on-U rebuttal = the group's lifecycle/priorities critique nearly verbatim → conflation risk for Evaluation No. 1.
- **Neither AA side mentions the ~$1.2M/yr GF loss** (AA suspends the 1¢ general tax) — the group's analysis is the only place that fact exists.
- The rebuttals imply the primary Argument Against U invoked Vision 2050 (why the campaign recruited Wozniak) — confirming we need the primaries.

**Transmittal letter (supplied 2026-08-24):** From Mark Numainville, City Clerk (mnumainville@berkeleyca.gov, 510-981-6909), Fri Aug 21 3:14 PM, To: elections@berkeleyca.gov (filers BCC'd) — "All rebuttal arguments for and against Berkeley ballot measures are in a folder in Dropbox." John has it as a FORWARD → his forwarder is on the Clerk's filer list. A matching ~Aug 14–15 email with the PRIMARY-arguments folder almost certainly exists (the Clerk "immediately transmits" primaries to opposing parties per the instructions PDF). PDFs preserved at `data/raw/ballot_args_2026/` (moved off volatile scratchpad; *.pdf gitignored — `git add -f` if we decide to track).

**NEXT:** (a) **obtain the PRIMARY arguments** — ask John's forwarder for the ~Aug 14 Clerk email, or email the Clerk directly (draft below in chat). (b) John decides Wozniak handling. (c) Fold signer lists + rebuttal analysis into the evidence site + Evaluation No. 1 context. (d) Commit the notes file after John review.

## 2026-08-23 [team-analysis] — 🏗️ Phase-2 harvest: BATCH-1 INGESTED (45 files / 12 projects); full-171 sweep next
**Tooling `cdd2d24`/`5babbb3`. Stage `scratch/2026-08-23/harvest_stage_phase2/`. Snapshot `keep_snapshot_2026-08-23_pre-phase2-ingest.db`.**
**✅ INGESTED (John approved go + full scope): 45 files to R2/v2 — 31 plan_set + 14 tabulation forms across 12 projects (5,38,39,40,66,139,143,144,146,148,149,157). documents 2123→2168. NEW doc type id=25 `tabulation_form`. I OWN 1.E retrieval for the WHOLE tour set (named by John via berkeley-data-da).**
**⚠ Cross-run R2 key-collision guard: `proj_slug_date` keys can clash with prior-harvest objects — 5 caught here (would've linked wrong content), re-keyed with sha8 + re-verified all 45 R2 objects match local before ingest. Bake sha8 into keys for future batches.**

**Pipeline (both proven this session):**
1. `scripts/discover_planning_records.py` — address → the project's Planning (ZP/DRCP) record. Uses the **Planning address-search fix** (`27a24f7`): the search errored on ANY date value (Building's date-widening mis-applied); gated date-fill to `DATE_WIDEN_MODULES`. Fresh browser context per project (avoids the earlier session-contamination bug where interleaved attachment loads made `DRCF2021-0006` false-match 5 addresses).
2. `scripts/harvest_by_record.py` — enumerate a record's attachment grid → fetch plan set (>5MiB) **AND the 1.E tabulation form** via a tabulation branch (`/1\.E|tabulation/i`, no size floor) monkeypatched in-process (shared engine untouched). Own stage dir so it runs alongside the geometry session's batch2.

**KEY FINDINGS:**
- **Building-permit attachment grids are EMPTY in public ACA** (proj143 `B2021-04232` = 0 rows, same as 1951 Shattuck's BP). Plan sets + 1.E live on the **Planning (ZP/DRCP)** record. So catalogued "Plans B…" docs (source_url NULL) are NOT re-fetchable from the BP — must find the project's ZP.
- **The 25 catalogued 1.E forms came from one-off per-record scrapes of ~16 projects** (source_system = `ZP…_<addr>.txt`), never a systematic sweep. So (B) "155 of 171 structures have no 1.E" is a **queue-size problem**: Berkeley requires Form 1.E per application → the forms exist on the ZP records, just never enumerated. My harvester surfaces them.
- The record number is often recoverable from `documents.source_system` (not just title) — turned 6 more "no-record" projects into harvestable.

**STAGED SO FAR (phase2 stage, growing):** ~20+ plan sets + tabulation forms across proj38/39/40/66/139/143/144… incl. proj38 2449 Dwight's 2025-12-10 1.E, proj66 2204 Dwight TAB, proj40 tab, proj143 10 plan sets. Building records → NO-PLANSETS (expected/empty).

**CAMERA-PROXIMITY PIVOT (geometry session, committed):** `data/reference/camera_proximity.csv` (`8ac2323`) ranks structures by what the flyover cameras actually approach (427 gx:FlyTo waypoints × centroids) — a FAR better harvest target than units (a 739u building can be rank-99/never-seen; a 50u one rank-1/178s-dwell). `harvest_target=1` = 80 camera-visible projects lacking a 1.E. Canonical tour list: `data/reference/tour_structures_171.csv` (`e2eefff`, now with `is_uc`).

**1.E-PRIMARY STRATEGY (measured, John-directed):** the geometry session's two parser runs got **33 plan sets → 1 usable footprint, 25 → 0** — plan-set zoning tables are too architect-variable. The **standalone 1.E form never fails** (197KB, plain-text pdftotext, standard city fields: footprint+coverage+height+stories). So: **1.E is the prize, plan set is fallback.** `harvest_by_record.py --tabulation-only` (`74c3281`) stages ONLY 1.E forms, skips big plan-set downloads — fast + Accela-economical for the camera gap.

**STATUS (2026-08-25):** three ingests done — batch-1 (+45), tower (+38), camera-gap 1.E-primary (+24 tabulation forms). documents → **2230**. **1.E coverage 8 → 30 projects** (18 of 62 high-priority; either 1.E or plan_set = 60 of 171). Snapshots `keep_snapshot_2026-08-25_pre-{tower,camera}-ingest.db`. Cross-run R2 key-collision guard (harvest `write_manifest` resets keys to `proj_slug_date`; re-key with sha8 + verify-all-match before every ingest — 5 then 12 caught). Camera-gap 1.E-primary harvest (`--tabulation-only`, single browser for memory) yielded 24 forms / 11 new projects (2,6,22,26,124,133,134,139,158,180,181).
**REMAINING:** ~18 camera-gap projects had NO standalone 1.E on their ZP (tabulation embedded in plan set, or none) — plan-set fallback is the only route, low yield. **proj135 2150 Kittredge** (rank 10, 135s dwell, no footprint/height, no ZP by address) still needs manual detective work. Ministerial 0-2u ADUs have no 1.E by design.

**FULL MAJOR-PROJECT UNIVERSE (John's reframe 2026-08-25):** "every project bigger than a duplex needs a 1.E." Measured: **147 major (>2u, non-agency-exempt) projects, 29 with a 1.E, 118 without.** Harvesting the 63 genuinely-new major targets (beyond the 171 tour set) — 115 candidate records discovered, 1.E-primary harvest in flight.

**NEW EXEMPTION — `bart_project` classification (id=11, added 2026-08-25, John-approved; snapshot `keep_snapshot_2026-08-25_pre-bart-classification.db`):** BART sites are like UC — housing on BART-agency land via joint development, self-permitted outside the city ZP/Form-1.E process; a 7-building site has no per-structure city 1.E. Classified **proj1 (North Berkeley BART / 1750 Sacramento, 739u)** + **proj151 (Ashby BART, 618u)**. Agency-exempt set (UC ∪ BART) = [1,151,165,170,171,177]. **Filter on the flag, never a hardcoded id** (same rule as UC). Their footprints come from the joint-development master plan, NOT a city 1.E — a note for the geometry session. ⚠ CANDIDATE for CLAUDE.md's UC-rule section (a canonical exemption) — flag to John. **proj135 2150 Kittredge (169u, camera rank 10, 135s dwell, NO footprint OR height)** = the single highest-value MANUAL target — its entitlement isn't under its street address (needs corner/APN detective work).

**NEXT:** (a) ingest the tower batch (plan_set + tabulation_form); (b) discover+harvest the 48-project camera gap 1.E-primary; (c) proj135 manual detective; (d) final ingest. Peer in-flight (skip): proj3/120/121/140/15/45. Extraction/OCR + footprint validators + geometry.kml = geometry session's lane; I stay on fetch.

## 2026-08-23 [team-analysis] — 🏗️ Plan-set harvest: 4 big projects' architect plans HARVESTED + INGESTED to R2/v2 (gated write DONE, John-approved)
**Harvest list `0cd3011` · driver `85d533e`. Manifest: `scratch/2026-08-23/harvest_stage_batch2/manifest.csv`.**
**✅ DONE (John approved 2026-08-23): 12 plan-set PDFs uploaded to R2 (bucket `berkeleybuild-pdf`, all HTTP 200) + ingested to `v2.documents` as `plan_set` (document_type_id=2), documents 2111→2123 (+12). Snapshot `keep_snapshot_2026-08-23_pre-planset-ingest.db`. The geometry OCR (`vdt.code='plan_set'`) now picks them up.**

**What John asked:** start the 13-project Accela harvest for the big (≥45u) multi-parcel skyline projects that lack a harvested architect plan set (from `data/reference/harvest_priority_plansets.csv`, the ranked list).

**KEY FINDING (verified live, changed the whole approach):** architect **Project Plans sets (with the zoning-tabulation / footprint page) are attached to the PLANNING (ZP) record, NOT the Building permit.** 1951 Shattuck's $50M construction BP `B2021-04893` has **0 attachments** in the public ACA portal; `ZP2023-0089` (2441 Le Conte) carries a 162 MB Project Plans set + a TAB form. So the original "13 BP-record" targeting was wrong — pivoted to the **12 projects whose ZP number we already hold** (the CSV's `zoning_records`). **Accela address-search is broken in the Planning module** (0 results even for known addresses — the `harvest_address.py` selectors are Building-only), so we can only harvest ZP records whose number we already have.

**RESULT — 4 of 12 ZP-known projects yielded plan sets (12 PDFs, ~1.1 GB, all valid %PDF):**
- proj27 2441 Le Conte (65u) — 2 sets, 337 MiB · proj20 2036 Bancroft (85u) — 3 sets, 201 MiB
- proj22 2955 Shattuck (74u) — 6 sets, 513 MiB · proj114 2727 Haste (45u) — 1 set, 26 MiB
- **8 NO-PLANSETS** (verified genuine on proj12: its `ZP2024-0131` is an incomplete Use-Permit *modification* with only a letter — the full plan set is under a sibling/original permit): proj12/16/19/21/25/31/33/123.

**Tools (committed dev):** `scripts/gen_harvest_priority.py` (ranked list, keys from `permits.permit_number` not `documents`), `scripts/harvest_plansets_batch2.py` (reuses `experiments/accela_scrape/harvest_plansets.py`'s proven engine; targets Planning/ZP; stages to `scratch/`). Runs in `.venv` (Playwright + Chromium). UC projects (1950 Oxford, 2200 Bancroft) flagged — self-permitted, harvest from UC not Accela.

**NEXT:** (a) ✅ DONE — R2 upload + v2 ingest (`experiments/accela_scrape/upload_harvest_to_r2.py --manifest …`; `scripts/ingest_plansets_batch2.py --commit`). (b) Geometry session runs footprint OCR on the 4 projects (now `plan_set` in v2/R2). (c) **Phase-2 discovery** for the 12 pure-BP projects + 8 NO-PLANSETS: find each one's ZP record via Planning address search — **UNBLOCKED 2026-08-23 (`27a24f7`)**: the search errored on any date value (Building's date-widening mis-applied to Planning, which redirects to Error.aspx on a date); fixed by gating date-fill to `DATE_WIDEN_MODULES`. Verified — 2441 Le Conte/1951 Shattuck/2150 Kittredge all return Planning records. REMAINING wrinkle: each address returns MULTIPLE Planning records (ZP/DRCP/UP/DRSA/PLN/ZCBL) and `_parse_result_rows` reports type as "OTHER" — a phase-2 harvest must, per project, check each candidate's attachments and keep the one(s) holding the architect plan set (corner lots like 1951 Shattuck may also file under the other frontage). Division synced with `berkeley-data-b6` (since restarted): me = proposed/pipeline plan sets, them = already-built via Overture + the `generate_kml.py` `geometry_type_id` rendering fix.

## 2026-08-23 [geometry/tours] — 🎯 Stated footprints: 3 polygons + 5 heights corrected; the 1.E is the source that works
**Commits `28fd4a6` `3282d11` `341202b` `11483f1` `c64055f` `423f3c2` `f8690da` `3c001e6`. Nothing pushed.**

**RUNNING TOTAL (derived, `scripts/gen_tour_structures.py`):** 184 placemarks → 171 v2 projects.
Footprints: **3 corrected from an architect tabulation** (2920 Shattuck 10,232sf · 3030 Telegraph
19,811sf · 2036 Bancroft 11,610sf) · **137 still the county PARCEL** · 36 other. Heights: **5
corrected** (1951 Shattuck 12, 2000 University 8, 2099 MLK 7, 2009 Addison 7 from Overture
`num_floors`; 3030 Telegraph 5 + 63ft from its tabulation) · **67 still on the 3.0-story
`migration_v1_to_v2_20260507` default**. Stated-footprint supply **8 → 17 of 171** via the
John-approved Phase-2 ingest (`5babbb3`).

**⛔ THREE SOURCES ELIMINATED — do not re-attempt.** City taxable sqft (`9a47-nj4i`), Overture/
aerial footprints, and existing-condition site plans **all return the building being DEMOLISHED**
for a pipeline project (taxable sqft wrong 12–100× on 6/6; Overture 0.16–0.43× on 4/5). *No
observational source can describe an unbuilt building* — only the architect's tabulation can.

**⚠ PLAN-SET ZONING TABLES ARE A DEAD END AT SCALE: 33 plan sets → 1 footprint; 25 → 0**
(`3c001e6`, per-project table in `data/reference/stated_footprints.csv`). Too architect-variable
(sheet number, 3 vs 4 columns, text vs 47,650 vector paths). **The STANDALONE 1.E FORM IS THE
SOURCE THAT WORKS** — 197KB, `pdftotext` reads it directly, a standard City form with consistent
fields (Lot Area · Footprint/Lot Area · Building Height (# Stories) · units · FAR). Every 1.E
extraction has succeeded; ~1000× cheaper than OCR-ing a 150MB plan set. **Supply, not extraction,
is the constraint.**

**🔑 COLUMN ORDER IS THE HAZARD:** tabulations run `EXISTING | ALLOWED | PROPOSED` (sometimes 4
cols). Taking the wrong one yields the demolished building — *plausible and wrong*. It happened
**four** ways: strip truncation · first-match-wins · `N/A` treated as a row terminator · a
**degenerate validator** that passed "BUILDING STORIES 1" for a 110-unit building. **Every real
error was caught by a cross-check, none by better parsing.** Validator stack (`scripts/
harvest_planset_tabulations.py`): polygon/parcel <0.95 · OCR'd lot vs county parcel · derived
footprint/lot vs stated coverage% · **GFA/footprint ≈ stories** · **Σ(existing lots)==Σ(proposed
lots)** proves column order free on any lot-line-adjustment · **PASS requires ≥2 independent,
non-degenerate checks**. **Multi-APN footprints are NEVER summed** — 2036 Bancroft's APN -017-04
reads "NO CHANGE" (an EXISTING 4-story building RETAINED); the new tower is 11,610sf on -016
alone. 3 projects held as `NEEDS-MANUAL-SPLIT`.

**🚫 `generate_kml.py` OVERWRITES the hand-edited canonical `geometry.kml`** — it now refuses
without `--overwrite-canonical` (`28fd4a6`), and respects `geometry_type_id` so a parcel renders
FLAT, not extruded as a fake building. **Not re-run**; geometry.kml edits are surgical only.
**`v_projects_flat` joins `pv.id = p.current_version_id`, NOT `project_versions.is_current`** —
setting `is_current` alone changes nothing the site sees (a write rolled back on this).

**Archaeology:** the pre-2026-05-03 skyline was **not** calculated footprints — all 159 polygons
were identical ~16,810sf synthetic squares; v7 replaced them with parcels, helping 127 and
inflating 18. *Ratio-to-a-previous-version is not evidence of error; only the stated footprint
arbitrates.*

**Overture Berkeley pull** (`data/raw/overture_buildings_berkeley_2026-08-19.parquet`, UNTRACKED,
13MB): 62,651 buildings, 44,470 with height, 2,069 with `num_floors`; duckdb httpfs+spatial over
an **explicit https URL list** (s3:// globs don't list, HTTP globs rejected). Useful for BUILT
heights only.

**NEXT:** (a) John's call on **2441 Le Conte 13,455→5,902sf** (lot 12,830×46%, parcel 13,023,
0.99) and the 3 multi-APN splits; (b) `berkeley-data-5e` owns 1.E retrieval — harvesting 37
high-priority no-plan-set projects (77 candidate records), **advised to treat the 1.E as PRIMARY
and the plan set as fallback**; (c) STILL OPEN, John's: label colour (tier vs white) and canonical
set (184 vs 1,060).

## 2026-08-22 [geometry/tours] — 🔬 Footprints: three findings + an OCR harvester (read-only; nothing rendered yet)
**Audit `343e601` · harvester `5e5ecdd`. Read `docs/audit/2026-08-22_building_footprint_vs_parcel_findings.md`.**
**Nothing written to the DB, `geometry.kml`, or the tours.**

1. **139/184 tour polygons ARE the parcel boundary** (match to <7%, most <1%). v2 already records this —
   `vocabulary_geometry_types` separates `apn_parcel` (**157 current**) from `building_footprint` (**9**) —
   and `generate_kml.py` reads `geometry_type_id` then extrudes both identically. **A rendering defect, not a
   data defect.** 2740 Shasta = APN 60-2469-7, a 0.87-acre hillside lot (a 1949 single-family house) extruded
   to 10.5m, duplicated, with a zero-length vertex. **Unifies the fix-list:** the OVERSIZED flags are exactly
   `1/lot_coverage` (2920 Shattuck 1.91 vs 1/0.52=1.92). **Inverts hand-off §5 step 2** — parcel-substitution
   is only safe at HIGH lot coverage; in the hills it re-affirms the error.
2. **72/176 heights sit at the 10.5m default**; 71 projects carry `height_stories=3.0` from
   `migration_v1_to_v2_20260507`. Five real mid-rises are drawn 3 stories tall (2150 Kittredge 169u,
   1951 Shattuck 163u, 2000 University 82u, 2099 MLK 72u, 2009 Addison 45u). Also
   `relabel_geometry_from_v2.py` rewrites `<name>` but NOT `<description>`, so popups contradict labels.
3. **REJECTED — footprints from City taxable sqft (`9a47-nj4i`).** Join is excellent (100% APN-resolved,
   41% nominally derivable) but fails **12x–100x on 6 of 6** vs the tabulation forms. Taxable sqft describes
   the building **being demolished**, and "taxable" excludes affordable/UC/not-yet-reassessed. **Do not re-attempt.**

**Harvester `scripts/harvest_planset_tabulations.py` (NEW).** The zoning table is vector/raster, NOT text
(2920 Shattuck p2: 47,650 paths, 0 matching strings) — so `pdftotext`/PyMuPDF can never read it; **OCR can**,
and it yields **footprint AND height** together, from the **PROPOSED** column. Validation vs the 9 known forms
(8 testable): **3 EXACT, 1 new self-consistent, 1 flagged mismatch, 3 no-reading (other architects' layouts).**
**The extractor SELF-VALIDATES:** derived `footprint/lot_area` matches the separately-OCR'd coverage on every
good reading (52/52, 73/74, 97/95) and diverges on the bad one (100 vs 68) — a discriminator that works
**without** an oracle, which is what the other 25 projects need. **NOT scaled past the 8 oracle projects**
(~50% yield). Trap found & fixed: overlapping strips truncate the PROPOSED column, and first-match-wins
returned 2920 Shattuck as the **existing** building (13,648/45%/36'/3) — plausible and wrong.

**NEXT:** (a) raise yield — locate the sheet by OCR'd header bbox instead of page scan (fixes proj35/36/119);
(b) **make `generate_kml.py` respect `geometry_type_id`** (parcels flat, footprints extruded) — highest-value
single fix, independent of the harvest; (c) commit the parcel-vs-building survey as a standing check;
(d) STILL OPEN, John's call: label colour (tier vs white) + canonical set (184 vs 1,060).

## 2026-08-16 [geometry/tours] — ⏸ PAUSED: flyover-tour geometry cleanup + footprint validation
**Full state → `notes/2026-08-16_geometry_tours_handoff.md` (read that to resume the KML geometry/tour thread).**
Done: tours deduped 18→11 (`c2a0cca`); restyle prototypes (tiered polygons + LOD labels, `aa9bde3`); 2190
Shattuck footprint corrected from parcel (`0dcc28d`); tabulation-form footprint validator (`scripts/
harvest_tabulation_footprints.py` → `data/reference/tabulation_footprints.csv`) — flags **2920 Shattuck**
(1.9× oversized) + **2601 San Pablo** (0.2× tiny) to fix; landmark year-by-year build-out KML + auto-fly tour
(`b7d6839`/`690d364`). **Open decisions:** label color (tier vs white); canonical set (184 towers vs full
1,060 drumbeat+towers). **Next:** regenerate base polygons from county parcels + `build_tour_package.py --all`
→ re-record. 2276 Shattuck is correctly non-rectangular (facade retention) — do NOT square it.

## 2026-08-16 [maps] — ⚖️ DECISION (provenance, NOT a bug): publish ALL owner names on the public bond map
**John's deliberate, informed decision — do NOT "fix" this in a future session.** The public bond map
(`docs/maps/bond_incidence.html` + `_data.json`) publishes the owner NAME for every parcel, including
**~19,060 individuals and ~6,300 family trusts (personal names), and 11,853 named individuals who are also
owner-occupied** (name + home address + lives-here). John chose this with all three options and the counts
in front of him, and the §6254.21 asymmetry (Alameda redacts assessee names online; we do not) — on the
basis that the **SF Chronicle publishes owner names for every CA parcel statewide** (Regrid;
sfchronicle.com/projects/2025/ca-property-map/), so it is established data-journalism practice, and the maps
are framed as a **neutral tool**, not advocacy. A future session finding name+address pairs in a served file
must NOT assume it's an oversight and redact it. **Reversal is a dormant one-flag switch**
(`REDACT_PERSONAL_NAMES=False` in `gen_bond_incidence.py`; set True → name-shape-redacts personal names,
keeps corporate/institutional) for an individual opt-out request — a config change, not a re-derivation.
Advocacy stays separate & private (see the neutral-vs-advocacy split): `docs/measure-u` was relocated to
`team/measure-u` (out of the public deploy); the negotiation briefing + team site ship as private Claude
Artifacts. Owner-occupied SHARE (42.5%) is type-level (no names) and the map now READS it from the gated
baseline key `owner_occupied_share_pct`.

## 2026-08-15 — ✅ Compensation: Berkeley vs the 13 other Alameda cities (GCC 2024)
**Answers John's staffing/pay/overtime/pension question. Result CUTS AGAINST the "Berkeley overpays" framing — do not build an argument on it. Committed on `dev`.**

- **`scripts/compensation/compare_alameda_cities.py`** + `docs/audit/2026-08-15_berkeley_vs_alameda_cities_compensation.md` + `data/derived/alameda_city_compensation_2024.json`. Source: CA State Controller **GCC 2024 City** export (17,028 Alameda rows, 14 cities). **The 96MB CSV is NOT committed** — WAF blocks curl/scripted nav, download manually from gcc.sco.ca.gov. **2025 file was never obtained; everything is FY2024.**
- **THREE CORRECTIONS, each of which produced a wrong answer first:** (1) **`IncludesUnfundedLiability` IS UNRELIABLE** — Berkeley reports `False` but its safety plans show **103–128% of regular pay** (impossible as normal cost) and 31.6% vs Pleasanton's 14.3% at the *same* formula; the flag disagrees for **Berkeley and Newark**. Trusting it makes Berkeley a **false 3.3× outlier**. Convention is now inferred empirically. (2) **Berkeley position strings carry a job-class prefix + shift suffix** (`8019 Police Officer`) — raw matching silently drops Berkeley from every comparison and looks like "no data". (3) **Staff-per-capita is service mix** — 21% of Berkeley FT is HHCS/Library/Rent Board, functions peers don't run.
- **FINDINGS:** staffing **10.42 FT/1,000** (highest in county; **8.20** excluding health/library/rent-board vs Oakland 8.72, Fremont 3.75); payroll **$1,557/resident** vs Fremont $668. **Berkeley pays the LOWEST public-safety base in the county** — police officer **12th of 12** ($113,860 vs $130,742 median), sergeant 8th of 9, firefighter 6th of 6 — while carrying the **HIGHEST overtime** (officer 31.8%, firefighter 49.2% of base). Classic vacancy/minimum-staffing-backfill signature. Pension, compared only within the inferred convention: **49.0%, 2nd of 5, at the group median (47.2%)** — NOT an outlier.
- **SCOPE GUARD:** GCC is compensation only — **no budget, no revenue, no capital spend**. It CANNOT support "operating costs crowd out infrastructure"; that needs the city's budget documents (not done). It also refutes any "Berkeley salaries are out of line" argument, using the State Controller's own data.
- **NEXT:** obtain 2025 City data for a 2-year trend; pull Berkeley adopted budget for the crowd-out question; the $40.5M "staffing and implementation resources" inside the $313M program (C13) is where compensation and the bond actually meet.

## 2026-08-15 — ✅ Property-tax reconstruction: the FIXED-CHARGE layer, citywide model, county convergence (tax_incidence session)
**The majority of a Berkeley tax bill is NOT ad valorem, and it appears in no dataset. It is now reconstructed, validated against two independent external sources, and modelled citywide. Committed on `dev`.**

- **New module `scripts/tax_incidence/`** — `parse_bills.py` (Alameda bill-PDF parser; APN + tax year from the PDF BODY) · `derive_rate_schedule.py` (the ratio test → per-sqft family → anchor → validate) · `model_citywide.py` · `build_sampling_frame.py` · README with the pipeline diagram. Method + traps: **`docs/methodology/berkeley_property_tax_structure.md`**.
- **THE STRUCTURE (FY2025-26):** ad valorem **1.2323%** (all 6 Berkeley TRAs identical → no parcel→TRA join needed) + a fixed layer on **three bases**: **11 charges @ $1.93635/sqft** of improvements · **6 flat @ $192.52**/parcel · **3 @ $55.12**/dwelling unit · ~12 on an unmodelled third base (**~$1,170/parcel — every total is a LOWER BOUND**).
- **Derived with no rate known:** the **ratio test** (charges sharing a base have a constant pairwise ratio across parcels — CV **<0.0022** for all 11 members vs **>0.34** for every non-member), anchored on BUSD Measure H **$0.54/sqft**. **Validated:** implied building sqft matches the **City of Berkeley Taxable Square Footage** dataset (`data.cityofberkeley.info` 9a47-nj4i, 29,167 rows) **exactly on 35/37 parcels**; derived parks rate $0.265202 matches the County Tax Collector's published "26.5 cents/sq ft".
- **THE FINDING (16,910 SFR parcels, 99.8% joined):** dispersion p90/p10 — assessed value **14.6×**, ad-valorem tax **14.6×**, **parcel taxes 2.8×**, **TOTAL tax 5.3×**. The flat layer **COMPRESSES** the Prop 13 disparity; **Measure U is levied entirely on the 14.6× layer**, so it widens dispersion rather than tracking it. Deciles 1–9 all ~1,600–2,000 sqft, all paying **$3,300–$4,200/yr in parcel taxes regardless of value** (decile 1 = 77% of its bill, decile 10 = 18%).
- **Convergence with the County Tax Collector** (`docs/audit/2026-08-15_tax_collector_convergence_and_city_comparison.md`): his n=9 blog and our n=37+16,910 agree on every overlapping point (BSEP $0.54, parks 26.5¢, "virtually all special assessments are based on square footage", city GO −18%/−19.5%, school +50%/+47.9%, the two Nov-2024 measures). He adds what we cannot derive: **Berkeley carries 29 special assessments, more than any other Alameda County taxpayer**. We add what his all-long-held sample cannot: the distribution.
- **C10 VERDICT — the city's comparison is TRUE, do not attack it.** County TRA table: Oakland/Berkeley 120.00/49.00 = **2.45** (city said 2.44); Albany/Berkeley 124.50/49.00 = **2.54** (city said 2.54). It measures only the GO channel. **7 of 14 Alameda cities levy no city GO tax at all**; Berkeley is 3rd of 14 on city GO, 6th on total ad valorem — but on a real bill city GO is **$357** against **$7,045** of city-levied parcel taxes.
- **12-year series, one parcel:** total tax **$10,544 → $21,064 (+99.8%)**; fixed charges **+121%** vs ad-valorem **+77%**; half the fixed growth from **taxes that did not exist in 2014**. AV fell in **3 of 11 years** (once −23.1%) with land/imps in exact 30/70 lockstep → **the advertised "$22.14 per $100k" is a QUOTIENT (debt service ÷ base), not a price**; across the real history the same obligation costs **$90–$230/yr, a 2.55× swing**.
- **Data:** `data/raw/alameda_tax_rates_2025.json` (10,000 county TRA rows, all 22 jurisdictions) · `data/derived/berkeley_parcel_tax_rate_schedule_2025-26.json` · `data/derived/berkeley_sfr_tax_by_decile_2025-26.csv` · baseline `data/baselines/berkeley_tax_incidence_baseline_2026-08-15.json`. Per the maps session's request, figures are **also mirrored into `data/baselines/measure_u_reconciliation_baseline_2026-08-15.json` under `derived.tax_incidence`** (purely additive; no existing key touched) so the bond map reads one source of truth.
- **PRIVACY:** bill PDFs + parcel-level extracts stay **OUTSIDE the repo** (`~/Desktop/Alameda/`) — household AV, payment dates, delinquency history. Only de-identified derived structure is committed.
- **NEXT / OPEN:** (1) **staffing/pay/overtime/pension cross-city comparison is BLOCKED** — CA State Controller GCC (`gcc.sco.ca.gov/RawExport/2024_City.zip`) refuses curl and browser navigation (WAF); needs a manual browser download, same pattern as the bills. (2) per-dwelling-unit rates rest on **one** multi-unit observation — sample duplexes to confirm. (3) extend the model to apartments (renter pass-through). (4) consider switching the parcel join to `databases/parcel_facts.db` (maps session) — **not** done here because berkeley.db `TotalNetValue` already matched all 37 bills to the dollar.

## 2026-08-20 [B2050BIS] — ✅ Berkeley 2050 history site + founding provenance established
**`docs/berkeley2050/`** (`6dee000`+`cd60e23`, public at berkeleybuild.com/berkeley2050/ on push): the
initiative's history + document library. **PROVENANCE FOUND** (John's `Desktop/Berkeley-2050/Beginnings/`):
Gage & Wozniak presented **"Infrastructure2050" to the City Council March 7, 2017** — deck's closing ask =
develop the vision w/ UC Berkeley + Berkeley Lab, citizen planning process (7 months before Arreguín's 2017
State of the City; 18 months before Measure R, which passed 84.64%). Six founding docs published under
`founding/` (2 PDFs force-added past the global `*.pdf` ignore). Apr-12-2017 Gage→Eric Schmidt letter
(named, per John) documents the $2B concept + early supporters; Aug-24-2017 "Berkeley Drawdown Solutions"
maps Paul Hawken's Drawdown ranking to Berkeley measures. ABAG: NO endorsement exists — site states the
accurate connection (Arreguín's concurrent ABAG presidency; Plan Bay Area 2050 alignment). Also this arc:
Measure-U rebuttal-vs-endorsement advice (hold signatures for post-resolution October endorsement); argument-
against filing UNCONFIRMED (not posted anywhere; Clerk or Mayor's office are the only sources; rebuttals due
8/21 noon); ver-3 Ray memo + Mayor cover note Drive-shared to Ray; evidence-site Artifact v3 (static-SVG,
share-clean) shared to all 8 V2050 members via Drive transmittal.

## 2026-08-15 [B2050BIS] — ✅ Measure U analysis: city claims, incidence, V2050 comparison, JN-MeasureU
**The Nov 2026 $300M GO bond is Measure U. Full analysis for the Berkeley-2050 op-ed effort; JN committed (`80f386d`, `c29a9ac`), note un-committed for review.**

- **Consolidated analysis note** (`notes/2026-08-15_bond_measure_u_city_claims_incidence_v2050.md`, UNCOMMITTED):
  §1 city pro-bond claims inventory (C1–C15, sourced) · §2 incidence (top 1% pay 20.3%, SFR p90/p10 15.4×, apartments 22.3%, 2018+ completions ~4%) · §3 bond-vs-Vision-2050 (cites the name, inverts plan→prioritize→ask; consumes the whole $250–300M/25–30yr envelope) · §4 Larry Henry's lifecycle sort v0 (durable ≈15% / catch-up ≈55% / new-O&M ≈30%; debt to FY2066/67 outlives short-lived assets).
- **JN-MeasureU** (`scripts/v4/build_jn_measure_u.py` → `notebooks/v4/JN-MeasureU.ipynb`, baseline `data/baselines/measure_u_reconciliation_baseline_2026-08-15.json`, gate PASS): TRS reconciliation — implied borrow rate **5.36%** from the TRS's own $610M (map's 5.0% is slightly low → today's-base benchmark **$70.11/$100k**, not $67.30); $22.14 avg ⇔ avg base $68.7B = 2.37× today; g_avg **4.54%**/g_peak 5.08% ⇒ **newcomer wedge 56–61%** of assumed base growth; frozen-2% counterfactual **1.58×** the advertised rate. Charts + 2 in-JN parcel maps + env-gated agent-verify cell (`JN_RUN_AGENT=1`).
- **Benvenue amendment** (`c29a9ac`, from the parallel CC's 2811-Benvenue bill reconciliation): `TotalNetValue` verified **bill-consistent NET AV** (oracle assert Land+Imps−$7k, to the dollar); Prop-8 restorations added as a bounded third wedge channel; whole-bill guard (ad-valorem ≈43% of a real $21,064 bill; flat/sqft stack runs the OPPOSITE regressivity direction); worked example $161/$255/~$511 = 0.8–2.4% of the bill.
- **Key official facts** (Res. 72,338-N.S. + TRS Exhibit B): $22.14 avg / $35 peak (FY2040-41) / $610M total DS / $100M every 5 yrs from 2027 / final FY2066/67; poll 64% vs 66.7% needed; ballot arguments were due **8/14**, rebuttals due **8/21 noon** (pro authors: Ishii, Blackaby, Tregub, Taplin).
- **NEXT:** John reviews/commits the note; possible rebuttal draft (8/21 deadline) + letter-to-Mayor w/ Larry's 5 lifecycle questions; re-run `gen_bond_incidence.py` with `INTEREST=0.0536` + add a "city assumptions" mode; TRA/rate-book acquisition (shared with the maps track).

## 2026-08-14 — ✅ Bond-incidence map, structure-history schema, teaching JN, parcel_facts ingest
**A full session on municipal-bond visualization + the open-data schema behind it. All committed on `dev`, nothing pushed.**

- **Clickable dots on all 3 maps** (`8b7917f`): popup (address + facts) + Google Street-View link; address/owner joined from berkeley.db/owners by canonical APN. Construction play-speed 3× slower (`0aa0173`).
- **⚠ VALIDITY FIX — `LatestDocumentDate` is NOT tenure** (`586c3ae`): caught on 2811 Benvenue (owned since 1988, showed "5 yr"). It's the last *recorded document* of any kind — the **2020-22 spike is the pandemic REFINANCE boom** (2021 ≈ 9% of parcels, impossible as sales). Relabeled the ownership map's mode to **"last recorded document" (a refi/financial-activity signal, NOT years owned)** and switched to the FRESH berkeley.db date (owners-CSV `LatestDocu` is stale-2017). TRUE years-owned needs the Recorder deed index w/ doc type (Phase-2). The bond prototype's "3.6× recent-vs-long" stat was retracted for the same reason.
- **Bond-incidence map** (`45b521f`, graduated to `docs/maps/bond_incidence.html`, gen `scripts/gen_bond_incidence.py`): $300M GO bond over 27,618 parcels ($29.0B AV base → **$67 per $100k AV** → per-parcel cost). 3 modes (ad-valorem cost / flat-vs-ad-valorem / recording recency) + clickable inline parcel card. Core finding: ad-valorem burden ∝ assessed value, wildly unequal under Prop 13; flat parcel tax ($707/parcel) redistributes it. Placeholder-calibrated (TRA/rate-book not yet acquired — the tax bill is the oracle to reconcile against).
- **NEW `parcel_facts.db` INGEST** (this step, gen `scripts/build_parcel_facts.py`): consolidated owner name+type, use-bucket crosswalk, landmark-corrected build year, assessed values, address, lat/lon → **29,119 rows** keyed by canonical APN (97-100% filled, 181 landmark-corrected). READ-ONLY on sources; a NEW db (does NOT mutate berkeley.db/v2). **Bond popup now shows the county-record facts INLINE** (owner · built · use · assessed value) — because `propinfo.acgov.org` can't be deep-linked and hides owner names (tested). This is the recommended pattern for all map popups + Datasette.
- **Structure-history schema design** (`notes/2026-08-14_structure_history_open_data_design.md`): identity spine (structure↔parcel↔owner, temporal crosswalks, lineage) + provenance/assertion stream + **§7 the full taxation/bond model** (TRA, taxing_entity, levy-with-base, measure/bond, tax_bill_line, scenario layer) + **§8 UrbanSim borrowings** (building-type crosswalk, versioned zoning table). UrbanSim (Waddell/UDST, BSD-3) validates the parcel→building→unit spine; our provenance/temporal/lineage layers are the additions.
- **Teaching JN-Feasibility** (`3a2ac07`, gen `scripts/v4/build_jn_feasibility.py` → `notebooks/v4/JN-Feasibility.ipynb`): "build UrbanSim's pro-forma, open/Datasette." Transparent SqFtProForma reimplementation; Elmwood baseline-vs-upzone; derive-and-gate (`data/baselines/feasibility_baseline_2026-08-14.json`); executes clean, gate PASS. Lesson: result is calibration-dominated (0-flip artifact). **Waddell outreach drafted** (`notes/2026-08-14_waddell_outreach.md`, for John to send — calibration + feasibility asks).
- **Hand-off for the bond-analyst CC** (`13bf7b9`): `notes/2026-08-14_bond_maps_handoff.md` — every script/data link, the levy math, the FOUR link targets (only Street View deep-links; assessor/tax = ingest-inline), the map architecture, open items.
- **✅ inline parcel card now on ALL 3 maps** (`6e82e8a`): construction + ownership popups join `parcel_facts.db` too — owner+type, landmark-corrected build year, use bucket, assessed value, Street-View link. Consistent card across bond/construction/ownership.
- **NEXT:** harvest `propinfo.acgov.org` 35-yr value history + parcel lineage (into parcel_facts); acquire TRA + tax-rate book; evaluate Regrid (deed history + deep-linkable pages); spatial cut to the true 5.3-ac Elmwood strip for the feasibility model. ⚠ Note a parallel session's Measure-U bond files exist (`scripts/v4/build_jn_measure_u.py`, `notebooks/v4/JN-MeasureU.ipynb`, dated 2026-08-15) — coordinate ownership.
- **Viewing:** the 3 big maps STREAM a sibling `_data.json` → serve them (`cd docs/maps && python3 -m http.server 8777`); `file://` and the CC in-app pane can't render them (memory), real Chrome does.

## 2026-08-10 — ✅ NEW JN-L: fiscal flows (property tax from housing COs), baseline-gated
**`notebooks/v4/JN-L_fiscal_flows.ipynb`** (generator `scripts/v4/build_jn_l.py`, baseline
`data/baselines/fiscal_flows_baseline_2026-08-10.json` — v2+assessor shas pinned, 13 gated figures).
Answers John's budget question (new property tax from housing COs / ADUs; Berkeley–County–State split;
revenue-flow Sankeys; housing-funding sources). **Derived, all read-only:** 704 CO'd projects / 4,465
units; 660 assessor-matched; tracked enrolled Imps **$335.9M** (reassessment-lag floor); benchmark
$432K/unit (proj136); 644 ADUs (≤2u, CO-only block) median declared **$114,886**, sum $105.1M.
**Headline: full-enrollment est ~$1.74B new AV → ~$17.4M/yr total 1% levy → ~$5.7M/yr City GF**
(32.57% AB-8 share, external-fact w/ provenance); enrolled-now floor $441M → $1.44M/yr GF. Viz: 2 plotly
Sankeys (FY27 GF flows external-facts; new-housing allocation) + lag bar + mermaid lineage, all
text-sandwiched. Executed clean (27 cells, 0 errors, in-notebook gate PASS). **Honest gaps recorded:**
itemized impact/HTF/in-lieu fees NOT materialized in v2 (fees table = $14.1M Accela aggregates, 57
projects); restriction-type labeling mostly empty (VLI completed=128, density-bonus=180). Queued next
ingestions: HTF award lists + TCAC allocations (turns the fee links into measurements).

## 2026-08-13 (maps + landmark correction) — construction time-lapse, ownership map, YearBuilt override
**Three deliverables + a data-quality finding, all committed:**
- **Landmark build-date correction layer** (`data/reference/berkeley_landmark_build_dates.csv`, generator
  `scripts/gen_landmark_corrections.py`): parsed the City Designated Landmarks PDF → 318 landmarks, 188 matched.
  **FINDING: assessor `YearBuilt` mis-dates/gaps 70% of matched landmarks (median 8yr).** Calibrated: 2811
  Benvenue = **Westenberg House, 1903** (assessor said 1925). Use as a primary-source YearBuilt override.
- **Construction time-lapse** (`docs/maps/berkeley_construction_timelapse.html` + `_data.json`, gen
  `gen_yearbuilt_timelapse.py`): 25,471 parcels appear by (landmark-corrected) YearBuilt on a play/slider.
  **Build-out curve: 828 by 1900 → 13,902 by 1925 (55% of all standing today) → froze.** Shows STRUCTURES not
  units-added (ADUs invisible to YearBuilt).
- **Ownership map** (`docs/maps/berkeley_ownership.html` + `_data.json`, gen `gen_ownership_map.py`): tenure +
  owner-type toggle from TaxParcel OwnersName + LatestDocu. 92% individual, **5.8% investor (LLC/Corp/LP)**,
  median tenure 17yr. The unit-aware answer to the SF Chronicle's Regrid snapshot.
- **VIEWING maps:** the two big maps STREAM a sibling `_data.json`, so `file://` double-click is blocked by
  browser CORS — **serve them** (`python3 -m http.server` in repo root → open the docs/maps/ URL) or view on
  deploy. The small ghost/hidden-units map is self-contained (double-click OK). In-app browser pane can't render
  the 3.4MB streamed maps (memory) — verified data+logic correct via JS; renders fine in real Chrome.
- **QUEUED:** the **Census-decade block-growth movie** is the ONE non-data-in-hand item — needs 2000/2010 Census
  block housing (older file formats) + a block-boundary crosswalk (Census redraws blocks each decade). A focused
  acquisition sub-project, deliberately deferred. Also queued: ownership × ghost-units × density overlay; full
  transfer HISTORY (County Recorder deed index / Regrid/ATTOM) for the ownership-turnover movie.

## 2026-08-13 END OF DAY — read this first tomorrow
**Where we are:** a full day of maps + validation, all committed (latest `74a8048`). Three interactive maps
(serve via `python3 -m http.server` in repo root — the two big ones stream a sibling `_data.json` so `file://`
won't work): `docs/maps/berkeley_construction_timelapse.html` (build-out by YearBuilt, landmark-corrected),
`berkeley_ownership.html` (tenure + owner-type toggle), `elmwood_hidden_units_map.html` (self-contained ghost units).
**Two findings tightened today (cite carefully):**
- **Owner-type FIXED:** assessor TRS/TTEE abbrevs were hiding trusts -> corrected split is **individual 70%,
  trust 23% (mostly FAMILY estate-planning), investor 5.7%, institutional 1.7%** (was wrongly "92% individual").
- **Ghost counts are CANDIDATES, not a count.** CIC ground-truthed 6 Elmwood assessor-undercount parcels vs Accela
  permits: only **~2/6 confirmable real** (2628 Benvenue rear cottages, 2802 Webster unit B). **53 Elmwood / 444
  citywide are HIGH-FALSE-POSITIVE UPPER BOUNDS — true figure ~1/3-1/2.** Accela has NO unit field; permits ~1998+.
  The 601-address RPP inventory is solid; the "assessor-missed" subset is FP-heavy. JN-M §3 says this.
**OPEN / NEXT (John's call):**
- **Census-decade block-growth movie** — the one real acquisition (2000/2010 Census block housing + block-boundary
  crosswalk). Deferred, scoped.
- **Regrid free access** (offered, later) -> automate the 28k-parcel Chronicle-vs-ours cross-check + transfer
  HISTORY for the ownership-turnover movie. 8-address comparison set ready for CIC spot-check meanwhile.
- **CPRAs pending:** #26-2375 (Rent Board registry — closes the assessor side of the ghost count), #26-2367 (Raimi
  CZU parcel GIS), #26-2306 (Clariti), #26-1972 follow-up.
- Highest-value analysis queued: **ownership x ghost-units x density** (who densifies vs who consolidates).

### 2026-08-27 — STATUS RECONCILIATION (gated write #1: proj3, proj77) + harvest underway
Geometry session (berkeley-data-84) restyled all 196 geometry.kml buildings so COLOUR=STATUS, so a wrong
`status_label` is now a visibly wrong map. Mechanism: `v_projects_flat.status_label` ← `projects.current_stage_type_id`
→ `vocabulary_stage_types` (1 Pre-App…6 Completed). Diagnosed 7 flagged projects from RAW events+permits+verdicts
(not the drift-prone derived dates). **WROTE (snapshot `keep_snapshot_2026-08-27_pre-status-reconcile.db`, txn per-row
verify + fresh-conn fingerprint):** proj3 2700 Shattuck In Review→**Entitled**; proj77 1420 Fifth In Review→**Completed**.
**HELD (raw records overturned the derived-date reading — diagnose-first paid off):** proj34 2680 Bancroft = NO CHANGE
("BP" is a seismic retrofit, verdict does_not; Entitled correct); proj139 2538 Durant (CO implausibly fast for 8-story);
proj160 2344 Fulton (its "co_issued" is a **washer/dryer** permit, verdict ambiguous — false signal); proj94 2145 Grant
(2021 ADU + 2026 new entitlement conflated). proj146 2800 Telegraph = eyewitness demolition, ZERO v2 evidence. → Full
corridor Accela harvest (John-approved; ACA back up) for 146 + verify 139/160/94 + post-2026-05 movement on Shattuck/
University/Bancroft/Durant/Telegraph. Pinged geometry re proj3/77.
**Gated write #2 (batch2, snapshot keep_snapshot_2026-08-27_pre-status-reconcile-batch2.db):** proj146 2800 Telegraph
Permitted→**Under Construction** (John eyewitness demolition + demo permit B2026-00307 issued 2026-07-28; **CONVENTION
SET: physical site work = Under Construction**); proj160 2344 Fulton Pre-Application→**In Review** (Accela ZP2026-0068
use permit Under Review). proj94 = KEEP Entitled (ZP2024-0138 UPPH Approved; 2021 CO is a separate completed ADU).
proj139 still HELD (CO needs construction-permit verification).
**HARVESTER (`scripts/harvest_status.py`):** Accela status harvest via search_by_address + CapDetail regex parse
("Record Status:\xa0<value>"). **Reliable for PLANNING/entitlement only — aca-prod Building module returns 0 for every
address** (Berkeley building permits live on permits.cityofberkeley.info / Clariti, NOT aca-prod). Construction status
needs the CPRA feed (3mo stale) or web (Perplexity out-performed ACA on 2800 Telegraph's B-permits). Output
`data/reference/status_harvest_2026-08-27.csv`.
**🟢 DATA-SOURCE BREAKTHROUGH (2026-08-27) — AgencyCounter/Building Eye JSON API:** `berkeley.agencycounter.com`
(off Berkeley's Research-Permit-Records page) exposes a clean JSON API mirroring Berkeley's Accela permit data,
searchable BY ADDRESS (fixes the aca-prod Building-search-returns-0 dead end), COMPLETE (planning+building), and
DAILY-FRESH. Flow: `/api/address/predict` → `POST /api/search/location` → `POST /api/search/detail` (POSTs need an
`Agency-Counter-Tenant` header). Per-record: agency_reference (permit#), status_text, all dates, description,
module_code, record_type, total_fee, parcel id, `update_date`, + full `workflow[]` (each review step, date, result,
reviewer). 2800 Telegraph confirmed: B2026-00307 demo ISSUED 2026-07-28, B2025-05618 BP Approved-w-Conditions (not
issued), DRCF2026-0003 Application Complete. **CLARITI CLAIM NOT CONFIRMED** — every record is tagged `source:"accela"`
and current to today; Berkeley's official Permits Online still → aca-prod Accela. Memory [[agencycounter-permit-api]].
**HARVEST-STRATEGY UPDATE:** built `scripts/harvest_agencycounter.py` (headless requests on the JSON API).
**SWEEP DONE (130 non-terminal projects):** 79 address-resolved (50 AGREE w/ v2, validated; 29 disagreed → 12 real
candidates after filtering ~23 false signals: ZCBL/ZCBP cert-"Approved" ≠ entitlement, 1990s finaled permits ≠ new
building), 51 FLAGGED (35 re-platted parcels, 16 no-records). **Gated write #3 (batch3): 6 Tier-1 In Review/Stalled →
Entitled** (proj37/117/76/80/112/81, each an approved ZP). Tier-2 (6 demo-permitted) held for field confirmation:
**2128 Oxford (485u) → STAYS Entitled** (John field: nothing happening — mirror of 2800 Telegraph where he saw demo).
**Session status-correction total: 12.** ⚠️ **NOT RE-RECORD-READY:** the 31 BIGGEST corridor projects (2400 Bowditch
750, Ashby BART 618, 1974 Shattuck 599, People's Park 556, 2200 Bancroft 550, 2700 Shattuck 359…) are the FLAGGED
(re-platted/UC) set — AgencyCounter can't resolve them by address, so their labels are UNVERIFIED. These are the
visually-dominant flyover towers. **NEXT WORK ITEM: resolve the 31 re-platted/UC big developments** (new address/parcel
or record-number lookup) before a trustworthy flyby re-record.
**→ RESOLVED 2026-08-27 via NEWS/FIELD (not scraping — automated lookup proved noisy for re-platted big
projects; SFYimby/Berkeleyside/field-obs are faster + reliable):** spot-checked ~17 of the biggest corridor
projects; **ALL confirm v2 or were corrected.** Corrected: 2800 Telegraph→UC (field), 2538 Durant→Completed
(The Valiant opened). CONFIRMED CORRECT (approved-but-not-broken-ground — rates/financing stalled Berkeley
construction citywide, v2 rightly = Entitled): 1974 Shattuck 599, 2276 Shattuck 336, 2029 University 240,
2274 Shattuck 299, 1899 Oxford 212 (222→216u), 3000 Shattuck 166, 2425 Durant 117 (→169u), 2015 Blake 168
(→198u), 2700 Shattuck 359. Pre-Application confirmed (early review): 2400 Bowditch 750/UC (SEIR), Ashby
BART 618 (construction 2028-29). UC/field-confirmed UNDER CONSTRUCTION: 2200 Bancroft 550 (excavation+
foundations), People's Park 556. **The re-platting flag was a LOOKUP limitation, NOT a label error.** Minor:
2065 Kittredge 189 has a BP (Feb-2023) but stalled/no-groundbreak → arguably Permitted/Stalled vs Entitled
(still not-blue, cosmetic). **VERDICT: MAP IS RE-RECORD-READY** — big-tower labels accurate; active ones
field-confirmed; dormant ones confirmed dormant. **Session status reclassifications: 11** (corrected from an earlier
mis-count "12/13"): proj3/77, 146/160, 37/117/76/80/112/81, 139.
**UC BED-COUNT FIX (snapshot keep_snapshot_2026-08-27_pre-uc-bedcounts.db, verified):** UC now counted in BEDS
(primary-sourced): proj177 People's Park 556→1,100, proj165 2200 Bancroft 550→**1,625** (Bancroft-Fulton), proj171
2400 Bowditch 750→1,500 (approx); proj170 Anchor House 772 already beds. **DONE — geometry lane applied the "N beds"
labels** (uc_project only, both wings each; no UC placemark still says "units"; The Valiant stays units, not uc_project).
**proj20 2036 Bancroft 85→87 COMMITTED** (snapshot keep_snapshot_2026-08-27_pre-proj20-units.db; verified total/unit_program/
affordability all =87, VLI held 4; bedroom mix 31 studio/8 1BR/13 2BR/35 3BR from plan-set doc 2253 recorded in notes) —
v2 was BEHIND the map here (map was primary-sourced ahead); now matches, geometry HOLD_UNITS released.
**2065 Kittredge (189u) → John's call: LEAVE ENTITLED** (no write; BP Feb-2023 but never broke ground; v2 holds no BP row).
Both open items closed; map record-ready (geometry: 61 packages, 0 labels out of step w/ v2).

**PHYSICALLY-ACTIVE COUNT (2026-08-27):** ~21 projects / 1,114 units have a construction/demo/BP signal + no CO + not
withdrawn (tier-1 "construction observed" = 5 proj / 848u, all already labelled Under Construction). But only **8 carry
the Under-Construction label** — 15 active projects are labelled Permitted/Entitled/In Review → the map ~2.5x
undercounts activity. NOT mass-flipping (permit≠crews-on-site; the 2800 Telegraph lesson). Count MISSES 2800 Telegraph
itself (its demo permit not yet ingested) → true active ≥22; the stale CPRA feed is the limiter.

### 2026-08-27 — BLOCK HEADROOM model built (`scripts/block_headroom.py`)
Maximum housing headroom by census block = max units ADDABLE to existing housing (zoning-envelope
ceiling, NOT a production forecast — feasibility is separate/calibration-dominated). Foundation:
`development_potential` (per-zone caps + `middle_housing_eligible`) + `parcel_zones` (APN→zone) +
lot area from `parcels.the_geom` (LotSize is empty post-refresh, only 73/29k) + UseCode for existing
units/parcel (1xxx→1, 2xxx→2) + `berkeley_blocks_2020.geojson` existing units. **KEY CORRECTION:** the
Middle Housing Ordinance (7,978-N.S., eff 2026-11-01) is a **FLAT PER-LOT CAP — up to 8 units by-right,
12 w/ density bonus — NOT a lot-size-scaling density** (verified vs ordinance + city/BuildABetterBerkeley
explainers 2026-08-27). The linear 8-per-5000sf reading (from block_density_index's du/ac) FABRICATED
1,302 units on an 18-ac R-2 parcel; the flat cap holds every lot ≤8 (max single-block MH headroom now
866, was 20,618). **APN join = parse the APN STRING (98.6%), NOT digits-zfill (0%) or the NULL-prone
PARCEL column (3,025 null).** RESULTS (citywide addable): **MH by-right (solid) 104,866; MH+bonus
166,622; height-governed corridor 205,928 (SOFT — assumption-driven + inflated by UC's 53,378 [exempt]
and West-Berkeley industrial); total ~311k** vs 52,278 existing. **Elmwood: 4,804 existing → +12,755
MH by-right (~2.65×), +8,293 corridor.** Outputs `data/reference/block_headroom.csv` (1,522 blocks) +
`neighborhood_headroom.csv`. Lead with MH-by-right (ordinance-grounded); corridor is a soft upper bound.
**MAP built** `scripts/gen_headroom_map.py` → `docs/maps/headroom.html` + `headroom_data.json` (MapLibre,
house stack; 4 metric toggles, block popups, district ranking panel, affordability panel). UI-first init
(control panel renders independent of basemap tiles); verified UI + choropleth render (sandbox slow on
external CARTO tiles = production-parity w/ bond_incidence). **FINDINGS for John's Elmwood argument:**
(1) **Citywide could ~TRIPLE** under MH by-right: 52,278 → 157,144 (3.01×); **Elmwood 3.66×** (more than
triples). (2) **ADU-per-block claim CORRECTED**: Elmwood is **3rd (0.99/block)**, behind Terrace View
(1.47, but 0 MH headroom, hillside) + Northbrae (1.02) — but co-LEADS among large flatland districts with
real MH capacity. (3) MH total headroom rank: South Berkeley (22,181) > Central (15,234) > **Elmwood
(12,755)**; Elmwood's edge = strongest COMBO of demonstrated ADU appetite + capacity. Affordability
caveat stands (by-right MH = market-rate on-site; fee-not-units). Map NOT deployed (John's call).
NOT committed yet (John reviewing the model/assumptions).

### 2026-08-27 — Rent Board registry has NO public bulk endpoint (CPRA #26-2375 IS the route)
Exhaustive search for a live bulk source of the full Rent Board registry (~40k registered units w/ APN) — **none exists.**
Swept the on-prem ArcGIS `gis.cityofberkeley.info` (all 33 services — no rent layer); ArcGIS Online public search (empty);
ArcGIS Hub domains (don't exist). **Re-examined Accela (John's steer)**: Berkeley's ACA modules are Building, Planning,
Licenses, Public Works, Enforcement (+ a Short-Term-Rental zoning permit under Planning) — the ONLY rent-related record
type is the landlord **business license** ("Rental of Real Property," 3,379 recs w/ unit counts, prefix `BL`, which we
already have). **The long-term Rent Board registry is NOT in Accela** — Berkeley explicitly moved it to a separate system
called **Slate** (the `rentregistry.cityofberkeley.info` app; backend `rentregistry-api.cityofberkeley.info`, APPID `myFD`),
which is **single-property-lookup only** (no bulk export, no bulk feature layer in its JS bundles). Berkeley is the
Socrata exception among Accela cities — but Socrata still doesn't carry this (and is banned: John — no Berkeley data).
The repo's `rent_control` table (berkeley.db,
1,098 rows / **139 distinct parcels**) is an ORPHANED partial with no source URL anywhere in the repo, and this copy has
**no numeric unit-count column** (only `Unit_Address` text) — so RC-units-per-parcel can't be computed from it at all.
**→ CPRA #26-2375 is the only path to the full registry** (already pending). `neighborhood_density_augmented.csv`'s
`rc_units_per_parcel_PARTIAL` is a placeholder (currently 0/NaN) until that CPRA returns. The **rental** column in that
table (14,078 units, 3,137 parcels) is license-derived (`data/license_snapshots/`, busdesc "RES. RENTAL - N UNITS") and
is the usable rental-coverage proxy meanwhile. See memory [[no-socrata-for-berkeley]].

## ✅ FIXED (2026-08-13) — ghost_units.py multi-match bug (root cause: condo/stacked parcels)
**Root cause:** condos = many APN records sharing ONE footprint (3109 College: 7 APNs, 6 dup-geoms), so a
secondary-address point matched up to **66 parcels** — inflating counts and mis-flagging assessed condos as
undercounts. **Fix (committed):** restrict the point→parcel join to LOW-DENSITY RESIDENTIAL parcels (UseCode
1xxx SFR / 2xxx duplex — structurally excludes condos/apartments/commercial) + dedup each address to one
parcel. **Verified:** condo 3109 College gone; sample now 53 DISTINCT real parcels; 2811 still = assessed_multiunit.
**CORRECTED NUMBERS (these supersede the inflated 849/120):**
- Elmwood: **216 low-density-residential parcels carry 363 secondary-unit addresses → 53 assessor-undercount** +
  163 assessed-multiunit (68 registered rentals).
- Citywide: **2,227 parcels / 4,108 addresses → 444 assessor-undercount** + 1,783 assessed-multiunit.
- (The 601 Elmwood / 7,260 citywide figure = ALL secondary addresses incl. condos/apartments; the 363/216 is
  the ghost-relevant low-density-residential subset.)
- **STILL PROVISIONAL** until CIC ground-truths a sample: a letter-suffix address is a strong-but-imperfect
  unit proxy (e.g. 2723 Ashby A-D could be a legal multi-unit on a duplex-coded parcel). Lead with the count as
  CANDIDATES.
- **NEXT:** (1) ground-truth ~6 via CIC (false-positive rate); (2) verify `docs/maps/elmwood_hidden_units_map.html`
  in preview; (3) JN-M "Ghost units" reveal section (zoning-says ↔ actual toggle) + assessor-undercount coloring.

## 2026-08-13 (later) — 👻 GHOST-UNIT DETECTOR built + calibrated (RPP address layer = the breakthrough)
**The unit that's unpermitted/unlicensed still gets a city ADDRESS.** `RPP_Addresses` (Berkeley ArcGIS,
curl-accessible) carries secondary-unit addresses (½ / letter / rear / cottage) — the master inventory of
units-on-the-ground that permits + licenses + Rent Board miss. `scripts/ghost_units.py` (rewritten) joins it
to the assessor + license + rent-board data and labels each parcel: **ELMWOOD 370 parcels w/ a secondary-unit
address (849 addrs) → 120 assessor-undercount + 250 assessed-multiunit (~139 unregistered); CITYWIDE 3,919
parcels / 10,607 addrs → 1,101 undercount + 2,818 assessed-multiunit.** CALIBRATED: 2811 Benvenue =
assessed_multiunit (assessor=2, has 2811½ address, NOT a registered rental) — correcting the earlier
'invisible to all six' overclaim: the cottage is unpermitted+unlicensed but ASSESSED+ADDRESSED. Layer saved
`data/reference/berkeley_secondary_unit_addresses.geojson` (~7,260 citywide). CAVEAT: a secondary ADDRESS is a
strong-but-imperfect proxy for a dwelling unit (some letter-suffixes = commercial/legit multiunit) — the
`assessor_undercount` class is the sharpest signal; treat counts as candidates. Benvenue permit pilot (577
records via CIC, `data/raw/benvenue_permits_2026-08-13.csv`) through the classifier: only 6 real ADUs, ~+4 net
/30yr — permits are a FLOOR. **QUEUED (John's ordered list):** Rent Board CPRA (drafted, submit) → website +
JN-M map updates surfacing ghost units → Datasette queries for the unit categories → JN-curriculum update
(findings-from-unexpected-places, data-journalist tips). Memory: swap dipping ~500-790M — hold heavy geopandas/
Playwright for fresh passes.

## 2026-08-13 — 🏘️ Elmwood-District boundary (official) into JN-M + Accela address adapter written
**Argument sharpened with the city's OWN boundaries** (Berkeley ArcGIS org, curl-accessible — `Neighborhoods`
layer 8, `BID_Elmwood`; preserved to `data/reference/berkeley_neighborhoods.geojson` + `berkeley_bid_elmwood.geojson`):
**Elmwood District = 12.8 du/ac = 1.85× non-student Berkeley (6.9); 69% of its blocks beat the non-student
median.** The commercial strip the CZU height-change targets = **5.3-acre BID** vs the 376-ac residential
neighborhood → the residential path (apartments, SF→rental conversions, ADUs, Middle Housing) dwarfs the
commercial rezone. **Honest bound: 69% (supermajority), NOT "every block."** Folded into JN-M (new "Elmwood
District" section + `elmwood_district_mask`/`nonstudent_mask`/`bid_commercial_acres` in block_density_index.py;
baseline `_mh.json` now 19 figures; notebook executes clean, gate PASS). NOTE: my earlier hand-drawn box gave
7.8 (diluted by hill-edge/Claremont) — the official boundary is the right one.
**Accela ADDRESS ADAPTER written** — `experiments/accela_scrape/harvest_address.py` (drives ACA General Search
by street-no/street-name, reuses the harvester's result-parse + pagination; candidate address selectors +
`--headful --debug-dir` for the first live selector-confirm; `--storage-state` for John's login on
Licenses/RHSP). Syntax-OK, NOT yet live-run. **NEXT:** (1) live shakeout of the adapter on Benvenue (John logs
in for licenses/RHSP; public Building search needs no login) → validate 2811/2822; (2) John submits the Raimi
CPRA (`notes/2026-08-12_cpra_corridors_parcel_gis.md`) for College=Elmwood parcel data; (3) `Berkeley_Graded_Neighborhoods`
(HOLC redlining grades) available for the exclusionary-history half of the argument.

## 2026-08-12 (later 2) — 🕵️ ADU-UNDERCOUNT DISCOVERY (Benvenue) + Accela harvest scoped; JN-M guardrail
**Load-bearing data-quality finding.** Measuring recent housing from assessor **YearBuilt is a definitional
error** — an ADU adds a unit without changing the building's year, so YearBuilt counts new *structures* not
new *units* (an in-chat pass wrongly called Elmwood "frozen — 3 units since 1995"; corrected). **Ground truth
2811/2822 Benvenue** (owner built 2 ADUs, holds a rental license, had an RHSP inspection + paid a fee):
**SIX datasets miss all of it** — assessor YearBuilt (blind), assessor Units (2822=1), business licenses
(13,004, absent), our 2018+ ADU cohort (absent), v4 events (absent), Rent Board `rent_control` (1,098 rows,
absent). All the records exist — in **Accela ACA**. **Correct temporal metric = `permitted_units_added`**
(ADU building-permit event from Accela), NEVER YearBuilt. **JN-M guardrail section added** (retires the
YearBuilt framing; executes clean, gate PASS). **Accela ADU harvest SCOPED** — `notes/2026-08-12_accela_benvenue_adu_harvest_scope.md`
(Benvenue block ~50 parcels, 3 record classes: building permits + rental licenses + RHSP inspections/fees;
validates iff 2811 & 2822 light up; then scales to all ~1,356 Elmwood parcels). Also this session: assessor
**TaxParcel** pulled from the Berkeley ArcGIS org (curl-accessible, YearBuilt/Units/Beds/LotSize per parcel;
`scratch/2026-08-12/taxparcels.geojson`) — the temporal + MH-ceiling analysis ran on it (Elmwood MH residential
headroom ~5,300 units, ~20× the commercial-strip upzoning; those numbers are ad-hoc in scratch, NOT yet in JN-M).
**QUEUED / NEXT SESSION:** (1) RUN the Benvenue Accela pilot — **John logs into ACA**, check swap first
(Playwright); (2) consolidate the TaxParcel temporal + MH-ceiling analysis into JN-M as a committed section;
(3) reconcile assessor Units (85k) vs Census (52k) discrepancy.

## 2026-08-12 (later) — 🔥 JN-M reframed to MIDDLE HOUSING + fire-exemption overlay (hypothesis disproved)
**Corrected a stale-regime error (John caught it):** benchmarked against defunct R-1..R-4 du/ac caps when the
**Middle Housing Ordinance 7,978-N.S. (eff. Nov 1 2025)** superseded them — **8 units by-right / 5,000 sf
residential lot (~70 du/ac)**, everywhere residential except high fire-hazard hills. JN-M now benchmarks vs
the **MH allowance** (College–Elmwood 15 du/ac = **~22% of MH**, was mis-framed "57% of R-2A cap"); existing-
density finding unchanged (regime-independent). **§2 fire overlay** (Berkeley Hill/Fire Zones from the city
**ArcGIS org — curl-accessible, NOT Socrata**; `data/reference/berkeley_fire_hill_zones.geojson`): **College–
Elmwood 0/44 blocks in the fire-hazard zone → both sides fully MH-eligible; the East-side ~4× ADU cluster is
NOT a fire-exemption artifact** (hypothesis tested + rejected). ~24% of city blocks (hills) are MH-exempt;
density corridors all sit outside it. New baseline `_mh.json` (15 figures incl. fire). Commits: 72891b7 (MH
reframe) + this. **OPEN Q:** why ADUs concentrate East-of-College (larger SF lots? owner-builder?). Memory
note: swap hit 750M-free (near the earlier crash); cleared 783M of re-downloadable Census raw from scratch.

## 2026-08-12 — 🏙️ CORRIDOR DENSITY CONSOLIDATED → JN-M (committed) + Accela-not-Socrata zoning route
**The corridor housing-density investigation is now a committed, re-runnable notebook.** JN-M
(`notebooks/v4/JN-M_corridor_density.ipynb`, generator `scripts/v4/build_jn_m.py`, core
`scripts/block_density_index.py`) — executes clean, baseline-gated (`data/baselines/corridor_density_baseline_2026-08-12.json`,
11 figures, derive-not-hardcode). **Finding:** College–Elmwood (Dwight→Alcatraz) ≈ **15 du/land-acre = 2.2×
citywide median**, > University commercial corridor (6.0); College **East side** (fire-evac low-zoned) has
**~4× the West's ADU rate**. Existing stock = **Census 2020 PL** (downloaded 76 MB — keyless API dead; parse
verified vs Berkeley pop 124,321) on TIGER2020 blocks; adds = ADU cohort. Corridors cut at the city's own
boundaries (College=Dwight→Alcatraz per the **CZU**; north-of-Dwight College is campus/institutional, so
College=Elmwood). Committed data: `berkeley_blocks_2020.geojson` (1,522 blocks), `block_density_index.csv`,
`berkeley_block_census_2020.csv`. CZU zoning extract → `docs/audit/2026-08-12_czu_zoning_extract.md`; full
writeup → `docs/audit/2026-08-12_corridor_density_investigation.md`. Viz (choropleth, comparison, vs-zoned,
**3D extruded-density KML**) in `scratch/2026-08-12/`.
**KEY DATA-ROUTE DECISION (John):** Berkeley per-parcel **zoning is harvested via Accela ACA
(`aca-prod.accela.com/BERKELEY/`), NOT Socrata** — Socrata WAF-blocks this environment (IP-level 403). Zoning
is form-based (no du/ac cap for most districts; R-2A=26.4, R-1=8.7 exceptions) so "vs zoned" is du/ac for
R-1/R-2/R-2A + FAR/height for the rest (realized FAR needs building sqft — gap). **QUEUED:** Accela per-parcel
zoning harvest (our HARVESTER; John logs in) → parcel-exact "denser than zoned". CPRA for Raimi parcel GIS
drafted (`notes/2026-08-12_cpra_corridors_parcel_gis.md`).

## 2026-08-10 (later 2) — 👁️ `planning_applicant` MADE VISIBLE (explorer #spatial map popup) + #26-1972 follow-up SUBMITTED
**UI:** added an "Applicant: …" line to the explorer's `#spatial` map popup (`docs/explorer.js` colorMapBy,
mirroring the `vliInfo`/`dbInfo` idiom; shown only for the 81 projects that have it). **VERIFIED** (own static
server on :8777, browser pane): explorer.js `node --check` OK, page loads with ZERO console errors, and the
exact popup line renders for all 81 populated projects (reproduced via getField against live DATA). Rendered-
popup screenshot NOT captured — browser pane returned a 0×0 viewport + the map lazy-inits through the site's
tab machinery; functional proof stands. **SCOPE NOTE — TWO maps:** explorer.html's `#spatial` tab (explorer.js,
fed by explorer_data.js) NOW shows it; the standalone `docs/map.html` is a SEPARATE Datasette-backed map
(`berkeley-housing.fly.dev`, selects only 7 cols) that does NOT load explorer.js — surfacing there needs a
Datasette refresh + its own popup/SQL edit (queued, not done). **CPRA:** John SUBMITTED the #26-1972 follow-up
via NextRequest (the blank-fields either/or). **NOT YET DEPLOYED** — all on `dev`; push dev→main is John's.

## 2026-08-10 (later) — 🌐 `planning_applicant` WIRED INTO EXPLORER EXPORT (data live, UI pending)
**`export_explorer_data_v2.py`** now selects `planning_applicant` from `v_projects_flat` and emits it per
project (two edits: the v_projects_flat query + the output dict, right after `developer`, with a comment that
it's the filing-agent role, never an overwrite). Regenerated `docs/explorer_data_v2_working.js` → **drift
check vs the Jul-15 served file: 895 projects, 0 adds/drops, ZERO non-planning_applicant field changes** (the
ONLY difference is the added field, 81 populated) → promoted (copy) to the served `docs/explorer_data.js`
(homepage's explorer.html loads THIS; explorer_v2.html loads the working file — both now carry the field;
served==working). **DATA is live; the UI does NOT render it yet** — explorer.html uses `developer` only for
its charts/tables; showing `planning_applicant` needs a separate front-end edit (project-detail panel/table).
Backup of pre-run served file: `scratch/2026-08-09/explorer_data.js.pre`.

## 2026-08-10 — ✅ GATED WRITE: `planning_applicant` surfaced in `v_projects_flat` (serving view)
**Added `planning_applicant` as the LAST column of `v_projects_flat`** (the serving view feeding APR +
explorer) — a `GROUP_CONCAT(DISTINCT a.applicant_name)` correlated subquery over the new side table, so it
stays **one-row-per-project** (the row-multiplication trap that would corrupt APR counts is structurally
avoided). Added LAST so no existing column index shifts (positional-access consumers unaffected). Snapshot
`keep_snapshot_2026-08-10_pre-planning-applicant-view.db` (integrity ok); guarded transactional DROP+CREATE
with verify-or-rollback — GUARDS: **rows 895→895 unchanged, existing 37 cols identical + planning_applicant
appended, developer still 39 unchanged, populated on 81 projects** — COMMIT → fresh fingerprint (integrity ok).
Original view SQL saved `scratch/2026-08-09/v_projects_flat_current.sql` (exact restore if ever needed).
NOTE: not yet in `export_explorer_data_v2.py` output (the explorer JSON) — surfacing on the SITE is a
separate export-script edit + regen, not done here.

## 2026-08-09 (later) — ✅ GATED WRITE: `project_planning_applicant` side table (applicant≠developer)
**New additive side table** enriching v2 with the #26-1972 planning-log applicant names — **NOT** an
overwrite of `developer` (applicant = filing agent/owner-of-record, a DIFFERENT role; the 8 conflicts
proved it — v2 `developer`='Panoramic Interests' vs log applicant='Austin Springer'/'Isaiah Stackhouse',
the repeat permit-expediters). Snapshot `keep_snapshot_2026-08-09_pre-planning-applicant.db` (integrity ok);
read-only preview → John go-ahead → transactional write (per-row rowcount==1, count==107, 0 orphan FKs,
COMMIT) → fresh-connection fingerprint (integrity ok, developer still 39/895 UNCHANGED). **107 rows → 81
projects** (73 with an empty developer = net-new intel; 8 developer-already-set, applicant kept alongside via
`developer_at_load` provenance; multi-app-per-project preserved). Source stamp
`cpra_26-1972_master_permits_log_2026-08-09`. Reversible (DROP TABLE). Exact rows:
`scratch/2026-08-09/planning_applicant_INSERT.csv`. **The 339 unmatched planning-log records (the 2025
ADU/infill pipeline tail) stay in `data/processed/planning_pipeline_2025.csv` only — not projects, so not in
this table.** NOTE: not yet surfaced in `v_projects_flat`/explorer (a JOIN/agg is a separate decision).

## 2026-08-09 — 📥 CPRA #26-1972 RESPONSE ("2026 Master Permits Log") — RESPONSIVE-BUT-HOLLOW
**The City's response to Request 2 / item 1 of the mayor-prep CPRA I drafted (`notes/2026-07-03_cpra_draft_2026_refresh.md`)**
landed via NextRequest (S3 path `.../26-1972/...`). It is the Planning Dept's **internal staff tracking
spreadsheet** — `scratch/2026-08-09/master_permits_log.xlsx`, 9 sheets, 487 applications (452 addressed,
451 applicant-named). **VERIFIED live (not memory):** the City filled the 6 fields it maintains by hand —
Application #, Site Address, Applicant, Description, Date Received, Assigned Planner (93–100% populated) —
and left **every structured field the request specifically named BLANK: Date Deemed Complete 0/158, New/
Total/Demolished Units 0/158, Streamlining pathway (SB9/35, AB2011) 0/158, BMR/VLI/density-bonus/Final-
Action/NOD 0.** VERDICT (stated to John, not over-claimed): **not a failure to respond** — right scope,
right record types, real data, ~on time — but a **responsive-and-hollow** record. Two readings, unresolved:
(A) the City doesn't MAINTAIN that data in queryable form → not a CPRA failure (can't compel record creation)
but the strongest evidence for the mayor-deck open-data ask; (B) the data lives in Accela and they gave the
hand-log instead → incomplete production, fixable with a narrow follow-up (deemed-complete DOES surface in
Accela Processing-Status hidden DOM — deck ask #2 — so lean (B) for that ONE field; units/BMR/pathway more
likely (A)). **Move: one-line follow-up to #26-1972** forcing the City to say which. **Data extracted (NOT a
DB write):** `data/processed/planning_pipeline_2025.csv` — the 2025 planning-application cohort (ADU/infill/
pre-app tail we don't model as projects); its 450 applicant names are genuinely-new intel for the sparse v2
`developer` field. NOTE: distinct from the Clariti CPRA **#26-2306** (filed 2026-08-09, still awaiting response).

## 2026-08-02..09 — 🏘️ ADU/MIDDLE-HOUSING COHORT: classifier v2 fix + APR-validated block counts
**The conversion-ADU undercount, diagnosed and fixed.** John caught a **circularity** (his per-block ADU
counts were a human re-read of the map I'd built from v2 — not independent). Broke it with the **HCD APR as
an external ORACLE** (`hcd_apr_mirror.db` table_a2, UNIT_CAT='ADU' → **842 distinct parcels**; oracle to
COMPARE against, NEVER merged in — merging would re-close the circle). Diagnosis: **46 conversion-ADUs were
coded alteration/net-0** (garage/basement→ADU), 27 regex-missed, 3 absent. **FIX (`4eb77df`):** added
`housing_rules.permit_role` **RULE 5.5** — an ADU *created* (new detached OR conversion) returns
`new_unit`/net-1 even when Work Type reads alteration/addition and the ADU flag is unset/dirty; classifier
hash **v1→v2** (`e122a6a6…`). **CONSEQUENCE (queued):** materialized v4 `event_classifications` are now
STALE under rules-v2 → **a full v4 re-classification is a QUEUED separate gated write.** Cohort derived
(`c5fce9b`, matcher tightened `4fc9fbe`): **850 ADUs geocoded** (vs APR 842/846 — within 4 citywide, ~93%
recall) + **26 of 27 Middle-Housing PLN records** (1 miss = 2336 MLK, genuine assessor gap). Middle housing =
**PLN records with "Middle Housing" in Description — NO `ZCMH` record type** ("ZCMH" is a project-name label).
Outputs: `data/processed/adu_mh_cohort.csv` → `kml/geometry/adu-middle-housing.kml` (2nd geometry layer; the
184-building skyline `kml/geometry/geometry.kml` deliberately omits ADUs). Scripts promoted:
`scripts/adu_mh_cohort.py`, `scripts/gen_adu_middle_housing.py`, `scripts/adu_by_block.py`,
`scripts/compare_geometry.py`. **Block-level parity is capped by geocoding precision** (berkeley.db parcel
centroids vs the APR's own points), NOT by classification.

## 2026-07-22 — 📐 2587 TELEGRAPH (Gilbane "Pique") ENTITLEMENT PLAN SETS HARVESTED → R2 + gated write
**5 entitlement plan sets (334 MB) harvested from the PUBLIC ACA portal** (ZP2023-0068 ×2, ZP2024-0170
×2, DRCP2023-0009 ×1) → R2 → **gated stub-UPDATE of docs 157/163/186/207/210** (snapshot
`keep_snapshot_2026-07-22_pre-2587tel-b04602-harvest.db`; per-row rowcount==1, integrity ok, fresh
fingerprint; **162→167 r2-docs**). **DEDUP FOUND: doc 163 (2023-09-13 Revised) == doc 186 (2023-12-21
DRC ATT1) are BYTE-IDENTICAL** (same sha 7dd7e83f9d — architect submitted the same drawings to ZP and
DRC) → one R2 object, both rows reference it. **KEY FINDING: the B2024-04602 CONSTRUCTION set is NOT on
public ACA** — harvester loaded the building record fine (via date_range href, ZP gate bypassed — the tool
DOES do both record types) but the attachment grid read 0 rows; building-permit plans need authenticated
access (CIC/CPRA), not the public harvester. The 5 entitlement sets are the same building's design at
entitlement stage. Runners: scratch/2026-07-21/harvest_2587_{entitlement,drc}.py. **QUEUED:** Valiance
new-build plan sets (2298 Durant proj26 4/38 on R2; 2538 Durant proj139 0/28) — publicly harvestable same way.

## 2026-07-16 (later 2) — 📋 ZAB-PACKET PASS LANDED (plans for 2655 Shattuck + 2037 Durant via City packets)
**6 ZAB staff-report+attachments packets** fetched from berkeleyca.gov (content-verified, not
filename-trusted: sheet-number + large-format-page scans decided which contain plans) → R2
`zab_packets/` 6/6 ok → gated write **6 INSERTs, document_type_id=4 zab_packet, source_url =
the City PDF** (snapshot `keep_snapshot_2026-07-16_pre-zab-packet-documents.db`; doc ids →2249;
**162 r2-docs**; mirror refreshed). **Plans obtained: proj18 2655 Shattuck (148p, 54 large sheets),
proj123 2037 Durant (160p, 42 large sheets), proj42 1740 University (reduced A-set inline).**
Staff-report-only (City posted no plans; DRC/LPC packets checked — also none): proj28 Ellsworth,
proj113 Kittredge (426p hearing record), proj128 Seventh. No-ZAB: proj132 Jaynes (staff-level SFR).
**QUEUED: Acheson 2013 packet via records.cityofberkeley.info** (pre-migration era). Manifest:
scratch/2026-07-15/zab_packet_manifest.csv.

## 2026-07-16 (later) — 🔎 proj38 TINY-PDF RECHECK: the CITY's portal serves a WRONG BLOB
Re-download of ZP2022-0021's "2.A-H ZONING PLANS" slot (grid: 74.24 MB) returned **byte-identical**
185KB both attempts (sha 8c0f7318…) → consistent post-retry = real finding. The served file is a
**4-page Testing Engineers Inc. special-inspection cover letter for 1526 RUSSELL ST (Horng
Residence, B2021-02353)** — a different project entirely: a **blob mixup inside the City's Accela
document store** (attachment metadata says Dwight plans; served bytes are another record's
inspection letter). NOT a harvester defect. Adjudication: stays EXCLUDED from documents; the
CURRENT 2.A-H plans are already shelved (2.A-H_250325 entitlement set, 180MB, landed tranche 3) —
only the historical 2022-08-30 RESUB version is unobtainable via the portal. Evidence copy:
scratch/2026-07-15/proj38_wrong-blob_served-for-2.A-H-slot_ZP2022-0021.pdf. Optional: report the
mixup to the City (John's call — also a journalism-grade data-integrity anecdote: what else does
the portal mis-serve?).

## 2026-07-16 — 📐 TRANCHE 3 LANDED via ZP-DISCOVERY (5 more majors get their plans; engine bug fixed)
**ZP-discovery pass ran LOCALLY** — no live scrape: scanned the citywide date_range **Planning
backfill** (2015–2025) by normalized address for the 13 doc-less waiting-room majors; found
operative ZP/DRCF/DRCP/PLN records for ALL 13 (saved scratch/2026-07-15/zp_discovery_docless.json).
**Findings:** proj1 1750 Sacramento (739u) is an **AB 2011 ministerial** application (PLN records,
no ZP — why the parcel manifest missed it); Acheson's only planning record = a 2018 Zoning Research
Letter. **Tranche 3** (26 records, ≤3/project): **29 staged → 28 landed on R2 + gated write**
(3 stub UPDATEs ids 49/54/68 + 25 INSERTs; snapshot `keep_snapshot_2026-07-16_pre-planset-t3-
documents.db`; doc ids →2243; **156 r2-docs**; mirror refreshed). New shelves: **proj1 6 files/412MiB
(the AB 2011 set)**, proj38 2449 Dwight 6/346MiB, proj127 2820 San Pablo 8/309MiB, proj130 1048
Keith 7/45MiB, proj124 2442 Haste 1/103MiB. **ENGINE BUG FOUND+FIXED in place** (harvest_plansets.py):
batch-dedup `os.remove(dest)` deleted a PREVIOUSLY-STAGED file when a sibling record re-served the
same attachment under the same filename (save_as overwrote dest, dedup then removed it — 2449
Dwight's DRC Item-6b pair); guard = `_STAGED_PATHS` set, never remove a staged path. The 2 lost
files were re-harvested (state surgery on DRCF2026-0001), same sha256s. **QUEUED:** proj38's
SIZE-DEV suspect (0.2MiB staged vs 74MB grid — valid-but-tiny PDF, likely a preview rendition;
excluded from upload, needs CIC/one-off recheck); 8 projects' records carried NO plan sets
(proj18/28/42/113/123/128/132/178) — their plans likely live in ZAB agenda packets or pre-2015
records; Acheson research letter had no attachments.

## 2026-07-15 (later) — 📐 TRANCHE 2 LANDED + SWEEP-MANIFEST EXHAUSTED (plan sets live on ZP records)
**Tranche 2** (all 21 remaining sweep-manifest records of the 5 still-doc-less waiting-room majors,
any record type): **3 plan sets staged & landed — all from proj126 2427 San Pablo ZP2022-0115**
(2022-09-16 RESUB 22.7MiB/p45, 2022-12-05 RESUB 171.1MiB/**p1606** full set, 2024-07-11 ZAB plans
14.1MiB/p42) → R2 3/3 ok → gated write 3 INSERTs (snapshot `keep_snapshot_2026-07-15_pre-planset-
t2-documents.db`; doc ids →2218; 128 r2-docs) → mirror refreshed. **STRUCTURAL FINDING: all 20
B-records (incl. Acheson's 9 B2015-02995 REV/DEF subs) = NO-PLANSETS — Berkeley attaches plan sets
to ZONING (ZP) records, NOT building (B) records.** The 751-record sweep manifest is EXHAUSTED for
waiting-room plan sets; remaining doc-less projects (proj1 1750 Sacramento 739u, proj178 Acheson,
proj18, proj123, proj38…) have NO ZP records in it → **NEXT: fresh ZP-discovery pass at their
parcels** (new record discovery, not more manifest tranches). Tranche-1 staging PDFs deleted from
/tmp after 50/50 sha-in-DB verification (disk was 99%). Manifests: scratch/2026-07-15/tranche{1,2}_manifest.csv.

## 2026-07-15 — 📐 PLAN-SET TRANCHE 1 LANDED (R2 + documents write; reporters' shelf grew 50 PDFs)
**Tranche-1 plan-set sweep is IN THE RECORD** (John's go): 50 architect plan sets / 2.20 GB across
**10 waiting-room majors** uploaded to R2 (`architect_plans/`, 50/50 ok, 0 errors; public URL
spot-verified 200) → **gated documents write** (snapshot `keep_snapshot_2026-07-15_pre-planset-
documents.db`): **13 stub UPDATEs** (proj149 2198 San Pablo ×8, proj156 2550 Shattuck ×5 — pre-
existing rows now carry r2_url+sha256) + **37 INSERTs** (doc ids →2215; type 2 plan_set), per-row
rowcount asserts, 50 distinct sha256 verified in-transaction, integrity ok. Shelf by project:
2136 San Pablo 8, 2198 San Pablo 8, 2065 Kittredge 8, 2128 Oxford 7, 2550 Shattuck 5, 2015 Blake 5,
2425 Durant 3, 2462 Bancroft 3, 2530 Bancroft 2, 2680 Bancroft 1. **Public mirror refreshed**
(docs/data/berkeley_housing_v2_public.db = cp of canonical; 125 r2-docs total). 8 manifest rows were
NO-PLANSETS (proj113/123/140/18/28/34 records with no qualifying PDF). Manifest:
scratch/2026-07-15/tranche1_manifest.csv. **NEXT:** remaining sweep tranches (751-record manifest at
scratch/2026-07-15/planset_sweep_manifest.json, ~700 records unharvested); reporters.html gained a
Datasette-timeout FAQ (4c546e2).

## 2026-07-14 (later) — 🔍 INSPECTIONS PASS + SUBSIDIARY ADJUDICATION (the states got REAL)
**Adjudication reversed the queued 'reclassification':** the 4 suspect subsidiary permits were
CORRECTLY classified (water heater/$0, seismic retrofit, $690 window, repairs) — the bug was the
any-BP-event fallback counting majors as permitted on TRADES permits. Harvest-verified (full
2015-2026 + parcel variants): **2427 San Pablo, 2680 Bancroft, 2441 Le Conte NEVER FILED a primary
BP**; 2138 Kittredge = phased mid-permitting (demo issued B2024-06135, Phase I approved-w/cond,
Phase 2 expired). Cascade (722ea18, deployed): JN-K first-BP rule +subsidiary filter → baseline
APPENDED 2026-07-14 (permitted 37→33, entitled 59→58, gate PASS); deck Sankey 58→33; Gantt B 8 rows;
pipeline-state waiting room 33proj/**5,111u**; intake-median prose 84→113. **INSPECTIONS PASS**
(committed, undeployed): all 23 primary permits of states 3/4 harvested (full histories, retry rule
honored): **16/19 projects ACTIVE** (2403 SP inspected TODAY; 2538 Durant 453 insp; 1598 University
698; 2902 Adeline 211; 1701 SP 298), **2 IDLE-EVER (2317 Channing 22u, 1740 San Pablo 54u — permits
issued, ZERO inspections)**, 1 stale (1716 Seventh). Page states corrected: permit-idle 11/87u→3/78u,
building 8/661→16/670; last-inspection column added; overlay = data/processed/
inspection_activity_2026-07-14.json (evidence artifact). ALSO: 2700 Shattuck timeline pulled for
John (deemed complete 2024-10-10, ~21mo in consideration, no decision; portal-vs-v2 filed-date
discrepancy noted). NEXT harvester passes offered: entitlement-expiration (waiting room countdown),
live filing check, payments tab.

## 2026-07-14 — ⏳ PIPELINE-STATE VIEW LIVE-READY + HOME REORG (redesign phase 1)
**Site redesign started** (proposal notes/2026-07-10_site_redesign_proposal.md): v1-era home text
ARCHIVED to technical-archive-2026.html (reverification banner; John: only TEXT was meant — old
notebook table went along, restore if asked); home top = Mayor badge ("State of Our Housing
mid-July 2026", 1.35rem) + Audit/Curriculum/Explorer button row + grow-sentence as italic.
**NEW VIEW: docs/pipeline-state.html** (generator scripts/gen_pipeline_state_page.py — derives from
v2 at build time, GATE-CHECKED vs JN-K baseline): 80 applied (4,427u) / **29 entitled-waiting
(4,881u — THE WAITING ROOM)** / 30 permit-no-activity (408u) / 8 building (661u) / 703 complete
(3,693u) / 2 withdrawn; named registers w/ time-in-state (2131 University 13.0 yrs); 3 policy-lever
cards (modeled tags, per-state exposure). **ANCHOR CAUGHT: 4 majors (2427 San Pablo 78u, 2680
Bancroft 79u, 2138 Kittredge 73u, 2441 Le Conte 65u) whose ONLY building_permit_issued event is
SUBSIDIARY-classified** — suspect (their permit IS primary); any-permit-event rule used + disclosed;
**reclassification = queued gated write**. Deck also updated earlier: Clariti $5M open-API ask
(five asks), hidden-timeline fact, water 16 MGD/1.9 campus + 250-400mi mains + Hayward-fault line,
thick water arrow. NEXT (redesign): nav bar + trust chip; Players view (name-normalization first);
KML packages for John's Earth Studio flyby session; new home intro copy.

## 2026-07-10 (later⁵) — ✍️ GATED WRITE #4: 3030 Telegraph entitlement chain (harvester detail-pull)
**THE HARVESTER FINDING: Berkeley's portal renders the FULL workflow timeline (deemed-complete, CEQA,
staff decision, appeal, final) in HIDDEN display:none DOM rows on the Processing Status tab** — read
textContent, no clicks needed (scratch/2026-07-10/harvest_entitlement_status3.py; three failed
approaches first: inner_text skips hidden, accordion clicks postback-timeout). Pulled all 6 operative
ZPs; **5 of 6 already had their events in v2** — only proj150 was truly missing. Write #4 (snapshot
`keep_snapshot_2026-07-10_pre-3030tel-events.db`, 3 rows ids 4379-4381): ac 2023-02-24 + ent
2023-06-08 (staff) + 2023-06-30 (final, no appeal). proj141 2016 Ashby EXCLUDED — its "entitlements"
are PLAN-REVIEW statuses mis-mapped to entitlement_approved (data-quality queue). Explorer
republished (1 field). **JN-K baseline APPENDED** (`completion_anatomy_baseline_2026-07-10.json`:
ac coverage 43→44; intake median 84→113 — moved by the filed-MIN fix + new pair; consideration 410
unchanged); gate re-run PASS. Capped-MAX for entitled_date now CORRECT for all cases — John's call
whether to adopt. Also: 1598 University was APPEALED (council approved 2023-09-26) — story detail.

## 2026-07-10 (later⁴) — ⚖️ ENTITLED/APP_COMPLETE SEMANTICS DECIDED: stays MAX (evidence-closed)
Previewed all three candidate rules on the live data. **MIN disqualified**: grabs stale prior-project
events (3030 Telegraph entitlement 2017-02-17 vs its 2022 application). **Capped-at-first-BP MAX
disqualified**: v2 EVENT-COVERAGE GAPS (the real 2022 approval ZP2022-0170 was never ingested as an
event) make the cap fall through to the SAME stale 2017 event; also nulls app_complete where only a
mod record exists (2317 Channing). **MAX stands** = most recent real approval action; stage-ordering
consumers (JN-K monotonic(), deck generator) apply the mod-reconciliation rule downstream — the right
layer. **ROOT CAUSE QUEUED as a future gated write: ingest missing entitlement-approval events for
the ~7 mod-after-BP majors from the planning harvest** (3030 Telegraph ZP2022-0170 2022-12-02, 1598
University, 2538 Durant, 1752 Shattuck, 2587 Telegraph, 2016 Ashby, 2403 San Pablo). No DB/export
behavior changed; decision recorded in export comment + CLAUDE.md.

## 2026-07-10 (later³) — 📄 APR ARTIFACTS 2021-2026 REGENERATED (staged+diffed, then published)
generate_apr_v2 rerun for all six years → staging → per-file diff vs published BEFORE copying.
Every diff traced to gated writes #1-#3 (no unrelated drift): re-crediting (2000 Dwight →2022
pre-boundary; 3030 Telegraph →2023; 1367 University within-year refine) + backfilled filed/BP
dates on completed-major rows. 24 files updated. CLAUDE.md MIN note committed (`7e4fe3d`).

## 2026-07-10 (later²) — ✍️ GATED WRITE #3: bp_issued_date MAX→MIN — the RHNA cycle-flip trap CLOSED
**View fix EXECUTED** (John's go; snapshot `keep_snapshot_2026-07-10_pre-bp-min.db`; one rollback en
route — an inline `--` comment broke the view SQL; retried commentless): v_projects_flat.bp_issued_date
= MIN(non-subsidiary building_permit_issued). Preview→exact-set verify: **8 projects** (6 reporting-year
changes). **The documented trap specimen materialized: proj173 2000 Dwight first-BP 2022-04-18 —
PRE-boundary — no longer flips to 6th cycle on its 2023 revision.** Consistent w/ v4 RHNA bar (already
MIN). generate_apr_v2 reporting-year crediting now correct-by-view (next APR regeneration will reflect;
no published APR artifact regenerated yet — queued). Explorer regenerated+diffed (8 bp dates only,
no inactive-flag flips)+deployed. CLAUDE.md's bp-MAX warning is now historical (both filed_date and
bp_issued_date are MIN); CLAUDE.md edit queued as the deliberate canonical-fact change.

## 2026-07-10 (later) — ✍️ GATED WRITE #2: filed_date MAX→MIN (view + export); explorer republished
**View fix EXECUTED** (John's go; snapshot `keep_snapshot_2026-07-10_pre-filed-date-min.db`):
v_projects_flat.filed_date = MIN(application_submitted) (was MAX — the placeholder-shadow trap).
Consumers checked first (generate_apr_v2 + export only; MIN = more-correct APR semantics).
No-collateral verify: EXACTLY 7 projects moved (the 5 shadowed backfills + proj179 2352 Shattuck
2019-12→2018-06-28 + proj147 2300 Ellsworth 2024→2023-03-03). **Export had its OWN independent
MAX copy of the trap** (event_dates aggregation) — fixed via CASE scoped to application_submitted;
app_complete/entitled stay MAX (deliberate-decision queue). **Bonus: killed two NEGATIVE
processing_days** (proj154 -700d, proj179 -57d → 846/483). explorer_data.js regenerated + diffed
(7 projects only) + deployed. bp_issued_date still MAX in the view (RHNA rule uses events MIN;
view field change = separate gate). Earlier today: gated write #1 (14 events) + export republish
(6 projects) — the full loop harvest→adjudication→DB→site is closed.

## 2026-07-10 — ✍️ GATED v2 WRITE #1 (application-date backfill) + 'HARD CITY' SLIDE
**THE GATED WRITE (John's go): 14 project_events rows COMMITTED** (ids 4365-4378; snapshot
`keep_snapshot_2026-07-09_pre-appdate-backfill.db`; preview → transactional → verify-or-rollback ×2
(constraint vocab: precision='exact', source_type='document' not cpra_feed) → fresh-connection
fingerprint OK). 10 application_submitted (city_portal, ZP/PLN record numbers in summaries) + 4
building_permit_issued (document/CPRA). **Flat now shows 5 filed + 4 BP dates** (proj895 1500 San
Pablo 2015-03-02 etc.). ⚠ **FOUND: v_projects_flat.filed_date uses MAX(application_submitted)** —
same trap as the documented bp_issued_date MAX; 5 backfilled dates (proj136/150/96/137/154) are
recorded as evidence but SHADOWED by Jan-1 placeholder events until the view is fixed to MIN.
**PROPOSED (gated, John to approve): view fix filed_date MAX→MIN** (and consider bp_issued_date
MIN per the RHNA rule — check generate_apr_v2 consumers first). **'HARD CITY' SLIDE added**
(`c10d4b1`, deck now 19 sections): 2022 PMP (214.16 centerline mi = 21.76 arterial/36.99 collector/
155.41 residential; 448.73 lane-mi; 39.63M sqft; PCI 55); SSMP (~254 mi sewers, 7,200 manholes,
31,600 laterals, 6" VCP workhorse, 227 mi rehabbed since 1986); WMP 2011 Table 2-2 (6,156 ac;
streets 848 + sidewalks 182 ac = 17% public pavement; impervious Gilman 34% / Potter 55%);
asphalt ≈960k tons MODELED (4" avg depth, streets only). Citywide impervious % = NLCD pull queued.
PDFs mined via pypdf (WebFetch saves binary; pypdf extracts — the PMP/SSMP/WMP path).

## 2026-07-09 (later still) — 🎓 CURRICULUM LOOSE ENDS CLOSED (Shoshana-ready) + CO MAP
All three open polish items DONE (`f0d9d66`): (1) **R2 modules tarball re-uploaded + verified**
(was STALE: 3 outdated housing_rules files, permit_role.py MISSING; now matches repo; upload via
.env.r2 + .venv boto3 per upload_harvest_to_r2.py pattern). (2) **curriculum README created**
(notebooks/curriculum/README.md: Colab vs git-clone paths, sequence table, other-city pointer)
+ git-clone box on the course page. (3) **JN8_watch built** (scratch/2026-07-09/build_jn8.py):
the watcher coda — pinned mirror vs live CKAN diff; executed clean locally AND bare-dir Colab-sim;
live verdict NO-DRIFT since 2026-06-17. Bonus lesson baked in: the live portal RESPELLED
CO_EXTREMELY_INCOME_NDR since our snapshot (schema drift!) — tier columns now found by rule.
Curriculum = JN00 + JN0a-h + JN1-7 + JN8 (19 notebooks). ALSO earlier: **CO MAP slide**
(`3de31b1`, deployed): 4,005/4,229u (95%) located via 4-layer crosswalk (12-digit APN 2,047u →
10-digit condo-ization prefix 733u → v2 geocode 921u → situs+ordinal 304u); 224u/7 permits held
= the Acheson re-plat class; generator scratch/2026-07-09/gen_co_map.py (idempotent).

## 2026-07-09 (later) — 📓 JN-K COMMITTED (gate PASS) + 🟩 RHNA BAR RESTORED
**JN-K completion anatomy** (`scripts/v4/build_jn_k.py` → `notebooks/v4/JN-K_completion_anatomy.ipynb`,
`2528427`): consolidates the deck derivations — located 4,229 (ANCHORED to JN-E's co_completions,
dynamic not hardcoded), corridor 2,016u/94p vs fabric 2,213u/751p, size 3,382u/53p vs 847u/792p,
deemed-complete medians 84d/410d, funnel 87→59→37→25 (denied 0/withdrawn 1), 2025 gap +108
(+101 ours-only incl. 2 GROUP-LIVING bldgs 80u — "omits" not "wrong", sleeping-units definitional
caveat). Baseline `completion_anatomy_baseline_2026-07-09.json`; re-run gate PASS. 5 honesty rails
incl. count=v4/geometry=v2. **RHNA BAR RESTORED on explorer.html** (`a5eb6f7`) — the 2026-06-16
hold's restore condition (full city BP stream) is MET: v4 first-issuance ≥2022-06-30 = **1,959u/424
permits = 21.9%** of 8,934 (by yr: 340/533/595/489; floor — 2026 lags feed); HCD dashboard's own
credit 1,608u (18.0%, lags CY2025 APR) shown as dashed marker; tier split = HCD's accounting,
LABELED (feed has no affordability fields — we cannot tier independently); 9k-triage (6a4235b)
= the zero-missing-housing-permits evidence. Derivation scratch/2026-07-09/rhna_bar_derivation.py;
TODO fold into export_explorer_data_v2.py. ⚠ noted, unresolved: index.html's old APR-correction
table (263/245 "actual") is v1-era, contradicts v4 permit-level (489/595) — John to review.

## 2026-07-09 — 🎬 DECK REBUILT AS THE FULL DATA STORY (17 slides); v4-grounding correction; four-stage scheme
Deck grew title→one-breath→completions→two-streams→long-road×3→Sankey→original 1-9. (1) **Title slide:**
John's fact-check wording (permit-level, 2015-2026 building+zoning, County Assessor; "fees paid" HELD out
pending the CPRA — would contradict slide 6's modeled tag) + scope chart (82,065 records by filing year,
stacked Building/Planning). (2) **One-breath slide** (graphics: stat tiles, commute-tide arrows 62,113 in/
35,174 out — LEHD LODES 2022 block-level, scripts in scratch/2026-07-08/ — water pipe ~12 MGD = EBMUD 135 MGD
12-mo avg × 8.8% pop share; DOF E-5 Jan-2026 pop 127,654/units 55,521/GQ 21,609; IPEDS 13,422 UCB staff;
fall-2025 enrollment 46,151; DMV-by-ZIP ~63k vehicles; NEXT iterations: power + data flows). (3) **⚠️ THE
v2-SHORTCUT LESSON (John's correction, remember it):** first "what finished, where" slide used v2 project-level
(3,693u) because it had addresses — WRONG universe; the v4 fine count (audit 4,229) locates 100% from the
feed's OWN StreetName/Parcel-Number fields (845 permits). Corridor share corrected 55%→**47.7%/11.1%**
(the ~750 units v2 lacked were ALL fabric); slide 4 fixed to 48%/11% (Shattuck 590/San Pablo 513/University
407/Telegraph 150); scratch/2026-07-09/co_corridor_split_v4.py asserts vs baseline. **Count = v4, geometry =
v2, never swap.** (4) **DEEMED-COMPLETE EXISTS in v2** (`application_complete`, 159 events/68 projects,
city-portal detail pages; 43/91 majors): majors median filed→complete **84d**, complete→entitled **410d** —
the consideration stage is where time dies; deck Ask #2 sharpens to "publish it as a BULK FIELD". (5)
**Four-stage scheme built** (intake/consideration/waiting/construction): size-split slide (80% of units from
53 permits of 5+u; small stream = metronome 67-135u/yr; ours|city match note 836|828 720|716 715|708 600|492),
3 Gantt slides (A completed w/ dot-only rows, B under-construction incl. 1701 San Pablo's decade-gray,
C waiting room), Sankey (87 majors since 2013 → 59 entitled → 37 permitted → 25 completed; **denied 0,
withdrawn 1** — evidence-first rule: status-withdrawn WITH issued permit stays under-construction, 3 flagged
to stalled register). Generator: scratch/2026-07-09/gen_deck_slides.py (derive-don't-hardcode, re-runnable).
ALSO: AB2011 = 3 records/2 developments (NB BART + 1750 Sacramento); density-bonus ≈134 projects/210 records
(text-citation floors, scratch/2026-07-08/law_citations.py); ADU claims verified (3.0d median exact, 2,881
exact, 2,112 completions by CO-year on deck slide "removes discretion"). Preview server: .claude/launch.json
(gitignored) port 8765. NEXT: financial deck (fee-ledger CPRA = critical path); Fresno ACA probe + slide-5
ground-floor check (CIC queue); planning-harvest backfill of A-row application dates; CO map via payload APNs.

## 2026-07-08 (later) — 🚀 SITE DEPLOYED ×5 (dev→main→push, John's call each); ADU curve on deck; PL page
All of today's work is LIVE on berkeleybuild.com (main == dev == `4e58b66`). (1) **Home page:**
Report-to-the-Mayor badge (navy/gold pill, 80% width) above the videos → `mayor-briefing-2026-07.html`;
Reading box moved below videos; hero subhead in matching badge style ("grow and innovate…stronger
critical infrastructure"). (2) **Deck slide 1: ADU completion curve** (gold SVG columns) —
**2,112 ADUs completed by CO/permit-final year 2018-25** (17/50/57/73/173/464/643/635; 83% in
2023-25; 767 issued-not-yet-finaled), derived read-only from v4, scripts in `scratch/2026-07-08/`.
Verified same-day: 3-day ADU median (3.0d, 32% same-day) + 2,881 cohort EXACT (classifier hash
matches baseline); John-phrasing caveats: "issued since 2018-01-01" strictly = 2,857; ~2.5% of
cohort is ancillary (garage demos) → "ADU-associated" is the safe public verb. (3) **Possibility
Lab test page** (`docs/possibility-lab-test.html`, linked from deck title slide via gold
"PL Multi-City Open Data APR Test" badge) + note to Laura/Amy/Lindsay
(`notes/2026-07-08_possibility_lab_note.md`): the JN1→JN6b curriculum as an any-city APR builder.
**City data-doors LIVE-VERIFIED 2026-07-08:** SF DataSF API 1,291,721 rows w/ units+ADU fields
(easiest); Fresno = Accela ACA (harvester applies; download-vs-pagination needs a CIC probe,
queued); Delano = SmartGov, no bulk export → CPRA is the path; HCD A2 oracle carries all four
cities per-year 2018-25 (Fresno ~2k rows/yr, Delano ~55-160, Berkeley ~230-260). NEXT (unchanged
+ new): detailed financial deck (fee-ledger CPRA = critical path — SEND the drafted NextRequest
CPRAs); CIC queue adds the Fresno ACA probe alongside the slide-5 ground-floor check.

## 2026-07-08 — ✅ MAYOR MEETING DELIVERED; deck VERIFIED-STILL-ACCURATE; deck STAYS for the merge
John presented to the Mayor and told Shoshana O'Keefe the curriculum is near-ready (it IS: 17
notebooks live on main, Colab-verified 2026-07-03; open items are polish only — R2 tarball
re-upload, git-clone README note, JN-G mini-notebook extension). **Deck accuracy re-verified
2026-07-08 against newest baselines:** +130/4,229 (reconciliation 2026-07-03i, still newest),
189d/527d/928 masters + ADU 3d/2,881 (timelines 2026-07-03, still newest), JN-G watch filing-
unchanged (last run 7/02), JN-J contradicts nothing (strengthens slide 3), planning backfill
doesn't touch deck figures (deck sourced to the 13-month harvest, footnoted). Slide-5 ground-floor
CIC field check NEVER RAN — the "preliminary — field check in progress" tag stays honest; still
queued. **John's call: LEAVE THE MAYOR DECK IN when dev→main merges** (merge+push = John's op,
still pending). **NEW DIRECTION QUEUED: the DETAILED FINANCIAL DECK — project-by-project
estimates of (1) developer costs, (2) developer fees paid to the city, (3) resulting city income
flows from taxes, (4) profitability.** Builds on the Day-4 money-flows model; fee actuals await
the filed CPRA (fee ledger); developer-cost + profitability = new modeling territory (pro-forma:
construction cost, land, revenue assumptions — needs external cost benchmarks, label modeled
until sourced).

## 2026-07-04 — ⚰️ JN-J ENTITLED-BUT-UNBUILT BUILT (`c2e752e`) — the finding INVERTS the assumption
**scripts/v4/build_jn_j.py → notebooks/v4/JN-J_entitled_unbuilt.ipynb** + baseline (gate re-run
PASS). **WHAT BERKELEY PERMITS, BERKELEY BUILDS: mature cohorts (issued 2015-22) = 95%
units-weighted survival to final (2,347→2,241; only 106u lost in 7yrs). Housing dies BEFORE
issuance: 10,855 Closed-Expired building applications 2015-25 (~21-25%/yr; 42% in 2015) + 7.4% of
14,162 planning apps withdrawn/denied at gate 1.** JN-I+JN-J = delay-not-denial + die-before-
issuance. Stalled register (≥10u never-finaled: 11proj/830u) mostly in-construction-window and
**independently RE-FINDS THE DEN** (2510 Channing, Imps $23M built-never-finaled) — machinery
validates against the audit's adjudicated case. 3 rails (Closed-Expired≠unbuilt/censoring/
Imps-lag); register=queue. Deck implication: strengthens slide 3 (the process story is the
pre-issuance gauntlet, not construction failure).

## 2026-07-04 — 🗺 PLANNING BACKFILL COMPLETE (`17b3bf1`) — the entitlement universe
951 windows, **14,897 unique planning records 2015-2026** (PLN/ZP/DR + ZCBP/ZCBL/ZCHO/ZCSTR cert
streams). Verified: 17 empties = holidays/weekends; 3 weekend flags, 0 weekday. 2015 spike (2,491,
likely ZCBP bulk — triage later); COVID dip 2020 (873). **The Accela universe now = ~82k records
2015-2026, both pipeline halves** (entitlement filings → building finals). ALSO: 9k-triage RESOLVED
(`6a4235b`): city-credited ∩ harvest-only = 0 — feed-filter hypothesis CLOSED, audit stands
stronger; feed filtered trades not housing; **3,687 Closed-Expired applications = the enumerable
abandonment class** (entitled-but-unbuilt denominator). NEXT candidates: entitled-but-unbuilt JN
(both halves now in hand); ZP target list → harvest_affordability; mayor-meeting items (CIC
ground-floor check; send CPRAs; GES experiment pending CIC).

## 2026-07-03 — 🌌 BUILDING BACKFILL COMPLETE (`2b4a231`) — the 2015-2026 permit UNIVERSE + census
951 windows, **67,175 unique Building permits 2015-01→2026-07** in data/raw/accela/date_range/.
Verified: 5 empty windows = holidays; 71/76 trunc flags = weekend-starts (benign; 5 weekday queued).
**THE CENSUS: the CPRA feed covered only 60-78% of base B-permit filings in its OWN years
(2018-2025) — ~9,000 permits never reached us** (2015-17 low coverage = expected feed scope).
Triage pool now open: harvest-only finaled dwelling permits (B2025-03880 class) vs the audit's
city-coverage rows + the ~190u ADU recall gap; abandoned applications = the attrition denominator.
ALSO TODAY: tour-package generator (`5fb80c8` — docs/geometry.kml = canonical 184-bldg skyline;
tours are camera-only; 18 packages emitted, README step-0; GES experiment prompt handed to CIC).
Oakland official CO pull: 17,432u 2018-25, detectors ran, 152-id cross-year adjudication queue.
Harvest-vs-CPRA significance note (`8632a52`): the feed is a FILTERED SUBSET — harvest=universe,
CPRA=fields. NEXT: triage the ~9k harvest-only permits (finaled+dwelling first); Planning backfill
(same runner, later); mayor meeting prep items unchanged (CIC ground-floor check; send CPRAs).

## 2026-07-03 — 🎤 MAYOR-PREP DAY 5 COMPLETE: deck + one-pager built (`a7d5b17` — ⚠ dev-ONLY)
**docs/mayor-briefing-2026-07.html** (9 slides, arrow keys, noindex, per-slide source footnotes,
modeled/preliminary tags visible) + **docs/mayor-briefing-2026-07-onepager.md** (leave-behind).
Arc: audit opener → ADU-3d ministerial proof → Middle-Housing works/fast/small → delay-not-denial
(189d/527d; 743:52; 539 pending) → 44%-from-10% corridors → no-housing-kills-business +
ground-floor tenanting lever → money (fees once/taxes forever; $857M→≥$8.6M/yr; tower≈1000 ADUs;
affordable pays in homes) → 4 cost-nothing asks (publish permits feed / deemed-complete dates /
fee ledger / fix 3 broken datasets) → the-record-watches-itself. **⚠ DO NOT merge dev→main until
after the meeting (deploys to the public site).** PRE-MEETING QUEUE: (1) CIC ground-floor
spot-check of the 14 buildings (upgrades slide-5 'preliminary'); (2) John sends the 2 CPRAs;
(3) rehearse from the deck (open the HTML in a browser; ←/→ keys).

## 2026-07-03 — 💰 MAYOR-PREP DAY 4 COMPLETE: money-flows model (`171ee9d`)
Full findings: **notes/2026-07-03_day4_money_flows.md**. Frame: pays once at the counter, then
every year after completion. ONE-TIME: ~$250M/yr permitted valuation (real; 2022 peak $338M);
fees MODELED @2% illustrative ($4-7M/yr) pending CPRA actuals; ADU median declared valuation $10k.
RECURRING: **40u+ completions since 2018 = $857M new assessed improvements → ≥$8.6M/yr at the 1%
base levy alone** (UNDERCOUNT: $0 rows = reassessment lag + WELFARE EXEMPTION — affordable pays in
homes, not taxes). Specimens: 2580 Bancroft $137.6M; 1951 Shattuck $70.4M (~$704k/yr, one
building). CONTRAST SLIDE: a tower ≈ a thousand ADUs fiscally; ADUs = homes at near-zero fiscal +
commercial footprint → portfolio beats either simplistic story. Budget open dataset = expenses-only
ends FY16 (portal exhibit #3). NEXT: Day 5 deck assembly (JN-I + Day2/3/4 exhibits + Audit-page
opener + the asks); queued pre-deck: CIC ground-floor spot-check (Day-3 B).

## 2026-07-03 — 🏙 MAYOR-PREP DAY 3 COMPLETE: corridor/business overlay (`3a7a0ec`)
Full findings: **notes/2026-07-03_day3_corridor_overlay.md**. A: **44% of completed units 2018+
from the 10% of projects on corridors** (Shattuck 695u/San Pablo 397u/University 327u/Telegraph
271u). B (LEAD, caveated): **2/14 biggest corridor completions have a non-rental license at their
street number** — discovered CONDO-IZED SUB-APNs (project parcel ≠ retail-unit APN, 1500 San Pablo
specimen → prefix-matching); corner-lot + no-retail + roll-age caveats; **CIC cross-street
spot-check queued pre-deck**. C: ~29% of 962 corridor commercial parcels license-less; the read is
the 5× CONTRAST (Solano 6% vs San Pablo 34%; Euclid/Hearst partly institutional). SYNTHESIS: no
housing-kills-business pattern (housing-heavy corridors have the fullest storefronts); the real
issue = post-completion ground-floor TENANTING. Zoning open dataset = geometry w/ zero attributes
(portal-quality exhibit). NEXT: Day 4 money-flows model (fees-from-valuation + Imps increments +
per-sqft parcel taxes, reconciled to budget).

## 2026-07-03 — 🏘 MAYOR-PREP DAY 2 COMPLETE: the Middle-Housing first-year slice (`d5ac055`)
Full findings: **notes/2026-07-03_day2_ministerial_slice.md**. Headlines: ZCMH (the ordinance's
dedicated record type) captured for its ENTIRE life since 2025-11-03 — 28 records ~3.5/mo,
**15 approved / 0 denied**, approvals ≤~2.5mo (upper bounds; harvest has File Date + status only);
**two-thirds are ADDITIONS, ~10 add net units (~15-20u yr-one), 1 removes** → works/fast/small, a
homeowner-flexibility tool not (yet) a production engine. SB9 unused; density bonus 11; SB330
pre-apps 23; ADU ~20/mo steady; solar ESR 1,076 = biggest ministerial stream. Waiting room visible:
539 TMP pending; planning 743 approved vs 52 denied (**delay-not-denial**, matches JN-I). ⚠ CROSS-
CHECK: the CPRA report captures **~40-50% FEWER B-filings/mo than the portal** (Dec-2025 truncated)
— undocumented filters; Request 1 gained a filter-clarification ¶; deck counts source to harvest.
NEXT: Day 3 corridor/business overlay (zoning districts + license roll + vacancy proxy).

## 2026-07-03 — 🏛 MAYOR-PREP DAY 1 COMPLETE + OAKLAND PROBED (presentation in 5 days)
**Context: presentation to the mayor on what-works-for-housing (minimize commercial/business
impact). Plan: Day1 CPRA+harvest → Day2 ministerial/Middle-Housing slice → Day3 corridor overlay →
Day4 money-flows model → Day5 deck.** DONE TODAY:
- **CPRA drafts ready** (notes/2026-07-03_cpra_draft_2026_refresh.md, R1 rewritten to mirror John's
  fulfilled 2018-22 request incl. re-ask of contractor+fees fields the city omitted): **JOHN SENDS
  via NextRequest** (won't land pre-presentation; announce as in-progress).
- **HARVESTER grew date-range discovery** (experiments/accela_scrape/date_range_discovery.py +
  sweep runner; agency-parametrized). Two live calibrations: Accela date mask swallows fill() (JS
  value-set+change event); presence-waits re-parse old pages (advance = first-link href CHANGE).
  Months truncate at old end → 4-day windows. **Fresh harvest COMMITTED `a61f00e`: 9,272 unique
  Building+Planning records 2025-06→2026-07-03**, incl. TMP pending applications (the waiting
  room). 2 dispositioned flags (weekend; Planning 2026-02-12_15 empty ×3 = flagged).
- **OAKLAND = viable city #2** (notes/2026-07-03_oakland_probe.md): scraper worked with agency
  param only; **Download-results export bypasses pagination** (June 2026 = 2,351 records one
  click, specimen committed fa904a4); status taxonomy exposes Intake-Completed/In-Review (the
  clock states we CPRA Berkeley for). **CORRECTION/retraction:** CO record type is NICHE (14 in
  6mo, cannabis-type) — Oakland completion is status-based like Berkeley; public layer carries
  File Date ONLY (broad-not-deep; dated feed needs Oakland CPRA). **Accela Construct API: ABANDONED
  2026-07-03** (registration friction; John's call — the API was an optimization, never a
  dependency; all critical paths work without it: sweeps, Oakland export, CPRAs).
- NEXT (Day 2): ministerial/Middle-Housing first-year slice from the fresh harvest.

## 2026-07-03 — ⏱ JN-I PERMIT TIMELINES BUILT (`8ca25ac` on dev) — the statutory-clock JN
**scripts/v4/build_jn_i.py → notebooks/v4/JN-I_permit_timelines.ipynb** + first baseline
(timelines_baseline_2026-07-03.json, gate re-run PASS). All from v4 events (submitted/issued/
finaled) + permit_role @743edfb6; NO oracle input. THREE HONESTY RAILS enforced throughout:
survivors-only feed (waits = lower bounds); elapsed ≠ statutory clock (ADU 60-day = SCREEN:
compliance floor + explain-tail, never violations); right-censored construction. **HEADLINES:
housing masters (928) submit→issue median 189d / p90 527d, submit→final median 572d / p90 1,306d;
ADU median 3d (ministerial fast path visible) BUT 26.7% >60d gross / 12.8% >180d; 2022 = slowest
housing cohort (251d); 2527 San Pablo (63u) waited 4.9 YEARS for issuance; construction 20-99u
median 757d / p90 1,745d.** Journalist sequence agreed: timelines → entitled-but-unbuilt (next) →
BMR/density-bonus (start document acquisition). Queued from JN-I: records-request for
complete-application dates (turns the ADU screen into a verdict); §5 outlier document pulls.

## 2026-07-03 — 🏪 LICENSE SNAPSHOT CADENCE LIVE (`5e2baab` on dev) — JN-Business-Health unblocked
**scripts/v4/license_watch.py** (oracle_watch pattern): city Business Licenses roll = Socrata
**rwnf-bu3w** on data.cityofberkeley.info (rediscovered via catalog search — the Nov-2025 pull had no
recorded endpoint), NO date fields → churn only observable as snapshot diffs. Seeded Nov-2025
baseline (12,882 uniq, from data/raw/business_licenses_20251115.csv) + first live cycle 2026-07-03
(13,058 rows / 12,964 uniq): **+1,880 / −1,798 / ~58 moved. CALIBRATION: recordids STABLE, roll
presence = currently-valid — Amoeba (BL-000229) absent from the whole Nov roll while operating →
one-interval 'closed' = renewal-lapse SUSPECT; confirmed closure = absent ≥3 consecutive monthlies.**
Cadence: scheduled task `berkeley-license-snapshot` (1st/mo 9am, read-only, no-commit; runs while the
desktop app is open). Holdings review: berkeley.db.licenses 12,882 uniq w/ NAICS+employees+apn_norm
(joinable to parcels/corridors); Elmwood corridor study prototyped (data/public/elmwood-businesses.md).
JN-Business-Health now answerable: composition/corridor/static-storefront-vacancy-proxy/ground-floor-
tenancy TODAY; churn accrues monthly. Queued: Accela BL-record date harvest; CPRA historical roll;
CDTFA city-level sales tax.

## 2026-07-03 — 🏁 JN7 "THE RE-KEY — AND THE AUDIT" BUILT (`49a9bf6`, MERGED to main + deployed)
The course's FINAL ACT (evaluation item 1). Arc: 7a re-key address→permit-family (1,032 families /
4,805 face-value u vs address spine 951/4,310 — visibility cuts both ways) → 7b Shattuck RESOLVED
(family key fixes +69 miss AND year misattribution, then springs the NEW trap: two 69u families
finaled same day = "Phase I"/"Phase II of South Building" per their own descriptions — IDENTITY IS
ADJUDICATION, merge with evidence, checkpoint == city exactly) → 7c deferral's "one building" claim
REFUTED live (62 multi-family addresses; 3 opposite calls: real-pairs KEEP / phases MERGE /
maintenance-wearing-units DROP — Hopkins water heaters + Derby dual-meter = OUR meter class) →
7d adjudication-ledger miniature (output/my_adjudications.csv, evidence-per-row, append-only,
ledger-as-memory) → 7e two of five city-error detectors on the bundled oracle, ANCHOR-VALIDATED
(B2022-02049, ZP2019-0022) + surfaces the JN-G fresh queue (B2018-02288, ZP2018-0086); other three
= exercises → ending: 4,229 vs 4,099 + Audit page + JN00 grade-your-AI-answer bookend. Imports ONLY
tarball-present modules (no housing_rules — stale-tarball-safe). Supporting: JN6b epilogue hands off
to JN7; 6a/6b headers "of 7"; page: JN7 row + "Eight notebooks" + stale Colab caveats REMOVED (both
capstones verified end-to-end). Local exec + bare-dir Colab-sim PASS. Generator:
scratch/2026-07-03/build_jn7.py. Remaining from evaluation: JN-G watch mini-notebook; R2 tarball
re-upload automation; git-clone README note.

## 2026-07-03 — 🚪 JN00 "LOOK AT THE DATA FIRST" BUILT (`308a6df`, MERGED to main + deployed)
The curriculum's new FRONT DOOR (John's design: Mosteller plot-before-analysis + ask-an-agent-first).
Structure: agent-first sandwich cell (save the answer; grade it in JN6b — the answer-key-is-a-
hypothesis thesis from cell one) → LIGHT 2MB bootstrap (permits_clean.parquet only, fast first
picture) → 3 pictures (permits/yr pulse · homes-finaled/yr boom at face value · the SIZE INVERSION:
most permits 1-unit, most homes from towers) → the Kittredge micro-lesson (subsidiary -DEF/-REV
permits each repeat the parent's 169u; blind summing gave 9,460 "homes" in 2024 — caught during the
build BY looking, fixed with base-permits-only) → the YEAR knob (compute→change→recompute) →
teasers + fast-path fork (JN1 vs JN0a ramp — the proportion fix). All charts carry face-value
mislead-guards planting JN3/JN6a lessons. Nav ORDER extended; page row added ("Nine short
notebooks"). Local exec + bare-dir Colab-sim PASS. Generator: scratch/2026-07-03/build_jn00.py
(scratch; notebook is the durable artifact, curriculum convention). NEXT: JN7 (the re-key + audit).

## 2026-07-03 — 📖 JN6b TRUTH-MAINTENANCE PASS (`2439ac6`, MERGED to main + deployed same day)
The evaluation's item-2 down-payment: (1) JN6b's superseded "only such case in the data" repaired —
the informed-flag deferral now reads as right-at-the-time, with a truth-in-hindsight note that the v4
re-key found a CLASS (ADU pairs, phased projects, the address swap); (2) checkpoint literals (6c/6d +
JN6a's 6b) annotated as PINNED TO THE FROZEN BUNDLE (anchor-to-what-moves discipline — reproducibility
pins, not living-record claims); (3) new EPILOGUE cell — the permit-family re-key + the terminal
decomposition (4,229 vs adjudicated 4,099, every row named, as-of July 2026) linking the live Audit
page as the course's destination. Both notebooks re-executed in place, all 4 checkpoints pass.
**Reaching Colab students requires the dev→main merge (John's call).** JN7 remains the big extension.

## 2026-07-03 — 🎓 CURRICULUM EVALUATED + JN6a COLAB FIX DEPLOYED (live == disk, verified)
Two-agent deep evaluation of the public curriculum (mechanical exec + pedagogy). **Mechanical: all 15
notebooks pass locally; 14/15 passed a true Colab-sim; the ONE blocker — JN6a's CONFIG
`OUTDIR.mkdir(exist_ok=True)` without `parents=True` (dies on Colab before sys.path, 6-cell cascade) —
FIXED, Colab-sim re-verified, committed `2581e03`, merged dev→main, Pages deploy green** (the merge
also published JN-G to main). All links/R2 objects/nav verified good. **Pedagogy: the three July-1
open items settled** — JN3 address-key grouping CONFIRMED as taught identity; JN6b's planted
limitation IS the deferred per-building re-key (v4 did exactly that re-key and disproved its "only
one such building" justification); scratch/jn*_rewrite protos = stale June-19 byte-copies (no
alignment ever started). **Top extension: JN7 "the re-key + the audit"** — resolve the planted
limitation with v4 permit-family identity, end at the live Audit page (4,229 vs 4,099, every row
named); down-payment = a JN6b truth-maintenance pass. Non-blocking mechanical queue: R2 modules
tarball drifting stale (no re-upload automation); git-clone third mode (bootstrap no-ops but
permits_clean/hcd DBs are gitignored → README note); hardcoded checkpoint literals (4310/783) =
the anchor-to-what-moves smell. Evidence: scratch/2026-07-03/{curriculum_check,pedagogy_read}/.

## 2026-07-03 — 🔭 JN-G BUILT + FIRST WATCH RUN (the audit's standing sentry is live)
**`scripts/v4/oracle_watch.py`** (importable: live CKAN pull via the filtered datastore API — the
mirror-era download URL 404s now, and live JURIS_NAME went UPPERCASE, both handled robustly) +
**`build_jn_g.py` → `notebooks/v4/JN-G_revision_watcher.ipynb`**. Each run: live pull → dated
APPEND-ONLY snapshot (`data/ckan_snapshots/`; seeded from the June-17 mirror) → key-normalized diff
(first-run bug caught+fixed: CSV 'nan' vs JSON 'None' false-diffed every null-keyed row) → the FIVE
anchor-validated error detectors → calibrated watch items (`corrections/v4/watch_items.json`:
Grayson-CO + Den-row) → append-only run log (`data/audit/revision_watch_log.csv`). **First watch:
filing unchanged since June-17; anchors all found; TWO FRESH DETECTOR FINDS queued for adjudication:
B2018-02288 (3rd cross-CY re-credit) + ZP2018-0086 (2nd approval-as-CO).** Cadence: run manually or
wire a weekly job — a fired item means adjudicate → ledger/baseline → regenerate the Audit page.

## 2026-07-03 — 🏛 THE AUDIT PAGE BUILT (docs/housing-audit.html, on dev — DEPLOY = John's main merge)
Generated by **scripts/v4/build_audit_page.py** — every figure DERIVED from the newest baseline +
ledger at generation time (as-of stamped; regenerate after any baseline append; never hand-edit the
HTML). Content: the 4,229-vs-4,099 scoreboard with the every-line-named claim; the two-city-numbers
explanation; the city-side findings table (double-submission · unfiled 41u certificate · state-copy
drops · eliminated-JADU credit · the five double-crediting mechanisms); **the our-side honesty box**
(the ~190u recall gap the city's enumeration exposed + our three written retractions); the named
+130; the 20-second reproducibility claim; repo + curriculum links. index.html gained the Audit card.
**To publish: merge dev → main (triggers the Pages deploy), then regenerate any time the baseline moves.**

## 2026-07-03 — ⭐⭐ NO-CANDIDATE BATCH CLOSED (+17) — CO 4,229; **EVERY ROW IN BOTH DIRECTIONS NAMED**
0 unmatched of 20: 14 recalls + 2 Hearst-amendment upgrades (raw-NumberUnits-corroborated 1→2) + 2
write-gate diff corrections (Grayson pre-counted → upgrade; 770 Page = matching artifact under its
re-platted child APN) + **FIVE new city-error classes (8u), all with receipts** (CO-dated-at-issuance;
meter-permit re-credit; ZP-approval-as-CO; cross-CY duplicate; garage-as-SFD). **B2020-03895 resolved —
THE HELD FILE IS ENTIRELY EMPTY**; its C2 re-entry tripped the checksum gate exactly as designed
(deliberate update 15/907→16/909). Ledger 190/597; snapshot pre-nocandidate; baseline **2026-07-03i**
(ours 4,229 vs adjudicated city 4,099 = **+130, all named**); chain re-validated. Audit:
docs/audit/2026-07-03_no_candidate_batch.md (incl. the mechanical re-credit detectors for JN-G).
**NEXT: the Audit page + JN-G — the reconciliation is DONE discovering.**

## 2026-07-03 — NO-CANDIDATE BATCH IN FLIGHT (background agent; the last 20 rows / 25u)
Input scratch/2026-07-03/no_candidate_batch.csv; agent runs the full playbook per address (address
variants/corner rule → assessor situs alias → Accela Building+Planning incl. PREAPP/AAR records →
CKAN tracking-ID chase → city PDFs) and returns verdicts: A recall / B city-error / C unmatched.
Read-only; verdicts come back for John's gate. On completion the Audit page's completeness claim
becomes unqualified.

## 2026-07-03 — ⭐ THE UNCERTAIN DOZEN CLOSED (+9) — CO 4,212; **ZERO uncertain rows remain**
6 accepts (ledger 174/576; incl. John's AAR find at 961 The Alameda and the untruncated 2980 College
"(4) residential units"), 6 rejects each a NAMED city divergence (**1023 Cragmont: city credited a
JADU its own revision ELIMINATED — city-error find**), Latham adjudicated unresolvable ±1 (3 entitled
Latham Lane homes ALL UNBUILT per assessor — entitled≠built in triplicate; stays uncounted). Snapshot
pre-uncertains; baseline **2026-07-03h** (ours 4,212 vs adjudicated city 4,099 = +113, all named);
chain re-validated. Audit: docs/audit/2026-07-03_uncertains_resolution.md. **The reconciliation has
NO unknown rows left** — only documented divergences, the 20 small no-candidate credits, and watch
items (city's GLA CO, Den CKAN row). NEXT: the Audit page + JN-G; sweep-JN packaging; income-column
refinement.

## 2026-07-03 — THE DEN RESOLVED (+40, demote REVERSED) — CO 4,203; the NEVER-FINAL convention set
Accela: completion permit B2018-01337 = **"Closed Expired"** — it will never final; the building is
occupied (leasing: 40u/7st/2020) and the city's own CY2021 CO row used the foundation final's DATE.
**New convention (first instance): completion-expired + occupied → the family's last finaled permit
carries the completion.** Demote reversed (c_multifamily back to 3 rows, provenance kept); ledger 168
(+40 on B2019-01789; units from family REV01 + leasing; city 36 = under-read). Baseline **2026-07-03g**
(ledger subtlety: rebuilds count the 40 natively → grounded step stays 527 numeric; the Den row is
verification-annotation). Chain re-validated at 4,203. **Ours 4,203 vs adjudicated city 4,099 = +104 —
dominated by the two city under-filings** (GLA 41 CO omission; Den 36-vs-40 + CKAN drop). Open:
1145 Amador +1 (awaiting John) · 12 UNCERTAINs · 20 no-candidate rows · sweep-JN + income-column
refinement · Audit page.

## 2026-07-03 — ⭐ GRAYSON RESOLVED (+23) — **held_147 IS EMPTY**; CO 4,163 vs adjudicated 4,099 (+64 net, all named)
John's Accela URLs cracked it: **PREAPP000322 documents a 2740/2748 San Pablo ADDRESS SWAP** (main
address was 2748; retail 2740; later flipped) — which is why every 2740-based document search was
empty. The building is **"Grayson Apartments"** (SAHA affordable, 20-60% AMI): the developer's own
records give **23 apartments incl. 1 manager's unit, completed Oct 2019 == our final 2019-10-23**;
NumberUnits=23 corroborates. Ledger 167/527; snapshot pre-grayson; baseline **2026-07-03f**; chain
re-validated at 4,163. **ALL THREE ORIGINAL +147 HOLDS NOW RESOLVED WITH DOCUMENT PROVENANCE**
(69 plan-set / 55 operator-kitchens / 23 developer-records). The +64 net = named offsetting rows
(ours-more: the 2435-San-Pablo GLA 41 whose CO the city omitted from CY2025, Den grain-wait;
city-more: Den 36, Amador 1, ~20 no-candidate rows) — per-row ledger is the comparison, not the net.
Pending John's word: 1145 Amador +1 (row 162 of the ADU class, PDF-only credit).

## 2026-07-03 — ACHESON-A RESOLVED (+37) — ours 4,140 vs adjudicated city 4,099 = **+41 = THE GLA**
The landmarked 1908 Physicians' Building was OFFICES; the rehab converted floors 2-4 to **37 net-new
units** (permit text "TO A MIXED USE: 37 RESIDENTIAL UNITS" + NumberUnits=37 + city CO 37 on our exact
finaled date; press "21 apartments" divergence noted, outweighed). Ledger row 166 (166/504); snapshot
pre-acheson-a; baseline **2026-07-03e**; chain re-validated at 4,140. **The +41 gap vs the adjudicated
city IS, unit-for-unit, ONE building: B2021-02423 = 2435 SAN PABLO AVE (the "0 San Pablo" placeholder
RESOLVED — June-5 §6c + the city's own BP row). Precision fix: the city FILED its BP (CY2022) but
OMITTED the CO from the CY2025 APR (finaled 2025-03-20; absent from both CY2025 PDF and CKAN) —
JN-G's first standing watch item.**
Convention bucket now EMPTY. Remaining open: San Pablo-2740 23 held · Den grain-wait 36/40 · 12
UNCERTAINs · 20 no-candidate rows · 1145 Amador 1 · income-column extraction · sweep JN packaging.

## 2026-07-03 — ⭐ UNION ARITHMETIC FINAL: OURS 4,103 vs ADJUDICATED CITY 4,099 = **+4**
Adjudicated city = CKAN 4,022 + genuine PDF-only rows (Overture 44 + Den 36 + 1145 Amador 1 + 1912
Yolo 1; Jefferson/Colusa were year-shuffles already in CKAN) − Bancroft inflation 5 (permit-verified
117). Baseline **2026-07-03d** carries `city_co_adjudicated` (documented) + JN-E §2 prints it derived
from BASE. **Eight years of Berkeley housing completions: two independent reconstructions, four units
apart, every difference named.** New open row: 1145 Amador (city PDF 1u, ours 0 — recall-class).

## 2026-07-03 — ⭐⭐⭐ PDF↔CKAN SWEEP DONE — adjudicated city ≈4,106 vs our 4,103 (PRELIMINARY)
Validated extractor (all CY2021 anchors PASS; promoted to scripts/v4/apr_pdf_a2_extract.py); sweep in
data/audit/pdf_ckan_sweep_2026-07-03.csv; audit docs/audit/2026-07-03_pdf_ckan_sweep.md. **CY2022/24/25
reconcile PERFECTLY; divergence is all in the early filings** (CY2018 PDF is entitlements-only; CY2019
print inversions; CY2021 = the known 80u PDF-only + 128u CKAN-only). June-5's "275" hand-sum SUPERSEDED
(correct 295 — artifact missed 21 ADU rows CKAN confirms). El Jardin's 55 corroborated AGAIN (CY2020
PDF income col). 2001 Fourth St 152u (our C2 building): in CKAN, absent from the city's own PDF.
**NEXT SESSION: precise union arithmetic → adjudicated-city baseline entry; San Pablo's CY2019 CKAN row
vs its hold; income-column extraction for the print-defect class; package as the durable sweep JN.**

## 2026-07-03 — PDF↔CKAN SWEEP IN FLIGHT (background agent building the validated extractor)
Naive text-stream extraction FAILED validation (CY2021 read 2,568 vs the known ~275 — it swallowed
sites-inventory tables; scratch/2026-07-03/apr_pdf_a2_extract.py is the failed attempt, its CSVs are
WRONG). A background agent is building the coordinate-aware (fitz words + column-header x-mapping)
extractor with HARD anchors: CY2021 CO≈275 incl. B2014-05786/44@8-31-2021, Den 36, 2628 Shattuck 78,
Bancroft ABSENT; then the per-year CKAN join (canonical-APN + normalize_address) bucketed
AGREE/DIVERGE/PDF_ONLY/CKAN_ONLY → scratch/2026-07-03/pdf_ckan_sweep.csv + summary. On success this
becomes the adjudicated city record replacing the leaky "4,022" (then: a durable JN + baseline update).

## 2026-07-03 — CITY APR PDFs ACQUIRED (CY2015-2025, data/raw/city_apr_pdfs/)
All 11 primary city filings downloaded from berkeleyca.gov (John's pointer), text-extractable,
Table A2 per-project columns present 2018-2025. **Unblocks the CY-by-CY PDF↔CKAN completeness sweep**
— the queued work that replaces the CKAN-only "city 4,022" with an adjudicated per-row city record
(CY2021 already done by the June-5 audit: 4 PDF-only rows/82u, 28 CKAN-only rows/149u, 8 gross-vs-net
inflations). Sweep design: extend the June-5 method to 2018-2025; output = a per-year, per-row
city-record adjudication feeding JN-E's comparison.

## 2026-07-03 (evening) — ⚠ OVERTURE RETRACTED + THE TARGET FINDING (John's NotebookLM catch)
John's NotebookLM pass over the APR PDFs surfaced what the mirror hid: **the CY2021 city PDF credits
CO 44 on 8/31/2021 under B2014-05786 — exact match to ours (permit#, date, count).** The window
attribution is RETRACTED (calibration emptied with provenance; mechanism kept); no DB change; baseline
**2026-07-03c**. **Elevated finding: CKAN — the source of "city 4,022" — is provably incomplete AND
partly inflated** (June-5 audit, now binding: CY2021 PDF-only rows 82u incl. Overture 44 + Den 36;
Bancroft 122-vs-117 explains our +5). **Totals are summaries; the per-row ledger is the comparison.**
Queued: CY-by-CY PDF↔CKAN completeness sweep. Den demote STANDS (grain + CKAN hole + 36-vs-40 noted).
June-5's "1812 University net-new 2" line corrected append-only (conflated the conversion permit; the
family nets 44+2). **⚠ /ground lesson #2: both yesterday adjudications were pre-answered BY NAME in
the June-5 audit — "check docs/audit" means grep the SUBJECT (address/permit), not the topic.**
Audit: docs/audit/2026-07-03_overture_retraction_and_ckan_target.md.

## 2026-07-03 — OVERTURE + DEN ADJUDICATED — CO 4,103; raw +81; **same-period comparison +37**
The two big ours-more rows, opposite root causes, one batch (audit:
docs/audit/2026-07-03_window_and_den_writes.md):
- **The Overture (−44 from the COMPARISON only):** permit-final 2021 but built/occupied 2016-17 (5
  convergent evidence lines) — NEW calibration class `window_attributions.json` + JN-E §11b derive a
  same-period comparison; the building stays fully counted (grain honesty, not demotion).
- **The Den (−40 from CO):** count-once violation — 40 counted on the FOUNDATION final while the
  completion permit B2018-01337 has NEVER finaled (building real/occupied; city credits no CO either).
  4th c_multifamily row; the count RETURNS automatically when the completion finals in a CPRA pull.
Baseline **2026-07-03b** (co 4,103 / raw gap +81 / window-adjusted +37 / sha 3a7bea4f22f2d793); chain
re-validated. Remaining named-open: San Pablo 23 held · Acheson-A +37 convention · 12 UNCERTAINs ·
20 no-candidate city rows · CY2025 lag (~60u, self-resolving at next mirror refresh).

## 2026-07-03 — ⭐⭐ ADU-RECALL BATCH APPLIED (+173) — CO 4,143 vs city 4,022 (**+121, SIGN FLIPPED**)
The RULE-9 inspect-queue, worked: 161 permits grounded in their own WorkDescriptions (3-agent
adjudication + CC verify caught 2 traps + John sample-audited 30 rows; **2815 Channing amended to
net +2**). 36 were ambiguous-with-correct-UnitsAdded → equal-value role promotions (method relaxed
for exactly that; mismatches still halt). 12 UNCERTAIN held for John; 20 no-candidate = open
city-side questions. Ledger 165 rows/467u; snapshot pre-adu-recall; baseline **2026-07-03**
(gap +121, sha a7204d688000e1f7); JN-E regen PASS (§2 header now value-free); chain re-validated
at 4,143 / 0 completion-set diffs. **⚠ FRAMING (audit doc): our CO now EXCEEDS the city's — the
honest story is line-by-line two-way disagreement, NEVER "we found more housing than the city."**
Open movers: 1808 University −44 (window-timing), 2510 Channing −40, Acheson-A +37 (convention),
San Pablo 23 held. Audit: docs/audit/2026-07-03_adu_recall_write.md.

## 2026-07-03 — THE "~−29 RESIDUAL" DECOMPOSED — it was a NET, not a thing (see
docs/audit/2026-07-03_residual_decomposition.md + data/audit/residual_address_deltas_2026-07-03.csv)
Per-parcel delta join (canonical APN + address netting) sums EXACTLY to −52 = **+293 city-more /
−241 ours-more**. The structure:
- **⭐ ADU-CONVERSION RECALL GAP (systematic, ~160-220u):** 159 city-credited +1u addresses — **158/159
  exist in our data as finaled ALTERATION-classified permits** (garage/basement conversions,
  legalizations). The long-suspected "real ADU recall gap" is measured. NEXT BIG WORK ITEM: C2-style
  calibration review of those ~160 permits → ledger/method application (would move CO UP ~+160-220).
- **Four big adjudications:** 1808 University −44 (B2014-05786 — window-timing suspect, building likely
  CO'd pre-2018); 2510 Channing −40 (B2019-01789 — uninvestigated); Acheson-A rehab +37 (city counts the
  historic rehab; we say alteration — convention call); 0-San-Pablo 41 = city failed to file a GLA it
  files elsewhere (city-side inconsistency, our count stands).
- **Timing (self-resolving):** 1367 University −39 + ~20 single ADUs finaled 2024-25 = city filing lag;
  re-check at next mirror refresh.
- **✅ method lesson FIXED (John's duplication catch):** the residual chase was the FOURTH per-script
  `norm_addr` copy + second full city-vs-ours join (priors: build_parcel_crosswalk.py:27,
  shake_detectors.py:106, scratch/2026-06-28 triages) — rule 4c existed only as prose. **Lifted:**
  `housing_rules.normalize_address` (`scripts/housing_rules/address.py`, the shake version with the
  proj136 Berkeley-Way protection, smoke-tested) + `to_canonical_apn` county lookup now
  CASE-INSENSITIVE (the lowercase-key silent-degrade bug). **Migration note:** build_parcel_crosswalk +
  shake_detectors still carry local copies — repoint opportunistically WITH their calibration runs
  (behavior-identical, but verify). The reconciliation JOIN itself should be lifted into stage_methods
  when the ADU-recall pass builds (its natural consumer).

## 2026-07-02 — ⭐ EL JARDIN RESOLVED (+55) — headline 3,970 vs 4,022 (−52); held +23; unexplained ~−29
CIC settled the convention: **in-unit kitchens confirmed** ("Enclave Apartments", Greystar) → co-living
DWELLING units. The 55/193/254 "conflict" was units/bedrooms/beds of ONE building — **the
city-mis-enumeration hypothesis is RETRACTED; the city's 55 was right.** Grounded from CPRA
NumberUnits=55 (permit-stated), convention-flagged; ledger row 4 (checksums 4/294); snapshot
pre-grounded55; baseline **2026-07-02c** (gap −52, sha 72fc7b54bc42800b); JN-E regen PASS; chain
re-validated. NOT UC-exempt (city-permitted). **Held: San Pablo 23 only. Day's arc: −346 → −52.**

## 2026-07-02 — ⭐⭐ NUMBERUNITS STAGE-1: +170 MORE — headline now 3,915 vs 4,022 (−107); residual ~−29
**The ~−150 residual is SOLVED:** it was chiefly **Logan Park NORTH (135u — entirely uncounted, both
phases ambiguous)** + **Acheson Commons Bldg B (35u — "35 NEW RES UNIT" in its own description, missed
because C2 filtered on new_unit role)**. Both grounded multi-source (plan set A.08 / prose + NumberUnits)
and applied via the grounded_counts ledger (snapshot pre-grounded170; baseline **2026-07-02b**: co 3,915 /
gap −107 / sha c2a1d0543e225c14; chain re-validated). **NumberUnits rule verdict (John-approved, evidence-
confirmed): triage+corroborator for new construction ONLY — never auto-count (field=building-size for
alterations); Stage-2 classifier lift DECLINED.** C2-vs-field validation 14/15 agree (the 1 divergence
confirms dwellings-only semantics). Phase-subsidiaries recorded (Logan N/S Phase-I, El Jardin exc/found —
each would have double/triple-counted). Adjudication record `data/audit/numberunits_stage1_2026-07-02.csv`.
**Remaining under-side: +78 held** (El Jardin GLA convention — John; San Pablo no-docs) **+ ~−29 open.**

## 2026-07-02 — ⭐ +69 APPLIED via the RESOLUTION PATH — headline now 3,745 vs 4,022 (−277)
**The first live run of the legitimate-change loop the architecture was built for:** calibration row
(`corrections/v4/grounded_counts.csv` — the per-permit ADJUDICATION LEDGER, doubling as the
anti-re-derivation memory) → `apply_grounded_counts` (new stage_methods method; refuses still-held
permits, never overwrites) → gated live write (snapshot `keep_snapshot_2026-07-02_pre-grounded69.db`,
rowcount==1, fresh-conn verify) → **NEW baseline appended** (`reconciliation_baseline_2026-07-02.json`:
co 3,745 / gap −277 / sha b67f2a597e3dcea0) → JN-E regenerated (gate PASS; §3 ledger + §7 held-registry
now DERIVE from baseline/held_items — literals removed) → JN-F §5b added → **from-raw chain re-validated:
rebuild == live == baseline at 3,745, completion-set 0 diffs.** Held under-side now **+78**
(El Jardin 55 convention-conflict, San Pablo 23 no-docs — both John-gated decisions; see below + the
NumberUnits question: 71 ambiguous finaled permits carry NumberUnits≥3, 1,281 candidate units — decide
ONCE at classifier level, not permit-by-permit).

## 2026-07-02 — +147 HARVEST RUN (see docs/audit/2026-07-02_147_harvest_findings.md)
- **B2021-03302 (Shattuck South): 69 GROUNDED** from the proj179 plan set already in R2 (A.08 Phase II
  unit mix, v2 doc id 2138) — supports a gated **+69** write (−346 → −277), AWAITING JOHN'S GO
  (snapshot → preview → STOP). held_items.json resolution edit rides with it.
- **B2018-03422 (2501-09 Haste "El Jardin"): city's 55 CONTRADICTED by the building's own record** —
  ZAB 2018 + UP2012 plans show a GROUP LIVING ACCOMMODATION: 0 dwelling units, 254 beds approved
  (193 rooms/298 beds in the 2016 resub). Not a missing count — a CONVENTION conflict / possible
  city-side mis-enumeration. STAYS HELD pending John's GLA-convention call.
- **B2016-05139 (2740 San Pablo): NO digital documents exist in Accela** (master+4 subs+UP2006 all
  empty, post-retry) — stays held at 23; remaining route = CIC/records request.
- **JN-H feedback:** attachment widget CONFIRMED module-agnostic; NEW rule: harvest documents
  PLANNING-first (plan sets live on ZP/UP records, not B-permits); APN search (`txtGSParcelNo`) finds
  what address search misses; empty-grid memos recorded (never re-check).
- **Deploy note: berkeleybuild.com IS LIVE with assessed-value** (the post-incident retry succeeded).

## 2026-07-02 — ⭐ REPRODUCIBILITY GAP CLOSED — REVIEWED + COMMITTED (fef0539..2fd168d)
**Review (8-angle multi-agent + adversarial verify, 14 CONFIRMED findings, ALL FIXED before commit):**
the one-shot→method lift had weakened every rc==1 halt to `rc<=1` (typo'd calibration would silently
no-op) → now **verify-or-halt**; C2 checksums (15/907 + exact T2 values) re-pinned via
`corrections/v4/calibration_checksums.json`; HELD_147/B2020-03895 externalized to `held_items.json`
(calibration, never code); C3-tail now PROTECT-verifies **before** demoting + all methods rollback-on-
failure; dedup: NULL-payload differ detection, keeper-survival guard (the old one was provably vacuous),
CO-neutrality assert, unmatched-hold HALT, temp-TABLE single pass; C2→C-multifamily order coupling now
ENFORCED (bump halts if run out of order); classifier-hash recipe lifted to
`housing_rules.permit_role.classifier_hash()` (== live's 743edfb626399efc); **JN-C latent bugs fixed**
(_norm NameError silently degraded the harvest-queue R2 bridge to all-'unknown'; output path broke
under parameterization); JN-F gained a **§7b structural gate vs live** (events + completion-set).
**Re-validated post-hardening:** fresh chain gate PASS · JN-F idempotent re-run PASS (exercises the
rc==0 verify paths) · negative tests PASS (typo'd permit + order violation both HALT) · smoke + 16+9.
**Commits:** `fef0539` (classifier_hash) · `98f4d6a` (calibration files) · `ea4fbfe` (stage_methods +
JN-B/JN-F) · `f54ee9d` (JN-C param + fixes) · `2fd168d` (gitignore). Follow-ups (deferred, small):
JN-E imports stage_methods metrics (drift risk noted); consolidate the 4 inline live-DB guards; ro()
proliferation. All notebook chain state below stands.
**The from-raw pipeline is now real: `raw xlsx → JN-A → JN-B (dedup) → JN-C (classify) → JN-F
(corrections)` reproduces the corrected live state EXACTLY** — validated twice (methods, then the
notebook chain): CO 3,676 ✓ · BP 3,945 ✓ · events 82,923 == live ✓ · **per-permit counted-completion
set == live, 0 diffs both directions** ✓ · pre-corrections CO 3,066 independently reproduced ✓.
Chain runtime ~18s (nbclient, `/opt/miniconda3/envs/jupyter_env/bin/python` — the notebook toolchain env).
- **NEW (uncommitted, for John's review):** `scripts/v4/stage_methods.py` (THE importable stage-method
  module — dedup / classify-recipe / 5 correction methods / held-asserts; aa6ded0 lift discipline);
  `scripts/v4/build_jn_{b,f}.py` → `notebooks/v4/JN-B_event_dedup.ipynb` + `JN-F_corrections.ipynb`
  (text-sandwiched, viz'd, baseline-gated, hold-not-apply encoded); calibration
  `corrections/v4/event_dedup_holds.json` (tier-2 holds externalized — the B2014-05786 hold is what
  makes a rebuild land event-identical to live).
- **CHANGED (uncommitted):** `build_jn_c.py` — JN-C target PARAMETERIZED (env `JN_C_DB_PATH`, default
  = the JN-A throwaway) + LIVE-DB REFUSAL guard (the documented wipe hazard, same pattern as JN-A
  d3a3077); its role-dist viz now reads the parameterized target. `JN-C_classify.ipynb` regenerated.
- **Validation harness (scratch, stays):** `scratch/2026-07-02/rebuild_from_raw_driver.py` (methods)
  + `notebook_chain_driver.py` (the 4-notebook chain) + `v4_stage_methods.py` (superseded by the
  promoted `scripts/v4/stage_methods.py`).
- **Hazard status shrunk:** JN-A/JN-B/JN-C/JN-F all now default to a throwaway rebuild target and
  REFUSE the live DB — the "never run JN-A/JN-C against live" hazard is enforced by code, not memory.
- **HELD unchanged:** +147 (Accela-blocked) · C1-phantom (never-apply) · B2020-03895 · JN-B tier-2/3.
- **Next:** John review → commit; then the +147 Accela harvest or curriculum deep-read.

## 2026-07-02 — dev↔main RECONCILED + assessed-value DEPLOYED
- **dev pushed** through the triage commits; then **`origin/main` merged into dev (`a33681c`)** — the 11
  "main-only" curriculum commits were double-committed duplicates of dev commits (trees verified identical);
  the only genuinely main-only content was `docs/data-science-curriculum.html` + the index card (already live).
  The handover's "curriculum is MAIN-ONLY" was STALE. ⚠ the merge-commit message says "content no-op" —
  slightly wrong (those 2 files came in); recorded here, message left unamended.
- **dev → main merged (fast-forward to `a33681c`) + pushed = the ASSESSED-VALUE DEPLOY** (John's go, CC ran it).
  Deploy surface verified pre-merge: only `explorer.{html,js}` + regenerated `explorer_data.js`/`_v2_working.js`
  + inert audit/methodology markdown. **No cherry-pick needed** (supersedes the old 3-commit cherry-pick plan).
- **🟢 OPS FACT (John, this session): NO Cloudflare purge is ever needed** — Cloudflare picks up the GitHub
  change automatically. The "purge explorer files" step in older handovers is obsolete. Note: origin serves
  `cache-control: max-age=14400`, so propagation can take minutes–hours; verify with a marker grep
  (`curl -s https://berkeleybuild.com/explorer.js | grep -c assessedCoverage`), don't purge.
- **main == dev == `a33681c`** at deploy time; branches fully unified going forward. Preference: deploy
  small/feature-scoped main merges from now on, not 100-commit batches.
- **⚠ DEPLOY NOT LIVE YET — GitHub Pages deployment backend WEDGED (server-side).** 5 deploy attempts
  (4 legacy + 1 workflow) all die identically: build OK, artifact OK (106MB), deployment created, then
  `deployment_queued` forever → 10-min timeout. NOT our content (diff is inert text + explorer files;
  branch policy fine; env protection fine). **Switched Pages to WORKFLOW build type** (`4b5b649`,
  `.github/workflows/pages.yml`, static verbatim docs/ upload — behavior-identical, no Jekyll).
  Site meanwhile serves the June-23 build (stale but healthy). **6 failures total** — incl. after
  explicitly CANCELLING the two zombie deployments (both returned the undocumented EMPTY status `""`
  from GET /pages/deployments/{sha} — strong server-side-limbo evidence for the ticket). All our-side
  levers exhausted (content/artifact/branch-policy/env-protection/pipeline-switch/zombie-cancel).
  **RESOLVED-CAUSE: GitHub confirmed Pages DEGRADED (status yellow) 2026-07-02 9:54 AM PT** — their
  incident, not us; NO support ticket needed. Auto-retry armed (background: poll status → on green,
  `gh workflow run "Deploy Pages"` → verify propagation).
  Overnight self-heal retry: `gh workflow run "Deploy Pages"` then
  `curl -s https://berkeleybuild.com/explorer.js | grep -c assessedCoverage` (>0 = live).

## 2026-07-01 — working-tree triage (CC session)
- **🔴 FIXED: HEAD was import-broken** — `52c79b4` committed `__init__.py`/`test_s7_gate.py` consuming
  `rhna_credit_cycle` but never the function's source; every commit June-28→July-01 raised ImportError
  on `import housing_rules` at clean checkout. Source committed `de5da7e` (smoke + 16+9 tests pass).
- **Housekeeping committed:** June-13 affordability-corrections rows (`85fb2bc`); shake APN-canon
  re-run outputs (`6f6eea6`); oracle-independence methodology doc (`4e238a4`); `permits_clean.{csv,parquet}`
  gitignored as derived cache (`52ff00e`); D6/D7 timestamp-only churn reverted. Tree clean.
- **CY2025 double-submission evidence preserved** (`35487ad`, `data/audit/hcd_ckan_snapshot_2026-06-16/`):
  the 2026-06-16 CKAN vintage (table_a2 CY2025 = 126 rows) vs the 2026-05-26 mirror (474) documents the
  city's double-submission + upstream dedup. John: current reporting is live-queryable from CKAN; the
  snapshots exist ONLY as evidence of the mistake. ⚠ When the mirror is next re-pulled, the JN-E city-side
  totals may move → append a new timestamped baseline, don't edit.

## Where we are (2026-06-27) — CLASSIFIER LIFTED · ADU BIJECTION · SCORER · APR SIZING

**▶ Read `notes/TECHNICAL_HANDOVER_2026-06-27.md` (on-disk truth) + chat-Claude's `HANDOVER_2026-06-27.md`
(strategy).** Today's arc, dev HEAD = **`aa6ded0`** (UNPUSHED; `dev` ahead of origin by 1).

**✅ CLASSIFIER LIFT (committed aa6ded0, tested).** The v4 `classify` + vocab + tests were lifted out of
the build_jn_c cell-string into **`scripts/housing_rules/permit_role.py`** (importable; `housing_rules.classify`).
`test_permit_role.py` = 16 vocab + 9 deflation anchors, **25/25 pass**. Behavior-identical proven at lift-time
(0 mismatches / 85,793 events); role dist UNCHANGED (alteration 64,739 · subsidiary 9,597 · ambiguous 7,403 ·
new_unit 2,964 · demolition 920 · non_housing 170). Consumers re-pointed (build_jn_c imports+renders;
build_jn_d imports; harden_relabel imports). Also fixed: `occurred_at`→`event_date`; build_jn_c `/home/claude`
output path. ⚠ the proof harness (`scratch/.../permit_role_identity_proof.py`) is now stale (notebook imports,
no longer defines) — durable re-verify = the 25 tests + the role-dist query.

**✅ ADU BIJECTION + 584 (verified, scratch).** JN-D engine (`scripts/v4/build_jn_d.py`, committed) — HCD-anchored
ADU bijection, **5 HARD asserts pass: 842 / 649 / 839(99.6% match) / 584 hardened / band 531-584**. The 584 =
description-corroborated ADUs the v4 ADU-FLAG missed — but ⚠ the v4 ROLE classifier did NOT miss them: all
584 are already `new_unit` with net_units set (442 finaled, ~457 already counted). So the "584 relabel" is a
PHANTOM, not a recall gap — see the corrected four-corrections note below. 3 genuinely missing from v4.

**✅ TWO-AXIS SCORER + 5 DECISIONS (prototype, NOT persisted).** Built two independent implementations
(JN `prototype_score_v2.py` + CC `_v2_cc.py`; reconciled ρ=0.90 adu / 0.85 new_housing), then the merged
**`prototype_score_v3.py` (current)**. Settled decisions: (D1) keep explicit medium band; (D2) weak-only
converts floor to LOW; (D3) pre-2017 statutory terms ('second unit' etc.) count only behind a creating-context
guard; (D4) regressions hold (strong-ADU+new_unit high/high, big buildings 23 low/1 high, bound adu≤new_housing
→ forbidden corner empty). Trunk = new_housing_conf (Imps oracle); branch = adu_conf (HCD+footprint oracles,
footprint positive-only ≥2 — never dissent). **No D5 / persisted scorer / notebook yet.**

**🔑 FOUR-CORRECTIONS APR RECONCILIATION — ⚠ C1 CORRECTED (phantom) + C2 DONE.** Full-APR v4-vs-city
baseline: cumulative **CO 3,066 vs city 4,022 (−956 before C2)**; **BP 4,911 vs 4,531 (+380)**.
- **C2 multifamily count-gap = +1,036 CO — ✅ DONE (commit `5d8fcdd`, both tranches):** 20 buildings (big
  apartments 159/152/107/81/78u…); T1 15 permits/907 dwelling, T2 5 permits/129 convention-flagged
  (live-work+sleeping). Gated reversible writes; audit `docs/audit/2026-06-28_c2_tranche{1,2}_write.md`.
  **This was the real lever.**
- **C1 584 ADU relabel = ❌ PHANTOM — NOT a correction (verified 2026-06-28).** The 584 are ALREADY
  new_unit masters with net_units set, already contributing **~457 to the 3,066 baseline**. The sizing's
  "+457" was `net_units()` computed on already-counted permits, mis-reported as an addition → a C1 write
  would **DOUBLE-COUNT**. **WHY:** the hardening pass re-ran the SAME `classify` JN-C already materialized,
  so its "584 new_unit" were already-correct classifications, not relabel targets. *Lesson: a relabel
  queue built by re-running the committed classifier finds confirmations, not gaps.* (`scratch/2026-06-28/c1_relabel_review.py`.)
- **C3 phantom-master Shattuck = −163 CO — ✅ DONE.** 1951 Shattuck `057-2046-001-00`: two 163u permits
  were one 12-story/179,680-GSF/163-unit building in two phases. **Phase 2 (B2021-04893) → subsidiary to
  Phase 1 master (B2019-05608)**; CY2024 326→163. Audit `docs/audit/2026-06-28_c3_shattuck_write.md`.
- **C3 ADU-tail = −17 CO — ✅ DONE.** 16 ADU parcels where an **ancillary** permit (solar/meter/panel/
  service) was mis-counted `new_unit=1` → demoted to subsidiary/0 (17 demotions; 055-1840-007 had 2 solars).
  **Protection guard held** (0 dwellings demoted); **3 genuine ADU-pairs PROTECTED**. Audit
  `docs/audit/2026-06-28_c3_adu_tail_write.md`.
- **🏙 KEY ARCHITECTURAL INSIGHT — the ADU ancillary double-count is OURS, not the city's.** The city's APR
  (`hcd_apr_mirror` `table_a2`) is a **curated unit-creating-permit rollup** — ancillary solar/meter permits
  never become rows, so each ADU is counted once. Verified: our 16 ancillary parcels appear ONCE in city
  data (CO=real count). Our exposure = unconditional all-permits ingestion + classifier over-promoting
  "solar/meter for ADU" → new_unit. NOT a city-side error. (`scratch/2026-06-28/city_apr_grain_probe.py`.)
- **C-multifamily over-collapse = −199 CO — ✅ DONE.** 3 phased multifamily buildings double-counted (both
  foundation/podium phase AND completion as new_unit): 057-2025-013 (−81), 055-1819-001 (−78), 056-1928-019
  (−40, group-living; **reconciles C2-T2** — B2021-04949's 41 re-homed to completion B2021-02423). Demoted the
  foundation phases → subsidiary/0, kept completions. Protection guard held; PROTECT set (056-1945 B&C 8u,
  052-1516 3 SFRs) EXCLUDED. Audit `docs/audit/2026-06-28_c_multifamily_collapse_write.md`.
- **🏗 KEY INSIGHT — phased multifamily is the SYSTEMATIC both-directions error.** The classifier handles
  multi-phase big buildings inconsistently: sometimes BOTH phases→new_unit (over-count, −199 fixed here),
  sometimes the completion phase→ambiguous (under-count, +147 held). Same root cause, opposite signs, ~±175
  each → they largely offset, which is why the net looked like only −100. The fix is one rule: **one building,
  one count, at the unit-bearing completion phase.**
- **C4 BP reporting-year ≈ net-zero** (~67% year-shuffle, ~33%/+380 true excess) — alignment, not magnitude. pending.
- **Reconciliation NOW (C2 + C3 + C-multifamily done):** 3,066 + C2 1,036 − Shattuck 163 − ADU-tail 17 −
  C-multifamily 199 = **3,723 vs city 4,022 (−299).** Full decomposition of the original gap:
  **~689 permit#-mismatch NOISE** (net-zero — city credits same parcel, different ID) · **±phase-handling
  CORRECTED** (−199 over done; **+147 under HELD for Accela**) · **~4 ADU recall** · **~−150 residual** =
  genuine under-count (real housing city counts that we don't) for the contested-direction investigation.
  The OVER-collapse *deepens* the headline (−100→−299) **on purpose** — it strips real pipeline double-counts
  the city never had; the held +147 under would bring it to ~−152.
- **⚖ PRINCIPLE (load-bearing):** we do **NOT adopt city counts for buildings we can't independently size.**
  The +147 under-count buildings have NO unit count in our WorkDescriptions (that's why they're `ambiguous`) →
  counting them needs an **Accela/architect-plan pull (HARVESTER)**, not adopting the city's number. CKAN is
  reconcile-target only; city-silence is never proof, city-count is never our source.
- **CAPSTONE = full-APR reproduction.** Remaining: +147 UNDER (Accela-blocked) · C4 BP realign · C3
  review/protect tail · ~−150 residual contested-direction adjudication.

**Deferred / NOT done (carried forward):** **C3 review/protect tail** (per-parcel, John's call): ~4
likely-additional ancillary double-counts mis-flagged protect (053-1600-027, 053-1689-006, 060-2429-002,
061-2611-023) + **8 REVIEW** parcels + **3 confirmed real pairs to KEEP** (052-1542-008, 055-1906-015,
057-2018-007); B2020-03895 (#3, still pending); **C4 BP reporting-year map**; **C2/C3 mini-cleanup (gated):**
9 finaled masters within the 584 at net_units 0/NULL + 2 stored-vs-desc mismatches (B2023-02975 12/11,
B2024-00819 2/1); **OPEN — the REAL ADU recall gap** lives in OTHER bijection buckets
(`v4_adu_flag_nonhousing_role` 328…), not yet sized; **one-off — 052-1519-022 city anomaly** (city CO=2 for
a single ADU — the lone possible city-side double); curriculum notebooks; June-25 parcel-identity model
(ADR-003); capacity JN; discrepancy-framing; **push dev**.

**▶ CURRICULUM (v4 alignment) — read `notes/curriculum_development/2026-07-01_v4_alignment_not_rebuild.md`.**
Verdict: **align, not rebuild** — the curriculum already teaches behavioral (JN4 derive-the-stage, imports real
functions); the gap is it's one generation behind (address-as-identity vs v4 permit-family; v2/v3 numbers;
rebuilds its own spine). Reframe address-key as the deliberately-planted limitation the student rediscovers.
⚠ **Active rewrite prototypes already exist in `scratch/jn{2,3,4,6b}_rewrite/`** — the deep-read must check
THOSE, not just the published `notebooks/curriculum/` (they may already reflect the v4 turn).

**Building-identity layer (2026-06-29) — DESIGNED + prototype-validated + harvest-calibrated, NOT yet built
as a committed module:** permits are facts; buildings are synthetic-keyed, confidence-scored CLAIMS linked
many:many to permits (spec `notes/v4/building_identity_layer_spec.md`; prototype `scripts/v4/building_identity_prototype.py`;
harvest `scripts/v4/building_identity_calibration_harvest.py`). Validated 9/9 known cases; calibrated across
the full population (low grouping-conf 364→2, 0 erasures, housing-formation untouched). **Next session:**
- **build the REAL layer as a committed module** (buildings + permit_building + grouping_log tables) — current is prototype/scratch.
- **doc graduation:** when the layer is BUILT, its design graduates to a settled ADR at
  `docs/audit/<date>_ADR-004_building_identity.md` — that's the consolidation point. The in-flight spec
  stays at `notes/v4/building_identity_layer_spec.md` until then (don't relocate now; moving breaks
  PROGRESS + the two handover citations written this session).
- **~104 genuine-hard adjudication set** for John: **47 count-relevant ties** (unit-bearing phased buildings)
  + **28 cross-APN** (re-platted/multi-parcel — which signal wins) + **25 large-cluster** + **4 unlabeled-residual**.
- **291 unitless-xref cosmetic-tie rule pending** (low-stakes: no count rides on them; resolve by base/earliest-as-representative).
- **JN-A ingestion dedup patch** (`scratch/2026-06-29/proposed_jn_a_dedup_fix.py`) — ADOPT before next CPRA re-pull.
- **BP 4,911 re-verify at PERMIT-level** (distinct issued), not event-level (event-dedup exposed ~1,430 inflation).
- **held for review:** `B2022-00032` canonical-description (WorkDescription differs across the two files) + the **12 different-date finaled** cases (possible legit re-finals, not dupes).
- **still standing:** +147 Accela harvest (UNDER side), −150 residual, C3 review-tail.

**⚠ LESSON (ghost-doc) — docs authored in chat-Claude's `/mnt/user-data/outputs` are NOT in the repo unless
John bridges them.** A `building_identity_probabilistic_model.md` was cited in two handovers as if persisted;
it never existed on disk (sandbox-only). Handovers must NOT cite sandbox paths as persisted — cite a bridged,
on-disk path or mark "(unbridged sandbox draft)". Refs corrected 2026-06-29 to point to the real artifacts.

**⚠ LESSON (deploy-state decay) — PROGRESS deploy-state entries must be VERIFIED against origin
(`git ls-remote` / `merge-base --is-ancestor`), never carried from memory.** The "a525a3a staged &
awaiting push" note was stale ~2 weeks: its content had already shipped to origin/main via another path
(the curriculum merges) and origin/main had moved off the staged base — yet PROGRESS still said "staged,
clean FF, awaiting push." Deploy state decays SILENTLY (another branch ships your content, the remote
moves, a /tmp worktree is purged). Re-verify before trusting any staged/pending-deploy note — same family
as the ghost-doc lesson: memory is a hint, the remote is ground truth.

**⚠ HAZARD (run-audit 2026-07-01) — JN-A and JN-C are DESTRUCTIVE to the corrected v4 DB. NEVER run them
against the live `berkeley_housing_v4.db`.** JN-A re-ingests → rebuilds `events` to **pre-dedup 85,793**
(JN-A does NO dedup by design); JN-C `DELETE FROM event_classifications` + re-INSERT → **wipes the
C2/C3/C-multifamily/dedup47 corrections**. Running either erases the 3,676 corrected state. Run JN-A/JN-C
**only against a snapshot** (for a from-scratch test), never the live DB. **Safe-to-run-live (read-only):
JN-E · JN-D-viz · JN-H · verify_jn_a** (JN-D engine is read-only too but heavy + makes a GIS network call).
Also: **`verify_jn_a_conservation.py` has the only hardcoded absolute paths** (`/Users/johngage/…` DB + FEED)
— would break off John's machine; worth parameterizing (the generators are portable via `expanduser`).

**⚠ REPRODUCIBILITY GAP (run-audit 2026-07-01) — the notebooks are NOT a complete from-raw pipeline.** From
raw, the chain reaches only **base-state** (JN-A → 85,793 pre-dedup; JN-C → ~3,066-era classification). The
corrections that reach **82,923 / 3,676** (event-dedup + C2/C3/C-multifamily/dedup47) live as **OUT-OF-NOTEBOOK
scratch scripts + `docs/audit/*` gated writes** — JN-E **references** them in its §3 ledger prose and
**reconciles the result, but does NOT apply them.** So the reconciliation is **reproducible-given-the-
corrected-DB, NOT reproducible-from-raw-through-notebooks.**
- **IMPLICATION (every-city goal):** to make the notebooks a complete from-raw pipeline (what a second city
  needs), fold the dedup + corrections **into the notebook lineage** — e.g. a **JN-B dedup stage** + a
  **JN-corrections stage** between JN-A and JN-E, or promote the gated scripts into the documented lineage —
  with the deliberately-**HELD** items (the **+147**) encoded as **hold-not-apply**. This is characterized
  **next-tier work, NOT a defect** in the current Berkeley result (which is correct and gated).

**v4 DB mutation ledger (6 gated writes, all reversible, snapshots in `databases/keep_snapshot_*`):**
C2-T1 (+907) · C2-T2 (+129) · C3-Shattuck (−163) · C3-tail (−17) · C-multifamily (−199) · dedup47 (−47).
Net CO 3,066 → **3,676 vs city 4,022 (−346, dedup-clean)**. Post-write sha `6389e612ac0c6b04`. DB is
gitignored; the `docs/audit/2026-06-{28,29}_*` records are the durable trail (permits/values/reverse SQL/snapshots).
- **dedup47 (2026-06-29):** 4 permits had DUPLICATE finaled-new_unit-master events (CPRA two-file overlap +
  within-file dups; v4 deduped permit KEYS but not EVENTS). Collapsed to one each (B2014-05786 −44 + 3×−1).
  The −47 removes a masking over-count; **phase collapses verified clean** (distinct permits, single finaled
  events). Audit `docs/audit/2026-06-29_dedup47_write.md`.
- **event-dedup (2026-06-29, structural/CO-neutral):** in-place removed **2,870** cross-file duplicate milestone
  events (events 85,793 → 82,923; CO unchanged 3,676; 30,764 permits all retained; 0 orphans). 3 tiers: AUTO 2,870 ·
  REVIEW-HOLD 3 (B2014-05786 cosmetic + B2022-00032 WorkDescription-differs) · DIFFERENT-DATE 12 (possible
  re-finals, held). Audit `docs/audit/2026-06-29_event_dedup_write.md`. **BP must be counted PERMIT-level**
  (distinct issued = 30,511 vs event-level ~31,941 pre-dedup; confirm the 4,911 figure uses distinct permits).
  **DURABLE ingestion fix (dedup at JN-A cell 17) PROPOSED for review, NOT executed** — `scratch/2026-06-29/proposed_jn_a_dedup_fix.py`.

---

## Where we are (2026-06-26) — v4 REBUILD UNDERWAY

**▶ READ `notes/v4/HANDOVER_v4_2026-06-26.md` FIRST.** The project has pivoted to the **v4 event-stream
rebuild** (see `RESUME_chat-claude_v4.md` for the settled architecture). The S1–S9 / G1 / G2 work below
is the v3-era lineage — still valid as prior research and the comparison target, but v4 is the live track.

**✅ JN-A DONE, COMMITTED, PUSHED (cbcdeee).** Unconditional CPRA ingestion → event stream: 85,793 events
from 32,202 rows, four-axis (submittal 32,202 / issuance 31,940 / finaled 21,650 / completed 1),
conserved, independent verifier PASS. Schema `schema/v4/schema_v4.sql` committed (27 tables). v3 untouched.

**✅ JN-C PASS 1 BUILT, RUNS CLEAN, COMMITTED.** Reversible housing-role classifier (#1 housing/non-housing
+ #2 master-collapse on permit family; #3 phantom-master DEFERRED). Writes only `event_classifications`
(reversible) + a harvest-queue CSV. 16 vocabulary tests pass (anchored to real prior-research cases).
Generator: `scripts/v4/build_jn_c.py` (SOURCE OF TRUTH — regenerate, never hand-edit the .ipynb).
- Role dist: alteration 64,739 · subsidiary 9,597 · ambiguous 7,403 · new_unit 2,964 · demolition 920 ·
  non_housing 170.
- Units-vs-v3: CY2024 837 vs 708 (overshoot 129) · CY2025 559 vs 497 · 8-yr 2,868 vs 4,310 (below).
- Size bands (1/2-4/5-19/20-99/100+): 640/405 · 26/53 · 4/51 · 26/1,492 · 6/867.
- Harvest queue 1,954 inconclusive; all need Accela (37 R2 docs map elsewhere).

**✅ CLASSIFIER LIFTED to an importable home (2026-06-27) — drift-pattern fix, COMMITTED (dev, unpushed).**
The v4 `classify` + vocab + 16 tests were trapped as cell-strings inside `build_jn_c.py` (un-importable;
every consumer exec-extracted from the notebook). Lifted verbatim to **`scripts/housing_rules/permit_role.py`**
(June-7 architecture; June-18 drift audit). New `housing_rules/test_permit_role.py` (16 vocab + 9 deflation,
anchored). `__init__` re-exports `classify, net_units`. Consumers re-pointed to import: `build_jn_c.py`
(imports + renders via `inspect`, + fixed its hardcoded `/home/claude/` output path), `build_jn_d.py`
(import + positional adapter; also fixed `occurred_at`→`event_date` and added `UnitsRemoved`),
`scratch/.../harden_relabel.py`. **Proven:** behavior-identical old-vs-new over all 85,793 events (0 mismatches);
role distribution UNCHANGED after regenerate+execute; JN-D's five HARD asserts pass (842/649/839/584/531-584)
importing cleanly. Proof harness: `scratch/2026-06-27/permit_role_identity_proof.py`.

**OPEN (live work — see handover):**
1. DEFLATION fix APPROVED, not implemented: confident SFR/ADU with blank UnitsAdded → 1 (single-dwelling
   only; multifamily-blank → flag, not guess). 640 projects→405 units proves the undercount. Likely most
   of the 8-yr shortfall vs v3.
2. INFLATION check (after #1): the 20-99 band's 1,492 units / 26 projects — real distinct buildings or
   REV double-count? (CY2024 u/bldg 8.0, CY2022 6.2 are big-project years where REV-inflation hides.)
3. v4↔HCD ADU bijection (recon done): only v4 (724 permits) & HCD (`table_a2.UNIT_CAT='ADU'`, 1,160
   addresses) have a real ADU determination; v3/v2 don't. HCD has MORE — same direction as deflation.
   Build with canonical-APN join (`to_canonical_apn`, 3-layer), address-from-payload, match-rate-first,
   NO address-collapse (the ADU-pair protection rule), HCD oracle-only.

**DEFERRED:** harvest-resolution notebook (R2 PDFs + Accela HARVESTER, sweep can be fast/aimed); #3
phantom-master discriminator (permit-family + building-label); the SALVAGE conversation (re-point
Explorer + curriculum + APR work at the v4 spine — migration, not abandonment).

---

## Where we are (2026-06-18)

**▶ LATEST SESSION — read `notes/HANDOFF_2026-06-18.md` FIRST.** It captures the post-S8 work not yet folded into the entries below: the **S9 v3-vs-city scorecard (LOCKED, +301)** in `docs/projects/2026-06-17 - Round One.md`; the **building-identity finding** (S1 collapses multi-building developments — 14 cases, 12 same-parcel; APN is not the fix; `build_s1.py` has an UNWIRED split rule; needs an S2–S8 re-key = the proposed "S1.5" stage); the **structures-layer + imagery-corroboration** scoping; the **v2 entity-model survey** (49 tables); and the **curriculum (JN1–JN6b) + R2 hosting + permits_clean exports**. v3/v2 untouched since S8.

**✅ REBUILD S8 DONE — reconciliation matrix (`build_v2_from_sources`, gated write to `berkeley_housing_v3.db`).** Snapshot `keep_snapshot_2026-06-17_pre-s8.db` (refuse-to-clobber, survived idempotency re-run sha-identical `f3eae3cd`). **`s8_reconciliation` = 90 findings across 10 DISTINCT finding_types** — SYNTHESIS (gather, never re-derive): every gathered row copies its basis from a live `_reconcile`/`_overlap`/`_review` source. **Exact-count lock (the drop/double-gather check, re-queried vs LIVE source tables): date_reconcile 3 · stage_reconcile 33 · unit_reconcile 6 · apn_overlap 13 · xaddr_review 22** — all == source. Synthesized: **multi_building_development 1** (2352 Shattuck/proj179, scan-verified single member) · **measurement_basis 4** (UC beds-vs-units) · rhna_scope_question 1 · entitlement_date_gap 1 (soft pointers) · crosscheck_summary 6. **`pending_uc_conversion` = 3 / `needs_acquisition` = 0** (UC beds-only get the DISTINCT disposition — size known in beds, only UC's conversion missing; ad hoc 550/750/556 rejected; 0 v3 units at-risk since no UC residence is in the CPRA spine). **2352 Shattuck appears as BOTH `unit_reconcile` AND `multi_building_development`** (two aspects, not a double-count). VERIFY: integrity ok, idempotent (90), basis copied (nothing re-derived), **wiring guard CALL-spied** (cycle_for_date 6× + normalize_address 44× invoked; net_units deliberately NOT called — gather, not re-derive), Tier-1 568, **live v2 byte-identical (sha `d6a1a960`)**, s0–s7 untouched. All 9 gates (s0–s8) green.
- **NEW finding recorded — UC beds-vs-units measurement basis:** v2 carried **2,628** bed-derived "units" across the 4 UC residences (550/772/750/556), 3 via an ad hoc bed→unit conversion (the same fabrication class as market=units−vli). v3 excludes all 4 (UC exempt from CPRA). proj170 Anchor House has a sourced unit figure (244 apartments, doc 2178) + 772 beds; 165/171/177 hold beds-only (`pending_uc_conversion`).
- **Acquisition queue (added):** UC's official bed→unit conversion / unit counts for 165/171/177.
- **NEXT: S9** — the A2: compare v3's by-cycle completions + BP-credit to the CKAN-mirror oracle (`hcd_apr_mirror.db` = Berkeley's submitted APR). ORACLE GAP: the mirror has NO Table B (RHNA progress absent), so the 492/503 cross-check is soft/text vs the city's separately-published figure. Resume note: `notes/rebuild_resume_S9.md`.

**✅ REBUILD S7 DONE — cycle-scope (`build_v2_from_sources`, gated write to `berkeley_housing_v3.db`).** Snapshot `keep_snapshot_2026-06-17_pre-s7.db` (refuse-to-clobber, survived the idempotency re-run sha-identical). **`s7_cycle` = 2,236 event rows** (1,285 BP + 951 CO), one per `s2_events` BP/CO milestone, tagging the **THREE independent date concepts** the naive `cycle_for_date` conflates: `reporting_year` (Table A/A2 by-year) · `calendar_cycle` (5th/6th @ 2023-01-31) · `in_projection_period` (narrow 2022-06-30→2023-01-30 bool, 162 events) · `rhna_credit_cycle` (building-level, first-BP ≥ 2022-06-30, no cap). **Non-conflation proven: 94 BP events are calendar=5th but credit=6th** (projection-credited). 0 asserted reporting_years (all from is_inferred=0 dates); `is_first_bp` exactly one per BP-building (650 6th / 635 5th credit); **6 CO-only-no-BP → credit NULL flagged** (the 94 no-event pipeline buildings aren't tagged — no event to tag; this corrected Phase A's mislabeled "100"). **S9 cross-check SURFACED, not forced:** cumulative 6th BP-credit 421bldg/1,792u (thru CY2024) · 648/2,419u (thru CY2025) vs city 492/503 — BP is the right milestone (was CO), magnitude doesn't reconcile → S8/S9 scope/population question. VERIFY: integrity ok, idempotent (re-run identical 2,236), Tier-1 568 unchanged, **live v2 byte-identical (sha `d6a1a960…`)**, s0–s6 untouched.
- **`housing_rules` RE-WIRED (the orphaned policy module) + EXTENDED:** added **`rhna_credit_cycle(first_bp_date)`** to `classifiers.py` (sourcing the 2022-06-30 boundary from `PROJECTION_PERIODS`, NOT `RHNA_CYCLES['6th']`=2023-01-31 — the CLAUDE.md:179 non-conflation). `test_s7_gate.py` carries a **TRIPLE wiring guard that spies on all three functions and asserts each is CALLED** (cycle_for_date 2236× · is_projection_period 2236× · rhna_credit_cycle 1285×), not merely imported. All 8 gates (s0–s7) green; smoke test green.
- **QUEUED (anti-drift, noted not done):** refactor `generate_apr_v2.generate_rhna_progress` to **import `housing_rules.rhna_credit_cycle`** instead of inlining the 2022-06-30 boundary (S7 now single-sources it).
- **NEXT: S8** (reconciliation matrix — gathers s2_date_reconcile 3 + s3_stage_reconcile 33 + 2352 Shattuck/Logan-Park + the 492/503 scope question), then **S9** (the A2 vs CKAN-mirror oracle). Resume note: `notes/rebuild_resume_S8.md`.

**✅ G2 DONE — independent-APR narrative (`5cf130f`).** `docs/audit/2026-06-16_G2_independent_apr_narrative.md` — the public/policy story, every claim traceable to a G1 number. Five-point spine: cross-validation (695 matched; 1,119 gap dissolves into 1,223 reconcilable modeling diff, 49u real coverage); proj158 omission (solid; ADUs flagged ambiguous); honest 49u ADU-tail boundary; NOT-more-accurate + full decomposition table; the affordability open-data finding (773 city affordable CO units from deed-restriction docs outside the permit feed = the transparency-ordinance argument). Inflation claim presented as tested-and-withdrawn. NEXT: G2 fronts the JN series.

**✅ G1 DONE — APR reconciliation engine (ours vs city), `c88ef7c`.** `scripts/reconcile_apr_vs_city.py` (read-only: v2 + hcd_apr_mirror; mirror now a legit comparison source). Lineage-aware join (city files prior-APN; we hold current+prior via parcel_lineage), milestone-aligned (CO↔CO), year-aligned (2018-2025). **4 buckets:** MATCHED 695 projects · OURS-ONLY 5/43u (genuine omissions incl. **proj158 39u**) · CITY-ONLY 60rows/656u (49 ADU-tail + 607 re-plats) · AFFORDABILITY-DETAIL (city 773 affordable CO units tier×DR/NDR vs our ~0 = the open-data finding). **GAP fully decomposed to the unit** (city 4,514 − ours 3,395 = 1,119): +607 re-plat artifacts + 616 per-permit/split granularity + 49 ADU-tail − 110 deltas − 43 omissions. **AIRTIGHT CHECK: the "city inflates via multi-counting" claim is REFUTED** — multi-rows are distinct permits/split-children (verified), our model collapses them = OUR under-granularity, not city over-count. **Framing: NOT "more accurate than the city"** — cross-validate on the bulk + caught omissions + honest ADU-tail boundary + affordability open-data finding. Quality bounded by lineage completeness (607 re-plat chunk shrinks as the crosswalk's held re-plats land). NEXT: G2 narrative.

**✅ Q1 DONE — HCD APR (A/A2/B) from v2, exact-column fidelity + v2-path harness (`2a8a7fe`).** `scripts/apr_hcd.py` + `04_reporting/Q1_apr_hcd_from_v2.ipynb`. Reads v2 + housing_rules ONLY (read-only; the CKAN mirror is the column-schema TARGET, never a data source). A2 = the income-tier×DR/NDR×milestone matrix, reshaped from v2. **VALIDATED:** A2 columns = mirror `table_a2` EXACTLY (69/69); matrix CO-cells = 3,611 = all-time CO; cumulative reconciles (703/702, tiles 625/612/530/216, RHNA 1,198/234 VLI). **HARNESS PROVEN:** same tool on a different v2 (pre-ingest snapshot) → 672/2,619, same 69-col structure (the Q2 acceptance test); schema-tolerant (pre-MVP v2 runs, PRIOR_APN degrades to blank). **HONEST data state:** DR/NDR 0% on completions → NDR-default(flagged in NOTES); tier coverage ~36% → uncategorized→ABOVE_MOD(flagged); ACUTELY_LOW/FIN_ASSIST/demo absent → blank-with-provenance. NEXT: G1+G2 (city-comparison) build on this. (World B from the rebuild test: v2 NOT reproducible-from-raw — the corrections-as-declarative-seed Layer-2 is the prereq before "a student runs it from raw".)

**✅ PARCEL-IDENTITY MVP WRITTEN (ADR-003) — commit `a94b8e6`, snapshot `keep_snapshot_2026-06-16_pre-apn-lineage.db`.** The gated write ran + verified.
- **DB now has:** `parcels.apn_raw` (source-faithful, preserved = legacy `apn`) + `parcels.apn_normalized` (Option-B structure-preserving canonical) + `assessing_county`; the county-scoped enforcement **triggers** (live, REJECT A-form `057204600100` / raw / lowercase / dup, ACCEPT B + 48A-alphanumeric); the **`parcel_lineage`** table = **28 candidates** (25 `apn_renumber` from the Phase-2 re-points + 2 `condo_map`[proj179 N/S] + 1 `subdivision_map`[Acheson 178]); the `parcel_apn_prior_current` APR view. **proj178 held:** `apn_normalized=NULL`, `apn_raw` keeps the 4-APN cell (Acheson split deferred to lineage-confirmation).
- **The 25 Phase-2 crosswalk re-points are NOW candidate `apn_renumber` lineage** (status='candidate' until confirmed vs a recorded county map) — not standalone re-points anymore.
- **CANON = Option B** (`to_canonical_apn` emits it): structure-preserving, `057-2046-001-00`, canonical_separator `-` + pattern in `APN_FORMATS['Alameda']`. **All 4 consumers centralized on the ONE function** (per-script canon copies deleted, grep-clean). VERIFY under B (consistent both sides): materialize 672/$1.93B, export 895/672, shake 6/6 + stale_apn 33, fingerprint 888 (apn_raw=888 preserved, B-pattern 887 + 1 NULL), 703/895/672 UNCHANGED, integrity ok.
- **NEXT (lineage growth):** confirm candidates vs a recorded county map (the harvest source = open decision); apply proj179 N/S split (2 project_parcels + materialize multi-parcel SUM) + Acheson 178; promote MEDIUM/LOW crosswalk candidates. **Grow MVP→TARGET additively** (parcel_identifiers time-history, parcel_events, time-versioned geometry — `schema/parcel_apn_lineage_schema_TARGET.sql`).
- **ALSO PENDING (John, unrelated):** assessed-value front-end render + deploy (export→promote→push→purge; aggregate $1.57B→$1.93B on regen); classify exempt set (proj91 vs proj523).
- **Refs:** ADR-003 `docs/audit/2026-06-16_ADR-003_parcel_identity_model.md`; schema `schema/parcel_apn_lineage_schema_{MVP,TARGET}.sql`; migration `scripts/migrate_parcel_identity_mvp.py`; SB-9 rule `classifiers.sb9_countable_units` (lot-split-only=0 units). **GENERALITY GUARD (don't regress):** APNs are ALPHANUMERIC (even Alameda has 25 letter-APNs 48A/48H — never digits-only); the trigger enforces Alameda's REGISTERED B pattern (attributed, county-scoped), county #2 = a registry row not code.

**PARCEL_CROSSWALK Phase 2 — 25 HIGH re-points applied + lineage table (earlier gated write).** Snapshot `keep_snapshot_2026-06-16_pre-crosswalk-high.db`. Commit `fb6a158`.
- **NEW `parcel_crosswalk` table** (prior_apn→current_apn, relationship_type, confidence, evidence, provenance) + **25 HIGH re-points** (4-source convergence). VERIFY: 703/units/895 UNCHANGED, all 25 resolve to BUILT parcels, 0 orphans, integrity ok.
- **CORRECTION mid-write:** original 31→**25**. The assessor canon was COMPONENT-based (BOOK/PAGE/PARCEL/SUB_PARCEL), but those columns are often NULL even when the APN string has the full number (`59-2325-38` → PARCEL=SUB=NULL → component-canon collapsed distinct parcels to `...000`, colliding + false-flagging). **Fixed: authoritative assessor canon now from the APN STRING (segment-parse)** in `build_parcel_crosswalk.py` + `materialize_assessed_value.py`. 6 of the 31 were FALSE_STALE (stored APN already valid; buggy index couldn't see it). FALSE_STALE 3→13.
- **Coverage effect:** re-ran materialize (canon-fixed) → `project_assessed_value` **640→672 rows (91%→96%)**, $1.93B TNV; all 25 flip "pending"→real value (proj895 $99.2M, proj135 $75.8M…); 9 de-list blind-spots. ⚠ the front-end aggregate ($1.57B→$1.93B) updates on the next export regen (deploy).
- **HELD (separate review):** 10 MEDIUM (proj179 N/S split, 512/552/740/751 condo/dedup, Imps=0 lag), 12 LOW (Acheson 900/901/904/905 + proj380/467 address-renumber re-plats), Acheson umbrella 178 split.
- **DETECTOR CANON FIXED (`2773e27`):** folded APN-string canon into `shake_detectors.py` (closes the bug across all 3 consumers). Re-run: **stale_apn 71→33** (25 re-points + 13 false-stale + 5 bad_format drop out; 33 remaining = genuine held MEDIUM/LOW), calibration 6/6, HIGH still reserved (1 shadows), bad_format→0.
- **proj179 (Logan Park) INVESTIGATED — it's a 1→many SPLIT, evidence CONCLUSIVE (held, no write):** entitlement ZP2018-0135 "237 units, Phase I (South) + Phase II (North)"; B2019-05574 = North Building (finaled 2022-01-14 = the co), B2019-05575/proj887(merged,69u) = South Building; two parcels at 2352 Shattuck — **55-1895-41 North $103.7M + 55-1895-42 South $52M** (combined assessed $177.6M, net taxable $178M, est tax $2.22M/yr; North 168u + South 69u = 237). → map proj179 to BOTH (relationship_type='split'); **⚠ proj179 becomes the FIRST multi-parcel COMPLETED project → the assessed-value materialization (currently primary-parcel-only) must SUM multi-parcel** before this re-point, else it undercounts. Awaiting John's go.

**ASSESSED-VALUE / PROPERTY-TAX FEATURE — fact table materialized + wired into both read-paths (earlier).** Gated DB write (snapshot `keep_snapshot_2026-06-16_pre-assessed-value.db`). Commits `4398095` (table+machinery) + `45617b2` (wiring).
- **`project_assessed_value` fact table — 640 rows** (completed projects with a usable assessed value: parcel joins refreshed `berkeley.db` + Imps>0). Per-row: land, imps, assessed_value (=land+imps), total_net_value (net taxable), exemption_amount (raw/unclamped), as_of_date 2026-02, effective_rate_used 0.0125, est_annual_ad_valorem_tax, source, computed_at. **Machinery** `scripts/materialize_assessed_value.py` (idempotent, re-run each assessor refresh). VERIFY: TNV **$1.569B** reconciles, assessed $1.656B, est-tax $19.6M/yr, exemptions 422 +ve / 205 ~0 / 13 −ve / 2 TNV=0; FK clean; idempotent.
- **Decisions:** exemption stored RAW (−ve = roll carries fixtures/personal-property beyond land+imps); **"tax-exempt" display ONLY off `total_net_value=0`** (never the sign); rate = **1.25% ad-valorem APPROXIMATION** (excludes Berkeley flat parcel levies → real bill higher), labeled as such everywhere; **completed-only** (pipeline omitted — declared construction value is a different measure, queued separately).
- **Wired (3 verified steps):** `v_projects_flat` LEFT JOIN (+5 cols; 895/703 unchanged; durable DDL `schema/v_projects_flat_current.sql`) → `export_explorer_data_v2.py` (emits the 6 assessed fields incl. `assessed_tax_exempt`) → `generate_shattuck_label_overlay.py` (`label_text` branches: value/exempt/pending/omit; proj136 → "$85.3M assessed · ~$1.07M/yr", proj179 → "pending", pipeline → omit).
- **FRONT-END RENDER DONE (`5530ff3`, dev only):** per-project expanded-row line (value / tax-exempt / pending / omit branching) + civic aggregate panel ($1.57B net taxable · ~$19.6M/yr est. ad-valorem) + honest 91%-coverage badge. Verified: proj136 $85.3M/$1.07M-yr, proj91/523 Tax-exempt (not "affordable"), proj179 pending, UC/pipeline omitted; JS valid, div 521/521.
- **QUEUED follow-ups:** (1) **classify the exempt set** (proj91 45u affordable vs proj523 1u institutional) BEFORE any journalist-facing "affordable=subsidized" story — store fact now, classify interpretation later. (2) **DEPLOY** — must **re-run the export** so served `explorer_data.js` carries the assessed fields (else the render shows "pending" for all), then promote + push + Cloudflare purge (John's). (3) **coverage 91%→~98% after the parcel crosswalk** (the 53 stale-APN + 9 lag gain rows then). (4) PARKED: pipeline "declared construction value" as a separate labeled feature. ⚠ pre-existing: `schema/views_compat.sql` v_projects_flat copy is stale/drifted (documented).

**ITEM 3 DONE — `scripts/shake_detectors.py` built, calibrated, full-run + findings triaged (earlier).** Deterministic read-only anomaly detector (commits `f4ce9f1` + `c52c61e`; 13 checks, 3-layer APN crosswalk, all FP-filters calibrated — 6/6 known-truth assertions pass). Full run → `data/audit/shake_findings_2026-06-16_full.json`. **Read-only throughout; findings are a triage queue, John decides writes.**
- **PRIORITY 1 — the 6 HIGH built_vs_vacant completions VERIFIED GENUINELY BUILT (the 703 STANDS).** proj134/158/161/174/299/358 (all 2025 COs reading assessor `Imps=$0`) EACH have a **City-FINALED `completes/evidentiary` building permit** (158=B2022-04366 39u congregate finaled 2025-05-06; 134=B2022-05880 8-story 28u; 161=B2023-02975 12u; 174=B2023-02354 5-story 24u after demo B2023-03067; 299=B2021-04892 4u; 358=B2023-06296 ADU conversion). **NONE unbuilt** — `Imps=$0` is **assessor reassessment lag** (parcels last touched 2017-2025 pre/mid-construction; new-build reassessment lags 1-2yr > the detector's 270-day window; proj174 = demo→rebuild dropped Imps to 0). **proj158's city-omission claim STANDS** (the 39u building is real + finaled). NEW CLAUDE.md rule: a finaled permit is the built-signal that overrides `Imps=$0`.
- **PRIORITY 2 — the bulk (66 stale_apn + ~40 stage_skip∩stale_apn + the housing blind-spots) is ONE re-platting root cause → the `parcel_crosswalk` job, NOT piecemeal.** CONFIRMED: proj179 (Logan Park, stored APN absent) resolves to blind-spot parcel **`55-1895-41` ($103.7M built)**; Acheson umbrella proj178/900-905 → the `57-2046-8-x` split parcels (incl. blind-spot 2125 University); 740/751/349 (1444-1446 Fifth), 512/552 → re-platted/split current parcels. The crosswalk's prior-APN→current-parcel lineage **simultaneously** clears stale_apn, makes built_vs_vacant pass, and de-lists the blind-spots. Queued as its own session.
- **PRIORITY 3 — 1 shadow_candidate** (APN `055183001400` + 3u, **proj54/proj62**, no two-permit/two-CO evidence) → genuine dedup candidate (NOT a protected ADU pair) → the merged_into_id dedup discipline, low priority.
- **PRIORITY 4 — cleanup queue:** 11 stage_skip genuine completed-no-BP, 10 monotonicity ordering, 35 address house#-discrepancy, 5 bad-format APN — as capacity allows.
- **Caveats recorded in the findings:** 363 collided canonical keys / 2,677 collapsed parcels (sibling-Imps risk tagged); co_only cohort = 713 (measured); LatestDocumentDate is a recording date. CLAUDE.md: UseCode is a weak housing signal (Imps-magnitude is the proxy); finaled-permit overrides Imps=$0.
- **Detector tuning APPLIED 2026-06-16 (committed):** built_vs_vacant now weights a City-finaled `completes` permit ABOVE the assessor `Imps` reading — completion WITH a finaled permit + `Imps=$0` → `assessor_lag_finaled` / `assessor_lag_demo_rebuild` (low); WITHOUT a finaled permit + not-recent → HIGH. Re-run result: the 6 (134/158/161/174/299/358) all dropped to **low** (174/208 tagged demo→rebuild); **built_vs_vacant now has ZERO HIGH**; the only HIGH anywhere is the 1 shadow_candidate (proj54/62). Demo→rebuild sub-case (`Imps` demo-zeroed, distinct from pure lag, both = built) recorded in CLAUDE.md.

**RHNA-CREDIT METHOD FIXED (backend) + RHNA PROGRESS BAR HELD (front-end) — earlier.** Two-part per John's Decision 1+2. No DB write (generator query + generated artifacts + front-end source only). **Committed to `dev` (`c3e2179` + comment-cleanup `440aa8c`); the RHNA fix + CY2023 are now already live on `origin/main`** (rode in via the curriculum merges; a525a3a abandoned-redundant 2026-06-29 — see *Site / publish state*).
- **Decision 1 — method fixed in `scripts/generate_apr_v2.py` (`generate_rhna_progress`):** RHNA credit now computed from **FIRST building-permit issuance** (`MIN(event_date)` over non-subsidiary `building_permit_issued` events from `project_events`) **+ the `>= 2022-06-30` projection-period boundary** + UC exclusion — replacing the old `v_projects_flat.bp_issued_date` (MAX, no boundary) query that wrongly flipped 5th-cycle-first-permitted projects to 6th on a later revision. **Result: 1,198 units / 234 VLI / 28 projects = 13.4%** (was 1,671 / 320 / 18.7%). Verified: direct query == generator output == regenerated JSON. By-year first-BP: CY2022=62, CY2023=436, CY2024=569, CY2025=131. **⚠ COVERAGE-LIMITED / INTERNAL** — tracked-project BPs only, NOT Berkeley's full ADU/infill permit stream.
- Regenerated `data/apr/{2021..2026}/apr_<y>.json` — semantic diff vs committed is **ONLY** `rhna_credit` (1671→1198, 18.7→13.4, vli 320→234); every other table byte-identical. Copied in surgically (no collateral file churn).
- **Decision 2 — front-end de-misframed (don't publish a coverage-limited / completions-as-RHNA bar):**
  - `docs/explorer.html`: the "RHNA Progress (6th cycle)" **progress bar + %** HELD → replaced with an honest note (target 8,934; underlying measures reported directly as raw counts; no combined "% toward goal" because RHNA credit is BP-earned and our permit coverage is incomplete). Removed the "RHNA progress is measured by completions: ~X%" clause from the APR-tab Key Finding.
  - `docs/explorer.js`: unwired `stat-rhna-completions` / `stat-rhna-pct` / `rhna-progress-bar` / `stat-apr-rhna-pct` (retired `rhnaCompletions`); **kept the CO tiles** (`stat-co-2023..2026`) and the BP panel. JS syntax OK.
  - **KEPT trustworthy:** net-new-CO annual tiles, 703 completions, all-time CO 3,611, BP-issued raw counts.
- **BP PANEL DE-MISFRAMED (John approved):** the "Building Permits Issued (RHNA Credit)" panel — the worst instance (a specific FALSE coverage claim on a journalist-facing tool) — fixed in BOTH `explorer.html` and `explorer_v2.html`: (1) **removed** the false **"captures 83% of city's reported BPs"** note (reality ~28 tracked projects, a small fraction not 83%); (2) **relabeled** "Building Permits Issued (RHNA Credit)" → **"Building Permits Issued — Among Tracked Projects"** + dropped the ✓ + added a coverage-limited subtitle; (3) **kept the raw counts** with a coverage note (BP = subset of city volume / not a complete RHNA figure / CO counts from the complete feed). Verified: no "83%" or "RHNA Credit" live text remains in either file; div balance intact (513/513, 499/499).
- **QUEUED (scope only, don't build):** full city BP-stream acquisition (Berkeley open-data building-permits / Accela BP export incl. the ADU/infill tail) — the prerequisite to ever publish a trustworthy RHNA-progress bar.
- **DONE → SHIPPED:** `c3e2179`/`440aa8c` + CY2023 `a07147c` are **live on `origin/main`** (carried in via the curriculum merges; the RHNA bar is HELD on the live site). The a525a3a staging merge was **abandoned-redundant** 2026-06-29 (see *Site / publish state*).

**R1 COMPLETE — assessor refreshed + re-founded audit + 10 verified re-points (earlier).** The Feb-2026 refresh dissolved the staleness: re-ran the stale-APN audit against current data — **23 of 43 Class-2 "assessor-lagged" RESOLVED** to real built parcels (11 of those = permanent corner-lot dual-address). The earlier rollback proved OVER-CONSERVATIVE (the re-points were right, just unverifiable against 2019 data); with current data they verify. **Gated write (snapshot `keep_snapshot_2026-06-16_pre-reapply.db`): re-applied 10 re-points, all verified against Feb-2026 Imps:**
- **TIER 1 (9):** proj37/98/481/492/493/513 (built condos $130K–$1.07M), **proj899 → 55-1822-9-1 = the $60.1M 82-unit building** (orig APN lacked the `-1` sub-parcel), proj4/55 (In-Review, correct-parcel-vacant-pending).
- **TIER 2 (1):** proj511 → 59-2326-29 ($649K built sibling; the old re-point had picked the vacant 30).
- VERIFY: 8 resolve BUILT + 2 In-Review-correct, 703/units UNCHANGED, integrity ok.
- **DEFERRED (not written, isolated for follow-up):**
  - **proj512/552 — resolve-via-permit:** address has MORE built condo parcels (4/3) than recorded units (2/2) → possible UNIT-COUNT UNDERCOUNT; condo-parcels ≠ dwelling-units → resolve from the permit's dwelling count, hold parcel assignment (source-disagreement rule).
  - **proj358 — recent-lag** (co 2025-05-30, ~6wk): self-resolves when County records it; recheck in months. NOT re-plat.
  - **proj139 — PIPELINE** (status mislabeled "Completed" but co=None, bp 2024-10/entitled 2025-10, under construction); vacant parcel correct (not built yet). NOT re-plat.
  - **proj349 — re-plat/investigate** (co 2019 but parcel vacant in current data → genuine) + the **15 orphaned** (Acheson Bldg B/umbrella proj900/178, completed-2022 proj901/904/905, etc.) → the **crosswalk queue** (prior-APN/split-merge lineage, own session).

**ASSESSOR REFRESH COMPLETE — berkeley.db.parcels now Feb-2026 current (earlier today).** R1 minimal refresh: pulled 29,131 Berkeley parcels from data.acgov.org (Alameda Open Data Hub Parcels, `services5.arcgis.com/ROBnTHSNjoZ2Wm1P/.../Parcels/FeatureServer/0`, modified Feb 2026). Snapshot `keep_snapshot_2026-06-16_pre-assessor-refresh.db`. Phase-1 gate confirmed proj136 (APN 57-2046-1) **Imps $70.4M = BUILT** vs our stale 0/vacant. Geometry pulled WGS84 (outSR=4326), projection-verified (proj136 centroid 37.87280,-122.26811 = the confirmed corner). **Rebuilt parcels + parcels_arcgis** (B3 columns preserved; **BuildingAr DROPPED → Imps>0 is the built-signal**; bonus BOOK/PAGE/PARCEL/SUB_PARCEL pre-split + Land/Imps/TotalNetValue + LatestDocumentDate; corridor+LotSize carried forward by APN). **Other tables PRESERVED** (zoning_districts 42, corridor_boundaries 3, development_potential 41, parcel_zones 29024, rent_control 1098, licenses 13004 — all unchanged). **v2.parcels.apn UNTOUCHED** (primary). VERIFY PASS: 94% Imps>0, integrity ok, **cross-walk now DETERMINISTIC** via BOOK/PAGE/PARCEL (proj136 component-build 057204600100 == v2.parcels.apn). BuildingAr-drop gated: only display-use in 1 notebook, no logic → clean.
- CLAUDE.md updated: refreshed-Feb-2026, DATE_UPDAT-is-sparse-last-change (not snapshot date), Imps-is-built-signal (not LatestDocumentDate), corner-lot dual-address PERMANENT (refresh doesn't fix), guard shrinks to County's processing lag.
- **NEXT (held for John's review):** re-found the stale-APN audit against the refreshed reference — how many of the 43 Class-2 "assessor-lagged" now resolve to real parcels (the measure of what the refresh dissolved). **QUEUED (own session):** parcel_crosswalk (prior-APN + split/merge lineage) — the durable re-platting fix; refresh gives it a current baseline + BOOK/PAGE/PARCEL + LatestDocumentDate to diff against. Harvester sub-record fix still queued. ⚠ minor: parcel_zones still links the old 29024 set (preserved as-is; a future re-derive updates it).

**APN AUDIT ROLLED BACK — root cause found: berkeley.db was a ≤2019 ArcGIS cache (earlier today).** John's manual find on proj136 (stored APN `057204600100` IS the correct 1951 Shattuck corner lot, which the assessor addresses as "2108 Berkeley Way / vacant") exposed that the Item-2-A stale-APN audit was founded on a **2019-08-26 assessor snapshot, ~5 yr stale** — so every post-2019 building reads vacant/mis-addressed, and "address↔APN mismatch" was a FALSE-FLAG, not a wrong APN. **Phase-B gated write (snapshot `keep_snapshot_2026-06-15_pre-apn-rollback.db`):**
- **Rolled back ALL 15 APN re-points** to their original stored APNs (the method was unreliable → revert all its outputs to PRIMARY data). **Kept only 2 affirmatively-justified:** proj902 (Acheson Bldg D, documented re-plat 010→011-01) + proj839 (stored `2030 Bancroft` genuinely wrong-area vs `2662 Hilgard`).
- **proj136: lat/lon FIXED** (37.87284184,-122.2680886 — was wrongly copied from 1950 Shattuck across the street); **APN unchanged** (`057204600100` correct, triple-confirmed: stored + John's manual + corner-lot LotSize 17,497).
- VERIFY ALL PASS: 15 restored to original, 902/839 stand, proj136 APN unchanged + marker corrected, **703/units UNCHANGED** (APNs/lat-lon don't touch counts), integrity ok.
- **CLAUDE.md updated:** the 2019-snapshot root cause + the corrected stale-APN classes (mismatch = FLAG-FOR-REVIEW never auto-re-point; only documented re-plats safe; stored APN is PRIMARY).
- **2 follow-on tasks queued (NOT this write):** (1) **HARVESTER FIX** (engineering) — `harvest_plansets` scrapes the MASTER's attachments only, never iterates `url_discovery`'s REV/DEF sub-records → **misses revision docs on every multi-rev project** (ZP + B); plus drop the ZP-assert + use module=Building + relax the >5MiB filter for B-permits. proj136's REV14 PDF→R2 waits on this. (2) **ACQUISITION:** refresh `berkeley.db` from a CURRENT Alameda assessor snapshot → dissolves the whole "assessor-lagged" set + lets the APN audit be re-founded on data that postdates construction.

**DEDUP MERGES #2 COMPLETE — 3 merges from permit evidence; B-permit harvester PROVEN (earlier).** Verified the Building-module harvester is the ORIGINAL/proven engine (url_discovery defaults module=Building; inspection_scraper/test_fetch all Building; the ZP plan-set *document* engine is the later extension — CC's earlier "B-adaptation deferred" was backwards). Validated end-to-end: `discover_url('B2021-04893')` → CapDetail gave Work Location `1951 Shattuck`, "12-story 179,680 GSF", Finaled. Permit WorkDescriptions resolved the dedup queue; merged (snapshot `keep_snapshot_2026-06-15_pre-dedup2.db`, merged_into_id discipline, FK re-point-before-retire):
- **544←852** (1157 Francisco): proj852's B2021-02937 = "accessory building + hot tub" (NOT a dwelling) → subsidiary; permit+doc+CO-event re-pointed to 544.
- **179←887** (2352 Shattuck): proj887 = "Phase II South Building" of **Logan Park** (proj179, 237u, ZP2018-0135) → shadow; permit+doc re-pointed; 887's own wrong parcel 871 dropped.
- **113←118** (2138 Kittredge): proj118 = `(id:118)` de-dup artifact → absorbed. **⚠ UNIT COUNT 73-vs-66 UNRESOLVED** — neither had a B-permit for the units; the **ZP/entitlement doc settles it** (flagged for the ZP/Planning harvest, NOT the B-permit batch). Kept 113's 73 provisionally.
- **PROTECTED 751/740** (1444 Fifth): permits prove **Building C (1,990sf SFD) + Building D (1,712sf SFD)** = two real dwellings, distinct COs — another shadow-rule save (the collision-hold was right).
- VERIFY ALL PASS: 703 / units UNCHANGED, survivor co_dates unchanged (CO events safe — linked to ambiguous permits, view-filtered), absorbed dropped, evidence re-pointed (544←accessory permit, 179←phase-II permit), 0 orphans, ADU pairs+751/740 intact, integrity ok.
- **NEXT (b):** Class-2 parcel batch (~6 high-value: proj136/901/900/904/905/898 + 178 umbrella) — discover→CapDetail→**parcel-section read** (the APN that resolves the re-point; proj136 = "is 2108 Berkeley Way the right corner lot or NULL-until-assessed?") + building-final + PDF→R2. Harvester proven, ready. Dedup queue now CLEAR (544/852, 179/887, 113/118 done; 751/740 protected).

**APN RE-POINT COMPLETE (Item 2-A write) — 17 of 19 Class-1 re-pointed; Acheson block UNBLOCKED (earlier).** Snapshot `keep_snapshot_2026-06-15_pre-apn-repoint.db`. Per-project in-place UPDATE of the primary parcel APN (rowcount==1, all parcels exclusive). **A new-APN collision check held 2 of the 19** (would have collided with an existing project's parcel): **proj887** (2352 Shattuck South) → APN already used by **proj179** (North/South two-building OR shadow — review); **proj751** (`1444 Fifth [B2019-01349]`) → already used by **proj740** (shadow/dedup — the `[B...]` suffix is a de-dup artifact). Both → dedup/review queue. **17 written + VERIFIED:** all 17 new APNs resolve in the assessor, project_parcels intact, **703/units UNCHANGED** (APN doesn't touch completion), integrity ok. **Acheson Bldg D proj902 → `057 204601101` (57-2046-11-1, 2111 University) — now joins the assessor; block-sweeps can see it.** proj839 book-change (055→058) confirmed exclusive + written. proj136 stays Class-2 (harvest).
- **NEXT:** Class-2 harvest approach (43 targets incl. proj136 + Acheson umbrella 178/Bldg-B 900 — build the B-permit harvester vs CIC batch); then Item 3 (`scripts/shake_detectors.py`). **Dedup/review queue now:** 113/118, 544/852, **proj887/179**, **proj751/740**.

**STALE-APN AUDIT COMPLETE (Item 2-A, read-only/staged) — full class surveyed, two-class split (earlier).** Deterministic cross-DB audit of all 892 projects' primary APN vs the Alameda assessor. **Found the naive "strip non-digits" cross-walk is broken** (gave 890/892 false-dead); needs 3 normalization layers (assessor hyphen→12-digit segment-pad, v2's own inconsistent apn storage, address ordinal-word↔number + tolerance). After proper normalization: **830 CLEAN · 19 CLASS-1 (exact-address re-points, SAFE to stage) · 43 CLASS-2 (harvest/permit-doc)**. Staged → `data/staging/stale_apn_audit_2026-06-15.json`.
- **CLASS 1 (re-platted, address-resolvable — stage re-points):** incl. **Acheson Bldg D proj902** (`2111 University`→`57-2046-11-1`), proj887 (2352 Shattuck, BA25k), proj139, + small westside infill. The **exact house number** is the safe discriminator (re-plats keep the number; wrong-parcel matches drift).
- **CLASS 2 (HARVEST-queue — permit-doc only):** incl. **proj136** (1951 Shattuck — only near-match is the too-small 1950 Shattuck *across the street*, the trap the audit kept almost falling into), **Acheson umbrella proj178 + Bldg B proj900** (re-plat renumbered, no exact match), proj901 (142u), the big In-Review/Entitled (proj1 739u, proj151 Ashby BART 618u, proj4, proj17, proj20-22), + odd "0 X" addresses. **43 targets → "many" → per the decision rule, worth BUILDING the B-permit harvester adaptation** (vs piecemeal CIC).
- CLAUDE.md updated: the 3-layer cross-walk fix + the two-class stale-APN distinction + "never blanket-re-point by nearest-address" rule. proj136 wrong-APN re-point HELD (correctly Class-2).
- **NEXT:** decide Class-1 re-point write (gated; Acheson Bldg D + the 18 others) + the Class-2 harvest approach (build harvester vs CIC batch); then build Item 3 (`scripts/shake_detectors.py`, all 8 years — the stale-APN check baked in as a standing detector). Holds: 113/118, 544/852.

**DEDUP MERGE COMPLETE — 4 phantom shadows merged, armed 72u double-count defused (earlier today).** Shake-the-DB calibration (4-family agent hunt, CY2024 + 2 blocks) found the armed shadows; merged with a NEW standing mechanism. Snapshot `keep_snapshot_2026-06-15_pre-dedup.db`. **Added `projects.merged_into_id`** (soft-retire/dedup-provenance field) + filtered `v_projects_flat WHERE merged_into_id IS NULL`. Merged FK-re-point-before-retire: **96←138** (2099 MLK, armed 72u — proj96 real, proj138 stub/phantom; re-pointed 138's construction_start, dropped stub CO), **25←115** (2455 Telegraph), **127←162** (2820 San Pablo), **86←109** (2740 Shasta empty). **PROTECTED (the discipline's big catch): ADU pairs 624/869, 645/880, 362/888 — two real permits + two distinct COs = two real buildings (main+ADU), NOT shadows; merging would have erased 3 real ADUs.** VERIFY ALL PASS: 703 / 625-612-530-216 / RHNA 3611 **UNCHANGED** (absorbed weren't counted), survivors present, absorbed dropped from view, 6 ADU records intact, 0 orphan FKs, integrity ok. CLAUDE.md updated with the SHADOW-vs-ADU rule, `merged_into_id` soft-retire method, APN-stability caveat, structural facts (`units_affected` 100% NULL → D6 impossible from events; CO-only cohort 185-279+280-899 → funnel meaningless), consolidated UC rule.
- **NEXT:** Item 2 (Acheson re-point 178/900/902 → 57-2046-8-4/-9/-11-1 + full stale-APN class audit + proj136 wrong-APN re-point); then build Item 3 (deterministic `scripts/shake_detectors.py`, all 8 years, findings file). **HOLDS for John's decision:** 113/118 (2138 Kittredge units 73-vs-66 + state conflict), 544/852 (1157 Francisco — subsidiary-vs-2nd-unit). View/structural fixes queued: bp_issued_date materialization gap, proj126 status mislabel, proj183/184 is_primary.

**UNITS=0 SWEEP COMPLETE on dev (latest) — 41 undercounted units recovered.** Surveyed the full class of counted-completed projects with `total_units`=0/NULL: **4** projects, ALL classified **FIX** (real completions miscounted as 0 — none legitimately-zero, none net-loss). Snapshot `keep_snapshot_2026-06-15_pre-units0-sweep.db`. Set `project_versions.total_units` (the field `v_projects_flat` reads, per the proj170 lesson) + `unit_program`/affordability where present, cited to each completes-permit WorkDescription:
- **proj900** (2145 University, Acheson Bldg B, B2015-02998 "35 NEW RESIDENTIAL UNITS") → **35**. Represented via `project_versions` only, matching sibling **proj902** (Acheson Bldg D, 68u, also no unit_program) — avoids asserting a market tier on an Acheson building likely carrying inclusionary BMR.
- **proj465** (739 Channing, B2019-02831 "Building B: 4 Unit Apartment Building") → **4**.
- **proj208** (469 Kentucky, B2023-04389 new SFR + JADU; B2023-04472 demolished the existing SFR) → **1 NET** (JADU is the +1; rebuilt SFR replaces the demolished one — HCD net-new).
- **proj94** (2145 Grant, B2019-01597 "Add new home on the rear of lot") → **1** (purely net-new; no demo/offset on the parcel — confirmed).
- **VERIFY:** per-year NON-UC CO units rose — CY2021 312 (+1), CY2022 695 (+35), CY2023 **625** (+4), CY2025 **530** (+1); CY2024 612 / CY2026 216 unchanged. **Project COUNT 703 UNCHANGED** (already-counted projects gaining units). **RHNA completed 3570→3611** (+41, city projects, RHNA-counted). units=0 query now returns **0** remaining.
- ⚠ Affordability tiers for proj465/proj900 are placeholder/untiered (no BMR split data; ABOVE_MOD defaulted only where `unit_program` rows existed: proj94/208/465) — the TOTALS are solid; tier splits deferred (same broader tier-completeness gap). Prior-sweep's 486 units (Kittredge 169/Shattuck 163/Univ 82/MLK 72) already populated, not in this set.

**ANCHOR HOUSE (proj170) BED-COUNT CORRECTION + primary-source citation (earlier today).** Added the **Anchor House FAQ** (capitalstrategies.berkeley.edu/anchor-house-faq) as v2 `documents` id **2178**, under a NEW vocab type **`official_source`** (id 24 — first of a class of authoritative primary-source pages). Corrected proj170 from the bogus `300` (a ratio-estimate placeholder, "neither beds nor apartments") to the cited **772 beds / 244 apartments** (47 studio + 30 2BR + 3 3BR + 164 4BR). Snapshot `keep_snapshot_2026-06-15_pre-anchor-house-doc.db`. The write touched **3 fields** (`project_versions.total_units`, `unit_program.unit_count`, `unit_program_affordability` ABOVE_MOD — all 300→772, cited to doc 2178); **the verify caught that the first pass missed `project_versions.total_units`** (the field `v_projects_flat` actually reads — the `SUM(unit_count)` in the view is only for income tiers), fixed in a corrective transactional write. Effects: explorer proj170 **300→772**, **pipeline 16,572→17,044** (+472, UC counted in pipeline); **RHNA completed STILL 3,570** and **explorer 2024 STILL 612** (proj170 UC-excluded from RHNA — the exclusion is robust to the data value); tiers==total (772). ABOVE_MOD tier flagged NOMINAL (UC isn't above-mod housing; set only for tiers==total, never enters an RHNA figure). UC-exclusion rule now carries its PRIMARY-SOURCE *why* in the `generate_apr_v2.py` `UC_EXCLUDE` comment ("UC Regents approve + UC issues its own building permit").
- ⚠ **KNOWN DISPLAY ISSUE (deferred, must not be lost):** the explorer renders proj170 as "772 **units**" — it should read "772 **beds**". Data is correct; the display needs **UC-aware beds-labeling** (`is_uc_project` → "beds"). Its own task — the completion of this correction.
- ⚠ **OTHER UC TOWERS (165/171/177 = 550/750/556) are also beds-mislabeled-as-units placeholders** ("Bedroom distribution unknown; placed as 1BR"). They're UNDER CONSTRUCTION (no CO) so they don't affect completed counts — flag for the SAME beds-correction + own capital-strategies official_source citation LATER (not this write).

**UC-EXCLUSION FIX COMPLETE on dev (earlier today) — APR now obeys the documented rule.** UC student housing is exempt from city permitting and does NOT count toward the 8,934 RHNA allocation; the explorer applied this, `generate_apr_v2.py` did not. Added a flag-based `uc_project` exclusion (via `project_classifications`, NEVER a hardcoded id — `UC_EXCLUDE` constant, single definition) to all **5 RHNA-counting queries** (Table A2 CO-issued, RHNA completed, RHNA bp/credit, Table B, developer summary); the **PIPELINE total is left unfiltered** (UC belongs in the pipeline). Script commit `edff054` (snapshot `keep_snapshot_2026-06-15_pre-uc-exclusion.db`, DB byte-identical — script-only). **Acceptance GATE PASS:** Table A2 2024 **912→612** (count 86→85, proj170 dropped), other years unchanged (2023=621/2025=529/2026=216); **RHNA completed 3870→3570** (−300 exactly = proj170's 300 beds); **pipeline 16572 unchanged** (UC retained); Table B RHNA-credit **1671 unchanged** (proves no UC-BP slipped — the 3 dormant UC towers 550/750/556u can't silently count later). **Explorer↔APR now AGREE per year (621/612/529/216).** Only completed UC = proj170; the other 3 (165/171/177) have no CO. ⚠ Note: explorer's **703** completed-project tracker still counts proj170 as a built project (units excluded); APR Table A2 excludes it entirely (count 85) — deliberate tracker-vs-RHNA-accounting split, not a bug. **PENDING (John):** the dev→main deploy merge `77459e4` predates this fix → must be **re-merged** to carry `edff054` + the UC-regen before push. _(SUPERSEDED 2026-06-16: `edff054` is on `origin/main` `7e445a3` — re-merged + pushed.)_

**DEV↔MAIN RECONCILIATION COMPLETE on dev (earlier today).** A cherry-pick to `main` aborted on structural divergence; both branches had moved from merge-base `1bcddba`. Read-only survey (`docs/audit/2026-06-15_dev_main_divergence_survey.md`) found: the canonical DB is **untracked/shared**, so no data work was ever at risk — only scripts + generated outputs. main's 15 dev-lacking commits classified; **the 3 contested files all resolve to dev**: `export_explorer_data_v2.py` is a strict **superset** (main's full income-tiers + dev's co_date/status), `explorer.js` already carried main's `6b6b6bd` R2-first block (c1), and `generate_apr_v2.py` has the `2024-01-01` stub-guard main lacks (c2 — earlier reversed-diff call corrected). New shared bug found+fixed: **c3 RHNA stub-leak (line 368)** — proj137/138's `2024-01-01` stubs inflated the headline RHNA completed total; guarded → **4024→3870 (−154)**.
- **7 commits on dev (none pushed):** `320f5c1` reconcile(c1 explorer.js + media rule) · `cd01b64` docs(survey+harvest audit) · `91c0a62` cleanup(mp4 → YouTube) · `9d170c1` kml(geometry/tour source) · `bd1b69a` chore(gitignore scratch) · `6eab22b` fix(RHNA L368) · regen(this commit).
- **Full regen + 5-point verify PASS** (snapshot `keep_snapshot_2026-06-15_pre-rhna-line368-fix.db`, DB byte-identical after read-only regen): **(1)** explorer published **703** (902 projects, 2 stubs excluded) · **(2)** full tiers render (proj36 vli16/mkt136=152, proj8 vli22/mod8/mkt212=242) · **(3)** **75 r2.dev** doc links displayed via c1 (82 url-linked of 2039) · **(4)** Table-A2 2024 excludes proj137/138 (co_issued_in_year=86) · **(5)** RHNA **3870** in every regenerated `apr_*.json`.
- **PENDING (John):** the dev→main merge (dev wins the 3 scripts, regenerate generated files; survey confirms nothing-else-main-only) + push/Cloudflare purge. Media rule recorded in CLAUDE.md (mp4→YouTube/untracked; KML source→tracked).

**INGESTION channel loaded (D8) — 38 feed-resident completions appended.** EVIDENCE-layer append (snapshot `keep_snapshot_2026-06-15_pre-ingest.db` sha `67c63383`): +38 permits, +17 new projects, +38 co_events, +17 versions; counted-completed **674 → 705 (+31)** (7 existing-links already counted). ~698 units incl. Acheson Commons + the 44/50/70/82/117/142-unit buildings. Non-circular: selected by feed Finaled-date + own description classifies completes (`112cb03`), never CKAN. 21 existing-links APN-verified (0 mismatch); 18 DECISIONS-holds intact; evidentiary basis from feed Finaled, note "CPRA Finaled <date>". The held REV (B2022-01742-REV01) correctly excluded (master already in v2 — double-count trap).
- **STEP-6 proof: match ROSE every year (2018 89→91, 2019 84→91, 2020 90→92, 2021 83→91, 2022 79→88, 2025 91→93), gap shrank.** we-have/city-lacks +1 in 2021/2025 = year-attribution (NOT over-ingestion). **ACCEPTED by John 2026-06-15** — feed Finaled-date is the truth; re-dating to the city's year would be the circularity the whole session guarded against. The ingest STANDS.
- **Phase-4 findings logged from this ingest:**
  - COUNTING-CONVENTION (cycle-boundary year-attribution): **B2016-02230** (056193502800, new SFR — our feed-finaled 2021-04-21 vs city CY2022); **B2023-04389** (062294502800, new 3-story SFR — our feed-finaled 2025-12-11 vs city CY2024). Same real completion, adjacent-year disagreement.
  - CITY-UNDER-REPORT (independence finds — city's APR lacks ENTIRELY): **APN 057207300500 / B2022-04366** = a **39-unit** building (CO 2025-05-06) the city omits — the headline result; and **proj83 SFR** (063298803800). Both evidence-backed on our side, absent from CKAN.

**3-item pass (2026-06-15):**
- **ITEM 1 (DONE, written):** appended `+ passed final building inspection` to the **5** retry-corroborated buildings (snapshot `keep_snapshot_2026-06-15_pre-append5.db` sha `49e6b5bb`); count 705 unchanged; **9/10 large buildings now dual-source** (B2014-02844 the lone single-source).
- **ITEM 2 (STAGED on dev `2dd3434` — push/purge are John's):** regen → **published 703** (raw view 705, 2 stubs rejected), CO stat == map markers == 703 (coherent). Explorer diff: committed-stale 672 → **703 (+31)**. APR 2023/2024/2025 regenerated (per-year refined by feed-finaled MAX-co_date: 100/86/98). **Prose audit CLEAN** (no hardcoded completion number in served HTML; the explorer_data.js hits are data values, not prose). The committed `docs/explorer_data.js` now reflects 703. **Live site still shows old number until John pushes + purges.** _(SUPERSEDED 2026-06-16: this stage was pushed via `77459e4`→`7e445a3`; `origin/main` now serves 703 — see the current *Site / publish state* above.)_
- **ITEM 3 (PARTIAL stage — manifest skeleton ready, PDF pull needs a build):** target list refined to **6 genuine "is-it-a-dwelling" conversions + the kitchen-REV** (dropped proj13-restaurant + proj90-subpanel). Staging dir `~/berkeley-data-staging/pdfs/permits/` + skeleton `data/staging/r2_manifest.csv` (7 rows, all PENDING). **B-permit discovery confirmed working** (probe found capID). BUT the proven doc-harvest engine (`harvest_plansets.py`) is **ZP/Planning-tuned** (asserts ZP, plan-keyword+>5MiB) — the B-permit plans/CO pull needs `harvest_record` adapted to `module_hint='Building'` + B-permit attachment selection (the iframe/download mechanism generalizes; discovery proven). **Did NOT fake a harvest with the wrong-tuned engine** — the actual PDF pull is a focused next build. Then John runs `upload_harvest_to_r2.py` (his creds).

**Approved bundle WRITTEN (2026-06-15, snapshot `keep_snapshot_2026-06-15_pre-bundle.db` sha `7254011f`):** A) 4 large buildings got `+ passed final building inspection <date>` basis-notes (142/117/68/14u; verdict unchanged). D1) proj83 version units 0→1 (data-error fix). D2) ingested proj154's real master **B2021-02905** (87 affordable units, completes/evidentiary, completion 2025-02-24 via finaled deferred-submittal) → proj154 now counts via a real permit, **OUTLIER resolved**. D3) flagged 5 `@2024-01-01` events `event_date_precision='year'` (the 51 `@2025-01-01` were already flagged). Count **705 unchanged** (proj154 already counted); ACCURACY CY2025 we-have/city-lacks **stayed 3 — no over-claim**; 18 holds intact; +1 permit/+1 event.
**Harvester retry DONE: 5/6 newly corroborated** (discovery worked — earlier no-capID was transient) — B2016-00895(82u,2022-04-20), B2019-01950(78u,2021-07-16), B2016-03471(70u,2019-09-30), B2016-04483(50u,2019-11-15), B2017-01850(10u,2021-11-10). B2014-02844(44u) still no building-final. **Combined 9/10 large buildings inspection-corroborated.** These 5 basis-note appends are **STAGED, not written** (need John's nod — same trivial pattern as the approved A 4).

**HARVEST extraction (2026-06-15, read-only/staged — superseded by the writes above for A/D1/D2/D3).**
- **A) Large-building inspection corroboration**: harvested 10 ingested big buildings. **4/10 have a passed BUILDING-final (staged basis-note add, not written)**: B2019-03862 (142u, 2022-09-21), B2019-00478 (117u, 2021-10-05), B2015-03005 (68u Acheson-D, 2022-03-04), B2018-02291 (14u, 2022-05-13). 1 scraped-no-bldg-final (B2014-02844 44u, 106 insp — retry). **5 discovery-failed (no-capID, old B2016/17 permits)**: B2016-00895, B2019-01950, B2016-03471, B2016-04483, B2017-01850 — retry harvester.
- **B) PDF-to-R2 — BLOCKED: R2 credentials not in CC env (John owns R2 uploads).** Staged 8 scope-unresolved garage/storage/conversion permits needing a plans/CO PDF (proj256/262/421/437/796/481 + 2 non-housing). John runs the harvester PDF-to-R2 (or provides creds).
- **C) Held REV B2022-01742-REV01**: master IS in v2 (proj256, ambiguous garage→workspace, **NOT counted** — its co suppressed). The REV adds a kitchen = a MODIFICATION of an existing-uncounted project, not a standalone completion. Not a double-count (proj256 uncounted), but ingesting it = a scope call (is garage+kitchen a dwelling?). **John decides.**
- **D1) 2025 independence finds — BOTH GENUINE (not doubling):** proj83 SFR (B2024-02570, completes/evidentiary, inspection-confirmed 2025-11-10) and **proj158 39-unit congregate (B2022-04366, completes/evidentiary, finaled 2025-05-06)** — city has these parcels at EARLIER milestones (2024/2023) but **never as a CO**. Headline city-omission finds. ⚠ proj83 version units=0 (data error, should be 1).
- **D2) proj154 (87-unit, counted via NULL-permit CO)**: its real master **B2021-02905 IS in the feed** (not in v2, with finaled DEF/REV subs 2025-02-24) → **ingestible** to give proj154 a real completes permit; master itself lacks a clean feed finaled-date. **John: ingest the master?**
- **D3) date-stub precision**: propose `event_date_precision='year'` on **56 unflagged stubs** (51 @2025-01-01 + 5 @2024-01-01, mostly `application_submitted`). Staged, not written.

**Verdict layer — 8-year backfill COMPLETE.**
- All **956 permits classified** by `permit_role_classifier @ 112cb03`; verdict+basis materialized into the existing `permits` columns (no new schema).
- Distribution: **completes 693 · does_not 106 · ambiguous 157**. Basis: **evidentiary 671 · description_only 284 · human_override 1** (≈97% of completes evidentiary).
- **Counted-completed = 674** (`v_projects_flat.co_issued_date`, verdict-driven); **published = 672** (explorer/APR reject the `2024-01-01` migration stub). **CY2023/2024/2025 = 103/86/94.**
- **18 DECISIONS-layer holds preserved** (12 human-holds, 5 harvester-inspection, 1 proj34 human_override `@1154b9e`). `verdict_by`: 938 `@112cb03` + tagged holds; zero stale.
- Evidence layer untouched throughout: events 3873 / permits 956 / versions 883 / affordability 890.
- Rollback: `keep_snapshot_2026-06-15_pre-8yr-backfill.db`.

**Classifier — Phase-1 hardening done & verified.**
- `112cb03` (committed dev): sixth-pass FIX-E (ADU/conversion/abbreviation blind-spots) + Phase-1 trade/demo/minor leads + demo-then-build pre-check. **85/85 self-tests**, AGENT-1-VERIFY independent PASS (0 real completions lost, 0 false admitted across 823).

**Sweep — Phase 2-MONITOR FULL 2018-2025 tuned pass COMPLETE (8 detectors, read-only).** Thresholds confirmed; ran across all 8 years.
- **ACCURACY**: match 79-94%/yr, **all sub-90 = categorized COVERAGE gap not correctness** (we-have/city-lacks=0 in 7/8 years; 100% evidentiary every year). 2025 has +2 we-have/city-lacks (NEW — investigate).
- **D8 channel-split (the acquisition list)**: 99 missing completions 8-yr = **69 INGESTION (in feed, load) + 30 ACQUIRE (CPRA request)**. ~70% closes by loading the feed. Completion-match gap is consistent (NOT collapsing in recent years); the housing-permit backlog grows (137→964) but is mostly under-construction/un-matched, not completed.
- **PLACEHOLDER**: stubs concentrate 2024(46)/2025(51) — recent entitlement-date placeholders (NEW pattern). **D5**: 0-2/yr (consistent). **OUTLIER (de-noised)**: 0 except 2025 proj154 (counted, no completes sibling — NEW). **D6**: 0 all years — structurally under-powered (CPRA vs description NOT independent; needs assessor). **D7/DEPENDENCY**: 103 mis-binned / 0 stale.
- **NEW patterns (older-year blind spots)**: (1) 2025 +2 city-lacks-we-have; (2) 2024-25 stub concentration; (3) proj154 no-completes-sibling; (4) D6 non-independence.
- **Calibration calibration (2018-2019 detail)** retained in git history.
- **D7-SCOPE**: 103 planning records (ZP/PLN/DRCF) mis-binned in the completion-ambiguous set → **real harvest queue = 54 B-permits** (26 terse-candidate + 28 genuine-uncertain), not 157.
- **PLACEHOLDER**: 91 year-precision event-date stubs (51 `@2025-01-01`, 40 `@2024-01-01`) + 33 zero-unit projects. (CO count already rejects the 2 CO stubs; the rest are entitlement/Table-A date-quality.)
- **ACCURACY** (vs CKAN reconcile-target): CY2018 **89%**, CY2019 **84%** — gap is **entirely COVERAGE** (we-have/city-lacks = 0; city-has/we-lack = 7/17), **100% evidentiary** on our side. Below-90 = a categorized coverage finding, not a correctness failure.
- **D5-TEMPORAL**: 13 ordering violations, mostly the `2025-01-01` entitlement-stub class (cross-confirms PLACEHOLDER); 2-3 genuine (proj91, proj161).
- **D8-COMPLETENESS** (parse corrected & complete): both feed files parsed (header @ `PermitNumber` row, stdlib) → **30,764 unique B-permits** (sanity confirmed). Per-year **RAW gap** ~3,600/yr (mostly non-housing) vs **HOUSING gap** (UnitsAdded>0/ADU/new-dwelling): 137(2018)→964(2024), growing. **D8↔ACCURACY CONFIRM** by APN: the city-has/we-lack completion gap self-categorizes — 14/24 (2018-19) = **ingestion-backlog** (permit already in feed, load it), 10/24 = **acquire** (absent from feed → pre-window CPRA). = the Phase-4 acquisition list, derived. (Feed dates are Excel serials — convert on any future ingest.) 13 orphan completions; Table B absent from mirror (known).
- **OUTLIER**: too loud — fires on expected main+subsidiary mixed-verdict and the bimodal ADU+tower size tail. **Needs tuning.**
- **DEPENDENCY**: 0 stale-source fires + the **`housing_rules` false-absent meta-catch** (a builder almost recomputed canonical cycle/tier logic inline off `ls scripts/housing_rules.py` — it's a package dir, committed `7165f3b`). First recorded DEPENDENCY catch.
- **D6-CONSISTENCY**: under-powered for SFR/ADU years (no multi-unit description counts; assessor lacks reliable unit counts).

**Site / publish state (2026-06-16) — verified against `git ls-remote`.**
- Completion display **derives from `co_date`** (`export_explorer_data_v2.py`); CO stat == map markers by construction. Non-v2 export sequestered. **Published completion count = 703** (raw view 705, 2 migration stubs rejected). The committed `docs/explorer_data.js` is **current with the DB** (regen diff = timestamp-only; **895 markers**, dedup'd).
- **`origin/main` = `d50a510` (verified `git ls-remote` 2026-06-29)** carries the 703 publish +
  income-tiers/R2 links + **the RHNA-honesty + CY2023 fix** (RHNA bar HELD live — `origin/main:docs/explorer.js`
  has the "RHNA progress BAR HELD" marker; `440aa8c` rode in via the curriculum merges) + the **Data Science
  Curriculum** (`539173b` + ~9). **The live site is NOT overclaiming RHNA — already fixed.**
- **~~a525a3a staged deploy~~ ABANDONED 2026-06-29 — REDUNDANT.** Its RHNA + CY2023 payload is **already
  on `origin/main`** (440aa8c is an ancestor of main). Also stale/non-FF (main moved `7e445a3→d50a510`); the
  `/tmp/berkeley-main-deploy` worktree is **gone** (purged). **Nothing to push or purge for a525a3a.**
- **Assessed-value/property-tax explorer feature — READY ON DEV, deploy-to-main PENDING (John):**
  - **dev feature-complete:** `45617b2` (export wiring + `v_projects_flat`) + `5530ff3` (render,
    `docs/explorer.{html,js}`) + `62d2554` (data: 672 assessed values in BOTH `explorer_data_v2_working.js`
    + served `explorer_data.js`). All on dev, **none on `origin/main`.**
  - **⚠ PIPELINE GOTCHA (cost a 3-round discovery — recorded so it isn't re-learned):**
    `export_explorer_data_v2.py` hardcodes `BASE_DIR=/Users/johngage/berkeley-data` and writes
    **`docs/explorer_data_v2_working.js`** (a STAGING file), **NOT** the served `docs/explorer_data.js`.
    Promotion to served = a **MANUAL hand-copy** (`_v2_working.js` → `explorer_data.js`), no automated step.
    ⟹ **worktree-hostile** (the script always writes the main tree) and **"regen" alone does NOT update the
    served file — you must copy.** (CLAUDE.md elides this: it says `explorer_data.js` "generated by
    export_explorer_data_v2.py", omitting the `_v2_working.js` staging + hand-copy.) **`62d2554` already did the
    promote+commit → NO fresh regen needed for this deploy** (data exists, committed, on dev).
  - **DEPLOY PATH (John, when ready):** cherry-pick the **3** commits (`45617b2`, `5530ff3`, `62d2554`) onto
    current `main` (`d50a510` — preserves curriculum, conflict-free per the divergence check) → `push origin
    main` → **Cloudflare purge `explorer.html` + `explorer.js` + `explorer_data.js`**. **NO regen step** (data
    is in 62d2554). **Verify-live:** a completed project shows a `$` assessed value, the civic aggregate
    renders, pipeline/UC projects show blank (correct by design — assessed is completed-only).
  - **⚠ 5 unrelated dirty WIP files on dev** (D6/D7 notebooks, `classifiers.py`, `v2_corrections_seed.csv`,
    `shake_findings_…_full.json`) — **NOT part of this deploy, leave untouched.** They blocked an in-place
    `checkout main` this session; still need their own disposition (stash/commit/discard) someday.
- **⚠ DIVERGENCE (reconcile before any dev→main):** curriculum (`539173b` + ~9) is **MAIN-ONLY** (never merged
  back to dev); **dev** has the 3-commit assessed-value feature (`45617b2`+`5530ff3`+`62d2554`) + this session's v4/docs/notes (not served). `dev→main` is
  **non-FF and would LOSE the curriculum** — don't blind-push. Fix: merge `origin/main` into `dev` so dev is the
  superset again, then dev→main is a clean FF.

---

## Next steps (current queue, 2026-06-16)
0. **DEPLOY (John):** assessed-value/property-tax feature is **READY ON DEV** (3 commits `45617b2`+`5530ff3`+`62d2554`; data committed, **no regen needed**). Cherry-pick the 3 onto `main` (d50a510, conflict-free) → push → purge `explorer.{html,js}` + `explorer_data.js`. See *Site / publish state* for the pipeline gotcha + verify-live. (a525a3a abandoned-redundant; the dev↔main curriculum divergence is a SEPARATE hygiene item — **NOT a blocker** for this cherry-pick.)
1. **`parcel_crosswalk`** (prior-APN + split/merge lineage) — the **durable re-platting fix**; absorbs the **15 orphaned APNs** (Acheson Bldg B/umbrella proj900/178, completed-2022 proj901/904/905, proj349 re-plat) + gives APN-joins a stable identity. R1's refreshed assessor + BOOK/PAGE/PARCEL + LatestDocumentDate is the baseline to diff against. Own session.
2. **Full-city-BP-stream acquisition** (Berkeley open-data/Accela BP feed incl. the ADU/infill tail) — **the prerequisite for a trustworthy RHNA progress bar** (currently HELD; tracked-project BP credit is coverage-limited at 1,198/13.4%).
3. **HARVESTER sub-record fix** — `harvest_plansets` scrapes only the MASTER's attachments, never iterates `url_discovery`'s REV/DEF sub-records → misses revision docs on multi-rev projects (ZP + B); also drop the ZP-assert, use module=Building, relax the >5MiB filter for B-permits. proj136 REV14 PDF→R2 waits on this.
4. ~~**Item 3 — `scripts/shake_detectors.py`**~~ **DONE 2026-06-16** (built, calibrated, full-run, triaged — see top entry). Findings file `data/audit/shake_findings_2026-06-16_full.json` is the standing triage queue; re-run any time (read-only). Most findings route to the `parcel_crosswalk` (#1 queue item).
5. **proj512/552 unit-count via permit** — address has more built condo parcels (4/3) than recorded units (2/2); resolve dwelling count from the permit, hold parcel assignment (source-disagreement rule).
6. **Small view/data fixes:** `bp_issued_date` materialization gap; proj126 status mislabel; proj183/184 `is_primary`.
- **Downstream deliverable (after correctness clears):** the per-year APR↔CKAN reconciliation (generate_apr_v2 → diff vs CKAN read-only target → categorize COVERAGE / CITY-UNDER-REPORT / COUNTING-CONVENTION), built on the D7 bijection.

## Parked
- Optimizer watchers (ACQUISITION-YIELD) — next sweep.
- **5-project pre-window CPRA request** (proj175/481/505/525/555 — `B2016/2017` permits the harvester can't reach).
- **proj117 / proj32 (the two 0-inspection harvester extractions)** — **RETRY THE HARVESTER FIRST** (per the new CLAUDE.md rule: no-capID/0-result is often transient — the 2026-06-15 retry resolved 5/6). Only escalate to CIC if a retry still returns 0. Low priority, uncounted either way.
- Exclude the **103 D7 planning records** from the completion harvest queue (queue hygiene).

## Open decisions / risks
- **a525a3a ABANDONED (redundant)** — its RHNA/CY2023 content already shipped to `origin/main` via the curriculum merges. Open deploy item is now `5530ff3` (property-tax) + the dev↔main reconciliation — see *Site / publish state*.
- **OUTLIER threshold un-tuned** — fires on expected patterns; calibrate before the full run.
- **D6 needs a third independent unit source** — assessor unit counts unreliable; D6 weak in SFR years.
- **Year-precision entitlement date stubs** (51 `@2025-01-01` + 40 `@2024-01-01` events) — data-quality issue on the Table-A/cycle side, not yet addressed; affects cycle-segmentation precision.
- **`contested` basis deferred (0)** — awaits post-harvest reconciliation with genuinely-independent third sources (staff reports / AHCPs / inspections); never from CKAN-disagreement (circularity).

---
*Prior narrative PROGRESS retained in git history (rewritten as a current-state snapshot 2026-06-15; current-state sections — top, Site/publish state, Next steps, Open decisions — reconciled 2026-06-16 to the actual git/deploy + RHNA state. The dated entries below the top are a historical log; their point-in-time numbers, e.g. the 674/672/705 ingest-era counts, are NOT current — current published = 703.)*
