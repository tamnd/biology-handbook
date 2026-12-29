"""F11, Chapter 8, fig:yearly-count. Procedures on living animals in Great Britain [@homeoffice2026animals]; the
numbers come from data/F11/animals-by-year/extract/."""

import csv
from pathlib import Path

from _f11_08 import CODE, box, inch, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

DATA = Path(__file__).resolve().parents[2] / "data/F11/animals-by-year/extract"
GROUPS = [("mice", "mice", 0.35), ("fish", "fish", 0.7), ("rats", "rats", 0.5), ("birds", "birds", 0.85),
          ("others", None, 0.97)]
LEVELS = [("sub-threshold", "below threshold", 0.97), ("mild", "mild", 0.82), ("moderate", "moderate", 0.62), ("severe", "severe", 0.2),
          ("non-recovery", "non-recovery", 0.72)]


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


@figure("f11-08-yearly-count", size=(w(1), 3.5), aspect="equal",
        alt="Two panels. Panel a: ten stacked bars, one for each year from 2016 to 2025, with procedures in millions. "
            "The bars fall from 3.94 to 2.54, with a dip in 2020. The largest part of each bar is mice, from 2.87 to "
            "1.78, then fish, from 0.54 to 0.38, then rats, birds and all others. Panel b: two lying bars for "
            "experiments in 2016 and 2025, each cut into five levels in parts of a hundred. 2016: below the threshold "
            "12, mild 46, moderate 29, severe 6, non-recovery 8. 2025: below the threshold 17, mild 49, moderate 29, "
            "severe 1, non-recovery 4.")
def yearly_count(c):
    inch(c)
    words(c, 0.0, 3.5, "(a)~procedures in millions")
    x0, y0, unit, step = 0.3, 1.42, 0.45, 0.415
    for v in range(5):
        if v:
            c.segment((x0, y0 + v * unit), (x0 + 10 * step + 0.05, y0 + v * unit), color=tint("muted", 0.6), width=0.5)
        c.text((x0 - 0.05, y0 + v * unit), str(v), pos="left", size="footnotesize")
    data = rows("species.csv")
    known = [g[1] for g in GROUPS if g[1]]
    tops = []
    for k, year in enumerate(range(2016, 2026)):
        x, y = x0 + 0.08 + step * k, y0
        for _, key, light in GROUPS:
            n = sum(int(r["all_procedures"]) for r in data if r["year"] == str(year)
                    and (r["group"] == key if key else r["group"] not in known))
            h = n / 1e6 * unit
            box(c, x, y, x + 0.3, y + h, fill=tint("series2", light), width=0.7)
            y += h
            if year == 2025:
                tops.append(y - h / 2)
        if year in (2016, 2025):
            mid(c, x + 0.15, y + 0.09, f"{(y - y0) / unit:.2f}")
        mid(c, x + 0.15, y0 - 0.12, str(year))
    c.segment((x0, y0), (x0 + 10 * step + 0.05, y0), color="ink", width=1.0)
    c.segment((x0, y0), (x0, y0 + 4 * unit), color="ink", width=1.0)
    right, at = x0 + 0.08 + step * 9 + 0.3, 4.64
    for (name, _, _), t, h in zip(GROUPS, tops, (tops[0], tops[1] - 0.12, tops[2] + 0.0, tops[2] + 0.17, tops[2] + 0.34)):
        c.segment((right, t), (at - 0.12, h), color="muted", width=0.7)
        c.segment((at - 0.12, h), (at - 0.03, h), color="muted", width=0.7)
        words(c, at, h, name)
    # panel b
    words(c, 0.0, 1.06, "(b)~experiments by severity, parts of a hundred")
    sev = [r for r in rows("severity.csv") if r["kind"] == "experiments"]
    left, wide = 0.42, 4.85
    for y, year in ((0.62, 2016), (0.32, 2025)):
        n = {r["severity"]: int(r["procedures"]) for r in sev if r["year"] == str(year)}
        x, total = left, sum(n.values())
        words(c, 0.0, y + 0.12, str(year))
        for key, name, light in LEVELS:
            part = n[key] / total
            box(c, x, y, x + part * wide, y + 0.24, fill=tint("ink", light), width=0.8)
            if key != "severe" or year == 2016:
                mid(c, x + part * wide / 2, y + 0.12, f"{100 * part:.0f}", color="white" if key == "severe" else "ink")
            x += part * wide
    for key, name, light, x in ((*LEVELS[0], 0.01), (*LEVELS[1], 1.33), (*LEVELS[2], 1.97), (*LEVELS[3], 2.9),
                                (*LEVELS[4], 3.66)):
        box(c, x, 0.0, x + 0.15, 0.15, fill=tint("ink", light), width=0.8)
        words(c, x + 0.19, 0.075, name)
