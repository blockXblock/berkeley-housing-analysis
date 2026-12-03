"""corridor_note_forecast.py -- figures for docs/corridors-2026-12.html (the 2026-12-01 corridors vote note). Read-only.

Live v4: completed units by year and building size (non-UC), first-BP -> completion times, the not-yet-complete stock,
and a 2027-2030 completion estimate in two whole scenarios (expected / slow).

Method (stated on the page):
  * 5+ unit buildings ALREADY under construction: completion year = first-BP date + the record's median BP->completion
    time for its size class (completions 2022-26); 'slow' case = + the 75th percentile. A building never inspected adds
    half a year. A date already past rolls to 2027. 3051 Adeline (no inspection since 2021) is left out.
  * NEW 5+ starts: none of the 6,854 entitled units is assumed to start beyond the recent pace -- 2026's 155 units
    (low) to the 2022-25 average (high) -- finishing 1.8 years after the start (start 2027 -> done 2029).
  * 1-unit (ADU/house) and 2-4 unit: the 2022-25 range of completions per year, held flat.
  * The rezoned opportunity sites: 0 (no project filed; at today's market no corridor parcel pencils at any height).
"""
import hashlib
METHOD = __doc__
import sqlite3, collections, statistics, json, datetime as dt
DB = 'databases/berkeley_housing_v4.db'
con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
SHA = hashlib.sha256(open(DB, 'rb').read()).hexdigest()[:16]

def cls(u):
    if u is None: return '?'
    return '1 unit (ADU/house)' if u <= 1 else '2-4 (middle)' if u <= 4 else '5-19' if u <= 19 else '20-49' if u <= 49 else '50+'
ORDER = ['1 unit (ADU/house)', '2-4 (middle)', '5-19', '20-49', '50+']

S = con.execute("""
SELECT s.structure_id, s.status, s.completed_on, me.source_record_key,
       (SELECT SUM(unit_count) FROM units u WHERE u.structure_id=s.structure_id) units,
       (SELECT MIN(e.event_date) FROM events e WHERE e.source_record_key=me.source_record_key AND e.event_type_code='permit_issued') issued,
       (SELECT MAX(e.event_date) FROM events e JOIN structure_events se ON se.event_id=e.event_id
          WHERE se.structure_id=s.structure_id AND e.event_type_code='inspection') last_insp,
       (SELECT p.rhna_excluded FROM project_structures ps JOIN v_projects p ON p.project_id=ps.project_id
          WHERE ps.structure_id=s.structure_id LIMIT 1) uc
FROM structures s JOIN events me ON me.event_id=s.master_event_id""").fetchall()

out = {}
# 1. completed units by year x class
done = collections.defaultdict(collections.Counter)
for sid, st, co, pk, u, iss, li, uc in S:
    if st == 'complete' and co and co >= '2018' and not uc:
        done[co[:4]][cls(u)] += u or 0
print("completed units by year (non-UC):")
print("year  " + "  ".join(f"{c[:12]:>12}" for c in ORDER) + "   total")
for y in sorted(done):
    print(y, "  ".join(f"{done[y][c]:>12}" for c in ORDER), f"{sum(done[y].values()):>7}")
out['completed_by_year'] = {y: dict(done[y]) for y in done}

# 2. durations issue -> completion, by class, for completions 2022-2026
dur = collections.defaultdict(list)
for sid, st, co, pk, u, iss, li, uc in S:
    if st == 'complete' and co and iss and co >= '2022' and not uc:
        d = (dt.date.fromisoformat(co[:10]) - dt.date.fromisoformat(iss[:10])).days / 365.25
        if d > 0: dur[cls(u)].append(d)
print("\nyears from first BP issued to completion (completed 2022-26):")
for c in ORDER:
    v = sorted(dur[c])
    if v: print(f"  {c:20} n={len(v):4}  p25 {v[len(v)//4]:.1f}  median {statistics.median(v):.1f}  p75 {v[3*len(v)//4]:.1f}")
out['duration_years'] = {c: {'n': len(dur[c]), 'median': statistics.median(dur[c]) if dur[c] else None} for c in ORDER}

# 3. not-yet-complete stock by class x issue year x activity
today = dt.date(2026, 12, 3)
stock = []
for sid, st, co, pk, u, iss, li, uc in S:
    if st != 'complete' and not uc:
        quiet = (today - dt.date.fromisoformat(li[:10])).days if li else None
        stock.append(dict(sid=sid, status=st, permit=pk, units=u, cls=cls(u), issued=iss, last_insp=li, quiet_days=quiet))
