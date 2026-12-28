"""E1, Chapter 15, fig:e1-15-newt-snake-map (02-when-is-it-coevolution.md). Mean poison of a newt and the dose that halves
the speed of a snake at 28 places. Data: data/E1/newt-snake-map, Table 1 of Hanifin and others 2008, ref hanifin2008.
The ten mismatched places are the ones that the paper names."""

import csv
from math import log10
from pathlib import Path

from _e1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

TABLE = Path(__file__).resolve().parents[2] / "data" / "E1" / "newt-snake-map" / "extract" / "newt-snake-map.csv"
MISMATCH = {"Inland Lake", "Crescent City", "Latah", "Scott Lake", "Bear Ridge", "Parsnip Lakes", "Omo", "East Bay",
            "Willow Creek", "San Mateo"}
W, H = w(0.9), 3.35
LEFT = -3.35                    # the place of a poison of zero, which has no logarithm


@figure("e1-15-newt-snake-map", size=(W, H), aspect="equal",
        alt="A plot of 28 places on scales of steps of ten. Most points lie near a dashed line where poison and dose are equal."
            " Ten filled points lie above it: six with almost no poison, four with doses from 16 to 58 milligrams. None"
            " lies far below.")
def newt_snake_map(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (-3.6, 1), (-1.3, 2), box=(0.5, 0.55, W - 0.12, 2.98))
    f.axes("", "", xticks=(LEFT, -2, -1, 0, 1), yticks=(-1, 0, 1, 2), xticklabels=("0", "0.01", "0.1", "1", "10"),
           yticklabels=("0.1", "1", "10", "100"), grid=False, over=(0.05, 0.1))
    for v in (-1, 0, 1, 2):
        c.segment(f(-3.6, v), f(1, v), color="light", width=0.5)
    for v in (-2, -1, 0, 1):
        c.segment(f(v, -1.3), f(v, 2), color="light", width=0.5)
    c.segment(f(-1.3, -1.3), f(1, 1), color="ink", width=0.9, dash="dashed")
    c.text(f(0.18, -0.5), "\\strut newt and", pos="right")
    c.text(f(0.18, -0.5) - (0, 0.165), "\\strut snake equal", pos="right")
    c.segment(f(0.17, -0.5), f(-0.4, -0.45), color="muted", width=0.6)
    c.text((0.05, 3.2), "dose that halves the speed of a snake (mg)", pos="right")
    c.text((0.5 * (0.5 + W - 0.12), 0.14), "mean poison of a newt (mg)")
    with TABLE.open(encoding="utf-8") as t:
        rows = list(csv.DictReader(t))
    names = {r["place"] for r in rows}
    if len(rows) != 28 or not names >= MISMATCH:
        raise ValueError(f"the table has other places: {sorted(MISMATCH - names)}")
    for r in rows:
        x, y = float(r["newt_poison_mg"]), float(r["snake_dose_mg"])
        far = r["place"] in MISMATCH
        c.point(f(log10(x) if x else LEFT, log10(y)), r=2.7, color="accent" if far else "ink", hollow=not far)
    c.text(f(-0.42, 1.74), "San Mateo", pos="left", gap=6)
    c.text(f(-2.6, 0.35), "snakes ahead", color="mutedtext")
