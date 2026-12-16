"""github_traffic_snapshot.py -- keep GitHub's repo traffic numbers before they expire.

GitHub's traffic API holds only the last 14 days (views, clones, top 10 paths, top referrers). Run weekly
(launchd: ~/Library/LaunchAgents/com.berkeleybuild.github-traffic.plist) so the windows overlap and nothing is lost.

Writes, under data/audit/github_traffic/:
  raw/<date>.json  -- the four API responses, exactly as returned (append-only, one per run)
  daily.csv        -- one row per day: views/uniques, clones/uniques. A day seen in several runs keeps the
                      value from the newest run (GitHub only finalizes a day once it is over).
  paths.csv        -- per run: the top paths with their 14-day counts (snapshot_date, path, title, count, uniques)
  referrers.csv    -- per run: the top referring sites (snapshot_date, referrer, count, uniques)
Uniques are per day or per 14-day window as GitHub reports them; they cannot be summed into unique people.
Needs a gh login with the `repo` scope (gh auth login -h github.com --web).
"""
import csv
import datetime as dt
import json
import shutil
import subprocess
from pathlib import Path

REPO = "blockXblock/berkeley-housing-analysis"
OUT = Path(__file__).resolve().parents[1] / "data/audit/github_traffic"
GH = shutil.which("gh") or "/opt/homebrew/bin/gh"
ENDPOINTS = ("views", "clones", "popular/paths", "popular/referrers")


def api(endpoint):
    r = subprocess.run([GH, "api", f"repos/{REPO}/traffic/{endpoint}"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"gh api traffic/{endpoint} failed: {r.stderr.strip() or r.stdout.strip()}")
    return json.loads(r.stdout)


def append(path, header, rows):
    """Add this run's rows; a re-run on the same day replaces that day's rows rather than doubling them."""
    today = rows[0][0] if rows else None
    old = list(csv.reader(path.open()))[1:] if path.exists() else []
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(r for r in old if r[0] != today)
        w.writerows(rows)


def main():
    today = dt.date.today().isoformat()
    data = {e: api(e) for e in ENDPOINTS}
    (OUT / "raw").mkdir(parents=True, exist_ok=True)
    (OUT / "raw" / f"{today}.json").write_text(json.dumps({"repo": REPO, "fetched": today, **data}, indent=1))

    daily_path = OUT / "daily.csv"
    days = {}
    if daily_path.exists():
        days = {r["date"]: r for r in csv.DictReader(daily_path.open())}
    for kind in ("views", "clones"):
        for d in data[kind][kind]:
            row = days.setdefault(d["timestamp"][:10], {"date": d["timestamp"][:10]})
            row[kind], row[f"{kind[:-1]}_uniques"] = d["count"], d["uniques"]
            row["seen_in_run"] = today
    cols = ["date", "views", "view_uniques", "clones", "clone_uniques", "seen_in_run"]
    with daily_path.open("w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(sorted(days.values(), key=lambda r: r["date"]))

    append(OUT / "paths.csv", ["snapshot_date", "path", "title", "count", "uniques"],
           [(today, p["path"], p["title"], p["count"], p["uniques"]) for p in data["popular/paths"]])
    append(OUT / "referrers.csv", ["snapshot_date", "referrer", "count", "uniques"],
           [(today, r["referrer"], r["count"], r["uniques"]) for r in data["popular/referrers"]])
    print(f"{today}: 14-day views {data['views']['count']} ({data['views']['uniques']} unique), "
          f"clones {data['clones']['count']} ({data['clones']['uniques']} unique); daily.csv has {len(days)} days")


if __name__ == "__main__":
    main()
