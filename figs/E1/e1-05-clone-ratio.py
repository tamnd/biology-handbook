"""E1, Chapter 5, fig:e1-05-clone-ratio. Two clones, calculated with sims/E1/selection-ratio: the share of the first
clone and its ratio to the second, for five values of the relative fitness w. The data are in
sims/E1/selection-ratio/out/clones.csv."""

import csv
import math
from pathlib import Path

from _e1_05 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

CSV = Path(__file__).resolve().parents[2] / "sims/E1/selection-ratio/out/clones.csv"
CASES = [("1.2", "ink", "dashed"), ("1.05", "accent", "solid"), ("1.02", "ink", "solid"), ("1", "muted", "solid"),
         ("0.95", "ink", "dotted")]
SHARE_AT = {"1.2": (0.86, 3), "1.05": (0.72, 3), "1.02": (0.5, 3)}
LOW, HIGH = -4.0, 4.0


@figure("e1-05-clone-ratio", size=(w(1), 2.75), panels=2, cols=2, aspect="auto", share=False,
        alt="Two graphs side by side with the generation from 0 to 300 along the bottom. Panel a, the share of the first"
            " clone from 0 to 1: the curve for w equal to 1.2 climbs near generation 26, the curve for 1.05 near 95,"
            " the curve for 1.02 near 233; the curves for 1 and 0.95 stay near 0. Panel b, the ratio of the first clone"
            " to the second on an axis in powers of ten: the same five cases are straight lines that all start at one"
            " hundredth. Three rise, the steepest for 1.2, one is flat, and one falls.")
def clone_ratio(a, b):
    rows = list(csv.DictReader(r for r in CSV.read_text().splitlines() if not r.startswith("#")))
    frame(a, (0, 300), (0, 1), "generation", "share of the first clone", xticks=(0, 100, 200, 300), yticks=(0, 0.5, 1))
    frame(b, (0, 300), (LOW, HIGH), "generation", "ratio of the two clones", xticks=(0, 100, 200, 300),
          yticks=(-4, -2, 0, 2, 4), yticklabels=["10^{-4}", "10^{-2}", "1", "10^{2}", "10^{4}"])
    for name, color, dash in CASES:
        share = [(float(r["generation"]), float(r[f"share_w_{name}"])) for r in rows]
        ratio = [(float(r["generation"]), math.log10(float(r[f"ratio_w_{name}"]))) for r in rows]
        a.path(share, color=color, width=1.3, dash=dash)
        inside = [p for p in ratio if LOW <= p[1] <= HIGH]
        b.path(inside, color=color, width=1.3, dash=dash)
        if name in SHARE_AT:
            level, gap = SHARE_AT[name]
            x = next(g for g, s in share if s >= level)
            a.label((x, level), name, pos="right", gap=gap, color=color)
    b.label((60, 3.0), "1.2", pos="right", gap=4)
    b.label((228, 3.0), "1.05", pos="left", gap=4, color="accent")
    b.label((250, 0.2), "1.02", pos="below right", gap=2)
    b.label((250, -2), "1", pos="above", gap=2, color="mutedtext")
    b.label((60, -3.4), "0.95", pos="left", gap=5)
    a.caption = "the share"
    b.caption = "the ratio"
