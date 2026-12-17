"""Draw assets/streak.svg from GitHub contribution data. No third-party packages.

    GITHUB_TOKEN=... python scripts/streak.py <login> assets/streak.svg
"""
import datetime as dt
import json
import os
import sys
import urllib.request

BG, LINE, DIM, TXT = "#0B0E13", "#263040", "#6B7685", "#E6EDF3"
OR, CY = "#FF5F1F", "#22D3EE"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
W, H, X0, X1, Y = 1200, 250, 120, 1080, 122

QUERY = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){createdAt
contributionsCollection(from:$from,to:$to){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""


def gql(token, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "streak-svg"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors") or not body.get("data", {}).get("user"):
        raise SystemExit(f"GraphQL failed: {body.get('errors') or 'no user'}")
    return body["data"]["user"]


def fetch(login, token, today):
    days, year, first_year = {}, today.year, None
    while first_year is None or year >= first_year:
        u = gql(token, {"login": login, "from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"})
        first_year = int(u["createdAt"][:4])
        for w in u["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                days[dt.date.fromisoformat(d["date"])] = d["contributionCount"]
        year -= 1
    return days


def stats(days, today):
    active = sorted(d for d, c in days.items() if c > 0 and d <= today)
    if not active:
        raise SystemExit("no contributions found")
    runs, start, prev = [], active[0], active[0]
    for d in active[1:]:
        if (d - prev).days != 1:
            runs.append((start, prev)); start = d
        prev = d
    runs.append((start, prev))
    longest = max(runs, key=lambda r: ((r[1] - r[0]).days, r[1]))
    last = runs[-1]
    current = last if (today - last[1]).days <= 1 else None
    total = sum(c for d, c in days.items() if d <= today)
    return {"first": active[0], "total": total, "longest": longest, "current": current}


def render(s, today):
    span = max((today - s["first"]).days, 1)
    x = lambda d: X0 + (X1 - X0) * (d - s["first"]).days / span
    n = lambda r: (r[1] - r[0]).days + 1
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" font-family="{MONO}" role="img" '
         f'aria-label="{s["total"]} contributions since {s["first"]}. Longest streak {n(s["longest"])} days. '
         f'Current streak {n(s["current"]) if s["current"] else 0} days.">',
         '<defs>' + "".join(
             f'<pattern id="{i}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="8" stroke="{c}" stroke-width="1.5" opacity=".6"/></pattern>'
             for i, c in (("hc", CY), ("ho", OR))) + '</defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" fill="none" stroke="{LINE}"/>',
         f'<text x="60" y="44" font-size="13" fill="{CY}" letter-spacing="2">THE RECORD · WHAT GITHUB SAW</text>',
         f'<line x1="60" y1="{Y}" x2="{W-60}" y2="{Y}" stroke="{LINE}" stroke-width="1.5"/>']

    def band(r, pat, col, label, above):
        a, b = x(r[0]), x(r[1])
        w = max(b - a, 6)
        a = min(a, X1 - w)
        o.append(f'<rect x="{a:.1f}" y="{Y-16}" width="{w:.1f}" height="32" fill="url(#{pat})"/>')
        for xx in (a, a + w):
            o.append(f'<line x1="{xx:.1f}" y1="{Y-22}" x2="{xx:.1f}" y2="{Y+22}" stroke="{col}" stroke-width="2"/>')
        mid = min(max(a + w / 2, 230), W - 230)
        if above:
            o.append(f'<text x="{mid:.1f}" y="{Y-34}" font-size="13" fill="{col}" text-anchor="middle" letter-spacing="2">{label}</text>')
            o.append(f'<text x="{mid:.1f}" y="{Y-52}" font-size="12" fill="{DIM}" text-anchor="middle">{r[0]} → {r[1]}</text>')
        else:
            o.append(f'<text x="{W-60}" y="{Y+50}" font-size="15" fill="{TXT}" text-anchor="end" font-weight="700">{label}</text>')
            o.append(f'<text x="{W-60}" y="{Y+70}" font-size="12" fill="{DIM}" text-anchor="end">{r[0]} → {r[1]}</text>')

    band(s["longest"], "hc", CY, f'LONGEST STREAK · {n(s["longest"])} DAYS', True)
    if s["current"]:
        band(s["current"], "ho", OR, f'current streak · {n(s["current"])} days', False)
    else:
        o.append(f'<text x="{W-60}" y="{Y+50}" font-size="15" fill="{TXT}" text-anchor="end" font-weight="700">current streak · 0 days</text>')
    o.append(f'<line x1="{X0}" y1="{Y-22}" x2="{X0}" y2="{Y+22}" stroke="{TXT}" stroke-width="2"/>')
    o.append(f'<line x1="{X1}" y1="{Y-22}" x2="{X1}" y2="{Y+22}" stroke="{TXT}" stroke-width="2"/>')
    o.append(f'<text x="60" y="{Y+50}" font-size="15" fill="{TXT}" font-weight="700">{s["total"]:,} contributions</text>')
    o.append(f'<text x="60" y="{Y+70}" font-size="12" fill="{DIM}">since {s["first"]}</text>')
    o.append(f'<text x="{W-60}" y="{H-20}" font-size="11" fill="{DIM}" text-anchor="end">as of {today} UTC</text>')
    o.append('</svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    login, out = sys.argv[1], sys.argv[2]
    today = dt.datetime.now(dt.timezone.utc).date()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is not set")
    s = stats(fetch(login, token, today), today)
    print({k: str(v) for k, v in s.items()})
    open(out, "w", encoding="utf-8").write(render(s, today))
