---
title: "CPRA draft — building-permit report refresh, July 2026 to date"
date: 2026-10-30
type: note
status: SUBMITTED 2026-11-02 as City of Berkeley NextRequest #26-3442 (main request; the optional second request not yet filed)
area: notes
---

# CPRA draft — building-permit report refresh, July 2026 to date

**Why now.** v4's permit issuance and final dates stop at the #26-1971 production: issued through 2026-07-07,
finaled through 2026-07-06 (`data/raw/cpra-downloads/README.md`). Gmail holds no NextRequest mail since
2026-09-20, so nothing is pending. A real-time APR needs the completions since July. The CapDetail harvest
(2026-10-30, `scratch/2026-10-30/capdetail_under_construction/`) reads the tracked projects' own pages; this
request is the full feed, including the ADU/infill tail we do not track as projects.

**What the last production taught (folded into the wording):**
- It had no status column (the "current permit status" item was not honored), so an expired or cancelled permit
  looks like an open one.
- In the 2023-25 re-run, 278 permits gained `Finaled Status = Finaled` with **no Finaled Date**. A completion
  without a date can't be placed in an APR year.
- No certificate-of-occupancy date: the CapDetail workflow has a separate "Certificate of Occupancy" task, which
  the report omits.
- Applicant/contractor and fees were requested twice and not produced.

Same shape as #26-1971 on purpose: a re-run of a report the City has produced three times is fast to fulfill.
The window starts 2026-01-01, not 2026-07-08, so the overlap refreshes statuses and dates the City has filled
in since (as the 2023-25 re-run did).

---

## Request text

> Under the California Public Records Act (Gov. Code § 7920.000 et seq.), I request a report similar to the
> "BP Annual Permit Report" produced to me in response to Request #26-1971 (produced July 7, 2026, covering
> post dates January 1, 2025 through July 7, 2026), for the period **January 1, 2026 through the date this
> request is fulfilled**, in the same electronic format (Excel). The overlap with the prior production is
> intentional: it captures permits issued or finaled since July 7 and updates the status of permits produced
> earlier.
>
> Please include the same columns as the prior production, and in addition, if at all possible:
>
> 1. **Current permit status** (e.g., issued, finaled, expired, cancelled, withdrawn). My prior request asked
>    for this field; the production included only issuance and finaled status.
> 2. **Finaled date for every permit marked finaled.** In the July 7 re-run of the 2023–2025 report, 278
>    permits were marked "Finaled" with no finaled date.
> 3. **Certificate of Occupancy date**, where one was issued (the permit workflow includes a separate
>    "Certificate of Occupancy" task).
> 4. **Applicant and contractor name** and **total fees assessed**, which the underlying system maintains and
>    which my prior requests sought.
>
> I request the export as an electronic record in its native format per Gov. Code § 7922.570. If any of the
> additional fields cannot be produced, please produce the report with the fields that can be, and identify
> which fields were omitted and why, rather than delaying the production.
>
> Please also identify any filter or selection criteria the report applies (permit types, record statuses, or
> categories excluded).

---

## Optional second request (separate, so it can't slow the first)

> Under the California Public Records Act, I request any written policy, schedule or practice under which the
> City publishes or produces building-permit issuance and completion data on a recurring basis (for example, a
> monthly export, an open-data feed, or the data used to prepare the City's Housing Element Annual Progress
> Report), and, if such a recurring export exists, the most recent instance of it.

*Why:* an APR that stays current shouldn't depend on filing a CPRA every quarter. Either answer helps: an
existing export means we can ask for it routinely; none means the City compiles its APR without one (the
mayor-deck open-data ask).

---

## After submitting
- **Filed 2026-11-02: #26-3442** (cityofberkeleyca.nextrequest.com), with "Excel, or CSV if easier". The recurring-data
  request is still to file.
- Log the request number and date here and in `data/raw/cpra-downloads/README.md`.
- Watch Gmail for `from:nextrequest.com` "[Document Released]" (memory: fulfilments have sat unfetched for weeks).
