"""Draw one activity SVG per year and list them in README.md (standard library only)."""
import datetime as dt
import json
import os
import pathlib
import re
import urllib.request

USER = os.environ.get("GH_USER", "hamdy24")
START, END = "<!-- ACTIVITY:START -->", "<!-- ACTIVITY:END -->"
LEVELS = {"NONE": "#161b22", "FIRST_QUARTILE": "#172e6b", "SECOND_QUARTILE": "#1d4ed8",
          "THIRD_QUARTILE": "#3b82f6", "FOURTH_QUARTILE": "#93c5fd"}


def query(q, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]["contributionsCollection"]


def fetch_years():
    return query("query($u:String!){user(login:$u){contributionsCollection{contributionYears}}}",
                 u=USER)["contributionYears"]


def fetch_year(year):
    data = query(
        """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){
        contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions
        weeks{contributionDays{date contributionCount contributionLevel}}}}}}""",
        u=USER, f=f"{year}-01-01T00:00:00Z", t=f"{year}-12-31T23:59:59Z")
    return data["contributionCalendar"]


def text(x, y, value, size=12, color="#8b949e", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{value}</text>'


def draw(year, calendar, today):
    days = [d for w in calendar["weeks"] for d in w["contributionDays"]
            if d["date"].startswith(str(year)) and d["date"] <= today.isoformat()]
    best = run = longest = active = 0
    months = [0] * 12
    for d in days:
        n = d["contributionCount"]
        run = run + 1 if n else 0
        longest, best, active = max(longest, run), max(best, n), active + bool(n)
        months[int(d["date"][5:7]) - 1] += n

    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" '
           f'role="img" aria-label="GitHub activity in {year}" '
           'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">',
           '<rect width="900" height="400" rx="14" fill="#0d1117"/>',
           text(32, 40, f"{year} activity", 20, "#ffffff", 'font-weight="700"')]

    stats = [(calendar["totalContributions"], "contributions"), (active, "active days"),
             (longest, "longest streak (days)"), (best, "busiest day")]
    for i, (value, label) in enumerate(stats):
        x = 32 + i * 212
        out.append(f'<rect x="{x}" y="58" width="200" height="66" rx="10" fill="#161b22"/>')
        out.append(text(x + 16, 90, f"{value:,}", 24, "#60a5fa", 'font-weight="700"'))
        out.append(text(x + 16, 111, label))

    # Calendar heatmap: one column per week, Sunday at the top.
    jan1 = dt.date(year, 1, 1)
    offset = (jan1.weekday() + 1) % 7
    cells = {d["date"]: d for d in days}
    day = jan1
    while day.year == year:
        week, row = divmod((day - jan1).days + offset, 7)
        x, y = 34 + week * 15.6, 160 + row * 15
        if day.day == 1:
            out.append(text(x, 150, day.strftime("%b"), 11))
        d = cells.get(day.isoformat())
        color = LEVELS[d["contributionLevel"]] if d else "#11161d"
        tip = f"<title>{day}: {d['contributionCount']}</title>" if d else ""
        out.append(f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="3" fill="{color}">{tip}</rect>')
        day += dt.timedelta(days=1)

    # Monthly totals.
    out.append(text(32, 292, "Contributions per month", 13, "#c9d1d9"))
    peak = max(months) or 1
    for i, n in enumerate(months):
        x = 38 + i * 70
        h = round(52 * n / peak)
        out.append(f'<rect x="{x}" y="{366 - h}" width="46" height="{max(h, 2)}" rx="3" fill="#3b82f6"/>')
        if n:
            out.append(text(x + 23, 360 - h, f"{n:,}", 11, "#c9d1d9", 'text-anchor="middle"'))
        out.append(text(x + 23, 384, dt.date(year, i + 1, 1).strftime("%b"), 11,
                        extra='text-anchor="middle"'))
    return "\n".join(out + ["</svg>"]) + "\n"


def section(years):
    def img(y):
        return f'<img width="100%" src="./assets/activity/{y}.svg" alt="GitHub activity in {y}"/>'
    parts = [START, f'<div align="center">\n  {img(years[0])}\n</div>']
    for y in years[1:]:
        parts.append(f"<details>\n  <summary><strong>{y}</strong></summary>\n  <br/>\n  {img(y)}\n</details>")
    return "\n\n".join(parts + [END])


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    years = sorted(set(fetch_years()) | {today.year}, reverse=True)
    folder = pathlib.Path("assets/activity")
    folder.mkdir(parents=True, exist_ok=True)
    for year in years:
        (folder / f"{year}.svg").write_text(draw(year, fetch_year(year), today), encoding="utf-8")

    readme = pathlib.Path("README.md")
    old = readme.read_text(encoding="utf-8")
    new, count = re.subn(f"{START}.*?{END}", lambda _: section(years), old, flags=re.S)
    if count != 1:
        raise SystemExit("README.md needs exactly one ACTIVITY marker pair")
    readme.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
