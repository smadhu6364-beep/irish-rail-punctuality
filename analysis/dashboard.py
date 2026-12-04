"""Build a one-page HTML dashboard from the dbt tables.

Writes docs/index.html, which GitHub Pages serves as the project website.
"""

from __future__ import annotations

from datetime import datetime, timezone
from html import escape
from pathlib import Path

import duckdb
import plotly.express as px

from analysis.stats import MIN_N, load_delays, run, verdict

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "transform" / "irish_rail.duckdb"
OUT = ROOT / "docs" / "index.html"

STATION_NAMES = {
    "CNLLY": "Connolly", "PERSE": "Pearse", "TARA": "Tara Street", "HSTON": "Heuston",
    "BRAY": "Bray", "DLERY": "Dun Laoghaire", "HOWTH": "Howth", "MHIDE": "Malahide",
    "MYNTH": "Maynooth", "DGHDA": "Drogheda", "KDARE": "Kildare", "CORK": "Cork",
    "GALWY": "Galway", "LMRCK": "Limerick",
}

LAYOUT = dict(template="simple_white", margin=dict(l=10, r=10, t=50, b=10), height=380)


def charts(con) -> list[str]:
    by_station = con.sql("""
        select station_code, count(*) as trains,
               round(100 * avg(on_time_5min::int), 1) as pct_on_time,
               round(avg(delay_min), 2) as avg_delay
        from fct_train_delays group by 1 order by pct_on_time
    """).df()
    by_station["station"] = by_station["station_code"].map(STATION_NAMES)

    by_hour = con.sql("""
        select sched_hour, count(*) as trains, round(avg(delay_min), 2) as avg_delay
        from fct_train_delays group by 1 order by 1
    """).df()

    by_type = con.sql("""
        select case when train_type = 'DART' then 'DART' else 'Intercity & Commuter' end as type, delay_min
        from fct_train_delays
    """).df()

    figs = [
        px.bar(by_station, x="pct_on_time", y="station", orientation="h",
               hover_data=["trains", "avg_delay"],
               labels={"pct_on_time": "% on time (within 5 min)", "station": ""},
               title="On time by station"),
        px.line(by_hour, x="sched_hour", y="avg_delay", markers=True,
                hover_data=["trains"],
                labels={"sched_hour": "Scheduled hour", "avg_delay": "Average delay (min)"},
                title="Average delay by hour of day"),
        px.box(by_type, x="type", y="delay_min", points="outliers",
               labels={"type": "", "delay_min": "Delay (min)"},
               title="Delay spread: DART against Intercity & Commuter"),
    ]
    html = []
    for i, fig in enumerate(figs):
        fig.update_layout(**LAYOUT)
        html.append(fig.to_html(full_html=False, include_plotlyjs="cdn" if i == 0 else False))
    return html


def stats_rows() -> str:
    rows = []
    for c in run(load_delays()):
        rows.append(
            f"<tr><td>{escape(c.question)}</td><td>{c.n_a} / {c.n_b}</td>"
            f"<td>{escape(verdict(c))}</td></tr>"
        )
    return "\n".join(rows)


def build() -> Path:
    con = duckdb.connect(str(DB), read_only=True)
    n, first, last = con.sql(
        "select count(*), min(train_date), max(train_date) from fct_train_delays"
    ).fetchall()[0]
    snaps = con.sql("select count(distinct snapshot_at) from stg_snapshots").fetchall()[0][0]
    updated = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")
    figs = "\n".join(f'<section class="card">{f}</section>' for f in charts(con))

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Irish Rail punctuality</title>
<style>
  body {{ font-family: system-ui, sans-serif; margin: 0; background: #f6f7f9; color: #1b1f24; }}
  main {{ max-width: 960px; margin: 0 auto; padding: 24px 16px 48px; }}
  h1 {{ margin: 0 0 4px; }}
  .muted {{ color: #5b6470; }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; margin: 20px 0; }}
  .kpi, .card {{ background: #fff; border: 1px solid #e3e6ea; border-radius: 10px; padding: 14px; }}
  .kpi b {{ display: block; font-size: 1.6rem; }}
  .card {{ margin: 16px 0; overflow-x: auto; }}
  table {{ width: 100%; border-collapse: collapse; }}
  td, th {{ text-align: left; padding: 8px; border-bottom: 1px solid #e3e6ea; vertical-align: top; }}
</style>
</head>
<body>
<main>
  <h1>Irish Rail punctuality</h1>
  <p class="muted">Live delays from the Irish Rail realtime API, collected automatically and modelled with dbt and DuckDB.
  Updated {updated}. <a href="https://github.com/smadhu6364-beep/irish-rail-punctuality">Code and method</a>.</p>

  <div class="kpis">
    <div class="kpi"><b>{n:,}</b>train-station delays</div>
    <div class="kpi"><b>{snaps:,}</b>snapshots taken</div>
    <div class="kpi"><b>14</b>stations tracked</div>
    <div class="kpi"><b>{first} to {last}</b>dates covered</div>
  </div>

  {figs}

  <section class="card">
    <h2>Do the differences hold up?</h2>
    <p class="muted">Mann-Whitney U tests with effect sizes. A test only runs once each group has {MIN_N} or more trains.</p>
    <table>
      <tr><th>Question</th><th>Trains (group A / B)</th><th>Result</th></tr>
      {stats_rows()}
    </table>
  </section>

  <p class="muted">Limits: delays are the last value seen before a train left each station, snapshots are 15 minutes apart,
  and early trains count as 0 minutes late.</p>
</main>
</body>
</html>
"""
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    return OUT


if __name__ == "__main__":
    print(f"Wrote {build()}")
