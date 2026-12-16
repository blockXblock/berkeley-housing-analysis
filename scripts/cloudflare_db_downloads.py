"""cloudflare_db_downloads.py -- keep a record of who fetches the public database from berkeleybuild.com.

Cloudflare (Free plan) keeps per-request analytics for 31 days, then drops them. Run weekly (launchd:
~/Library/LaunchAgents/com.berkeleybuild.github-traffic.plist, after github_traffic_snapshot.py).

Each run fetches every COMPLETE day (UTC) not yet saved, back to the 31-day limit, one day per query: a
day-sized query is sampled far less than a month-sized one (a 30-day query missed both 2026-12-10 requests).
Where Cloudflare itself stored only a sample, `count` is its estimate and `sample_interval` says so (2026-11-22:
one stored row standing for ~10). Referrer is not available on the Free plan.

No IP addresses are fetched or stored: the repo is public.

Writes, under data/audit/cloudflare_db_downloads/:
  raw/<day>.json  -- the API's rows for that day, as returned (an empty list is a day with no requests)
  requests.csv    -- one row per request group: datetime, path, method, status, bytes, country, user_agent,
                     count, sample_interval

Auth: wrangler's own login (`wrangler login`), refreshed by running `wrangler whoami` first.
"""
import csv
import datetime as dt
import json
import re
import shutil
import subprocess
import urllib.request
from pathlib import Path

ZONE = "5a4a9915b271b81d8b854e1d5667b90e"        # berkeleybuild.com
PATHS = ("/data/berkeley_housing_public.db",)
RETENTION_DAYS = 30                                # Cloudflare: notOlderThan 31 days; stay inside it
OUT = Path(__file__).resolve().parents[1] / "data/audit/cloudflare_db_downloads"
WRANGLER_CFG = Path.home() / ".wrangler/config/default.toml"
COLS = ["datetime", "path", "method", "status", "bytes", "country", "user_agent", "count", "sample_interval"]


def token():
    subprocess.run([shutil.which("wrangler") or "/opt/homebrew/bin/wrangler", "whoami"],
                   capture_output=True, text=True, check=True)          # refreshes an expired OAuth token
    m = re.search(r'^oauth_token\s*=\s*"([^"]+)"', WRANGLER_CFG.read_text(), re.M)
    if not m:
        raise SystemExit("no wrangler login: run `wrangler login`")
    return m.group(1)


def query(tok, day):
    nxt = day + dt.timedelta(days=1)
    paths = json.dumps(list(PATHS))
    q = (f'{{ viewer {{ zones(filter:{{zoneTag:"{ZONE}"}}) {{ httpRequestsAdaptiveGroups(limit:10000, '
         f'orderBy:[datetime_ASC], filter:{{datetime_geq:"{day}T00:00:00Z", datetime_lt:"{nxt}T00:00:00Z", '
         f'clientRequestPath_in:{paths}}}) {{ count avg {{ sampleInterval }} sum {{ edgeResponseBytes }} '
         f'dimensions {{ datetime clientRequestPath clientRequestHttpMethodName edgeResponseStatus '
         f'clientCountryName userAgent }} }} }} }} }}')
    req = urllib.request.Request("https://api.cloudflare.com/client/v4/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    if d.get("errors"):
        raise SystemExit(f"{day}: {d['errors'][0]['message']}")
    return d["data"]["viewer"]["zones"][0]["httpRequestsAdaptiveGroups"]


def main():
    (OUT / "raw").mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(dt.timezone.utc).date()
    have = {p.stem for p in (OUT / "raw").glob("*.json")}
    todo = [today - dt.timedelta(days=i) for i in range(RETENTION_DAYS, 0, -1)]
    todo = [d for d in todo if d.isoformat() not in have]
    if not todo:
        print("nothing new"); return
    tok = token()
    new = []
    for day in todo:
        rows = query(tok, day)
        (OUT / "raw" / f"{day}.json").write_text(json.dumps(rows, indent=1))
        for r in rows:
            x = r["dimensions"]
            new.append({"datetime": x["datetime"], "path": x["clientRequestPath"],
                        "method": x["clientRequestHttpMethodName"], "status": x["edgeResponseStatus"],
                        "bytes": r["sum"]["edgeResponseBytes"], "country": x["clientCountryName"],
                        "user_agent": x["userAgent"], "count": r["count"],
                        "sample_interval": r["avg"]["sampleInterval"]})
    path = OUT / "requests.csv"
    old = list(csv.DictReader(path.open())) if path.exists() else []
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(sorted(old + new, key=lambda r: r["datetime"]))
    gets = sum(int(r["count"]) for r in new if r["method"] == "GET" and str(r["status"]) == "200")
    print(f"{todo[0]}..{todo[-1]}: {len(todo)} days, {len(new)} request groups, ~{gets} successful downloads")


if __name__ == "__main__":
    main()
