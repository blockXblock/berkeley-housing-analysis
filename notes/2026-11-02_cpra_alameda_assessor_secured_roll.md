---
title: "CPRA draft — Alameda County Assessor: current secured roll with owner names (Berkeley)"
date: 2026-11-02
type: note
status: SUBMITTED 2026-11-02 as Alameda County NextRequest #26-1199 (Assessor)
area: notes
---

# CPRA draft — Alameda County Assessor: current secured roll with owner names

**Why.** The bond map (`docs/maps/bond_incidence.html`) shows assessed values from the County's February 2026 parcel
feed, but owner names from the City's TaxParcel layer, frozen 2017-11-09 (`data/reference/berkeley_parcel_owners_2026-08-13.csv`).
14,481 of 29,134 Berkeley parcels have had a document recorded since then; 1,229 had a priced sale in 2023–25. The County
publishes no names online (verified 2026-09-07: the Parcels layer has no name field, the 2025-26 secured roll's
`Attention_Name` is empty on all 29,163 Berkeley rows, the transfer list has no name column). Since 2026-11-02 the map
labels each name's vintage; this request replaces the 2017 names with current ones.

**Where to send it.** The County takes public records requests through its NextRequest portal; each department keeps
its own records, so address it to the **Assessor's Office**. The Assessor also sells the secured roll (parcel number,
owner name, situs address, assessed values) as a data product under its "Data for Sale" fee schedule: the request
asks for the record and accepts that price if it is the route. Owner names on the roll can also be read free in person
at the Assessor's public records section in Oakland. Fee amount not confirmed; check the schedule before filing.

---

## Request text

> Under the California Public Records Act (Gov. Code § 7920.000 et seq.), I request an electronic copy of the
> **current secured local assessment roll** (the 2026–27 roll, or the most recent roll the Assessor maintains) for
> parcels in the **City of Berkeley** (or, if a city subset is not practical, for the whole county), including for
> each parcel:
>
> 1. Assessor's parcel number;
> 2. **Assessee / owner name(s)** as they appear on the roll;
> 3. Situs address;
> 4. Mailing address;
> 5. Land, improvement and total assessed values, and exemptions (homeowners' and other);
> 6. Tax rate area;
> 7. Most recent recorded document number and date, and the date of the last change in ownership, if maintained.
>
> I request the data in its native electronic format (e.g., CSV, Excel or a fixed-width text file with its record
> layout) per Gov. Code § 7922.570, with the file's record layout or data dictionary.
>
> The assessment roll is a public record (Rev. & Tax. Code § 408 makes other assessor records confidential, not the
> roll itself). If the Assessor provides this data through its fee schedule for roll data, please tell me the price
> and the ordering procedure; if any field is withheld, please produce the rest and identify what was withheld and
> the legal basis.
>
> If an extract of the current roll would require a new compilation, I would accept the roll as the Assessor already
> maintains it.

---

## After submitting
- **Filed 2026-11-02: #26-1199** (alamedacountyca.nextrequest.com, department Assessor).
- **2026-11-03: CLOSED with a fee offer, no files.** Staff: the secured/unsecured roll for the WHOLE county on CD or USB,
  **$20.00 per roll year**, by check/cashier's check/money order payable to Alameda County Assessor, mailed to 1221 Oak St.,
  Room 145, Oakland, CA 94612 (out-of-state checks must clear first). Free alternative they cite: the secured roll on
  data.acgov.org, "excluding ownership information" (= the Secured_Tax_Roll layer we already pull). Next: John confirms via
  the thread that names + mailing are included, which roll year, and the format/layout, then mails the check.
- **John 2026-11-05: buy BOTH years, 2025-26 and 2026-27 ($40.00).** 2025-26 lines up with the roll layer we already
  hold (same vintage, so names join to values 1:1); the pair shows which parcels changed owner over the year.
- Log the request number and date here and in `data/raw/cpra-downloads/README.md` (or a new
  `data/raw/alameda_assessor/README.md` for County productions).
- Watch Gmail for the County's NextRequest mail (memory: fulfillments have sat unfetched for weeks).
- On receipt: pin the file by SHA-256, cross-walk with `housing_rules.to_canonical_apn`, and rebuild the owner layer
  (`build_parcel_facts.py`, then `gen_bond_incidence.py`, `gen_ownership_map.py`, and v4's `load_parcels` owners
  input) so every owner name carries its roll year.