print("\nnot yet complete (non-UC), by class: structures / units; active = an inspection in the last 365 days")
for c in ORDER:
    r = [x for x in stock if x['cls'] == c]
    act = [x for x in r if x['quiet_days'] is not None and x['quiet_days'] <= 365]
    noinsp = [x for x in r if x['quiet_days'] is None]
    print(f"  {c:20} {len(r):4} / {sum(x['units'] or 0 for x in r):5}u   active {len(act):3} / {sum(x['units'] or 0 for x in act):5}u"
          f"   never inspected {len(noinsp):3} / {sum(x['units'] or 0 for x in noinsp):4}u   by status {collections.Counter(x['status'] for x in r)}")
big = sorted([x for x in stock if (x['units'] or 0) >= 5], key=lambda x: -(x['units'] or 0))
print("\n5+ unit buildings not yet complete:")
for x in big: print(f"  {x['permit']:14} {x['units']:4}u issued {x['issued']} last inspection {x['last_insp']} {x['status']}")
P = {'summary': out, 'stock': stock}

# ---- forecast
cby = P['summary']['completed_by_year']
MED = {'5-19': 2.4, '20-49': 1.7, '50+': 1.8}
P75 = {'5-19': 3.0, '20-49': 2.6, '50+': 3.5}
today = dt.date(2026, 12, 3)
YEARS = ['2027', '2028', '2029', '2030']

def yr(issued, add):
    d = dt.date.fromisoformat(issued[:10]) + dt.timedelta(days=add * 365.25)
    return str(max(d, dt.date(2027, 1, 1)).year)

uc = {'mid': dict.fromkeys(YEARS, 0), 'slow': dict.fromkeys(YEARS, 0)}
rows = []
for s in P['stock']:
    if (s['units'] or 0) < 5 or s['permit'] == 'B2016-03160':
        continue
    pad = 0.5 if s['last_insp'] is None else 0
    m, sl = yr(s['issued'], MED[s['cls']] + pad), yr(s['issued'], P75[s['cls']] + pad)
    rows.append((s['permit'], s['units'], s['issued'], m, sl))
    for case, y in (('mid', m), ('slow', sl)):
        if y in uc[case]: uc[case][y] += s['units']
for r in sorted(rows, key=lambda r: r[2]): print(r)
print('5+ under construction, expected:', uc['mid'], ' slow:', uc['slow'])

hist = [cby[y] for y in ('2022', '2023', '2024', '2025')]
def rng(key): v = [h.get(key, 0) for h in hist]; return min(v), max(v)
adu, mid = rng('1 unit (ADU/house)'), rng('2-4 (middle)')
starts_low, starts_high = 155, round((377 + 399 + 589 + 398) / 4)
print('ADU range', adu, 'middle range', mid, 'new 5+ starts/yr', starts_low, starts_high)

adu_mid, mid_mid = round(sum(adu) / 2), round(sum(mid) / 2)
out = {}
for y in YEARS:
    new = (y in ('2029', '2030'))
    exp = adu_mid + mid_mid + uc['mid'][y] + (starts_high if new else 0)
    slow = adu[0] + mid[0] + uc['slow'][y] + (starts_low if new else 0)
    out[y] = dict(one_unit=adu_mid, two_to_four=mid_mid, five_plus_building=uc['mid'][y],
                  five_plus_new_starts=starts_high if new else 0, corridor_rezoned=0, expected=exp,
                  slow=slow, slow_parts=dict(one_unit=adu[0], two_to_four=mid[0], five_plus_building=uc['slow'][y],
                                             five_plus_new_starts=starts_low if new else 0))
    print(y, out[y])
print('4-year totals: expected', sum(v['expected'] for v in out.values()), ' slow', sum(v['slow'] for v in out.values()))
json.dump(dict(v4_sha=SHA, completed_by_year=P['summary']['completed_by_year'], duration_years=P['summary']['duration_years'],
               forecast=out, five_plus_under_construction=rows, method=METHOD),
          open('data/derived/corridor_note_forecast_2026-12-03.json', 'w'), indent=1, default=str)
print('wrote data/derived/corridor_note_forecast_2026-12-03.json')
