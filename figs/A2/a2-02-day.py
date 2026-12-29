"""A2, Chapter 2, fig:a2-02-day. The mean core temperature of 16 men for each hour of day 7 in bed, with the standard deviation between the men,
from data/A2/body-temperature-day/extract/hours.csv (Mendt and others 2021, CC BY 4.0)."""

import csv
from pathlib import Path

from _a2_02 import CODE, PALE, SHADE, Plot, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A graph of core temperature from 36.0 to 37.6 degrees against the hour of the day from midnight to midnight. A curve with points for each hour falls from 36.8 at midnight to 36.3 between 4 and 5 in the"
       " morning, climbs until the evening to 37.2 and falls again after 10 in the evening. A pale band above and below shows the spread between the men. A grey strip marks the time with the lights off, from 11 in"
       " the evening to 7 in the morning.")
DATA = Path(__file__).resolve().parents[2] / "data" / "A2" / "body-temperature-day" / "extract" / "hours.csv"


@figure("a2-02-day", size=(w(1), 2.75), alt=ALT)
def day(c):
    with DATA.open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["day_in_bed"] == "7"]
    assert len(rows) == 24 and all(r["men"] == "16" for r in rows)
    pts = sorted((int(r["hour_begins"]) + 0.5, float(r["mean_celsius"]), float(r["sd_celsius"])) for r in rows)
    low, high = min(pts, key=lambda r: r[1]), max(pts, key=lambda r: r[1])
    assert (low[0], round(low[1], 2)) == (4.5, 36.32) and (high[0], round(high[1], 2)) == (17.5, 37.24)
    c.view(0, w(1), 0.15, 2.9)
    p = Plot(c, (0.52, 5.12, 0.62, 2.50), (0, 24), (36.0, 37.6))
    p.frame((0, 4, 8, 12, 16, 20, 24), (36.0, 36.4, 36.8, 37.2, 37.6), "hour of the day", "core temperature (°C)", fy="{:.1f}")
    c.polygon([p.at(t, m + s) for t, m, s in pts] + [p.at(t, m - s) for t, m, s in reversed(pts)], fill=SHADE, color=None)
    y = p.at(0, 36.0)[1]
    for u, v in ((0, 7), (23, 24)):
        c.polygon([(p.at(u, 36)[0], y), (p.at(v, 36)[0], y), (p.at(v, 36)[0], y + 0.13), (p.at(u, 36)[0], y + 0.13)], fill=PALE, color="ink", width=0.5)
    say(c, p.at(7, 36)[0] + 0.06, y + 0.08, "lights off", pos="right", gap=0)
    c.path([p.at(t, m) for t, m, _s in pts], color="accent", width=1.4)
    for t, m, _s in pts:
        c.circle(p.at(t, m), 0.032, fill="accent", color="accent", width=0.6)
    q = p.at(4.5, 36.32)
    say(c, q[0], q[1] + 0.31, "36.3")
    q = p.at(17.5, 37.24)
    say(c, q[0], q[1] + 0.29, "37.2")
