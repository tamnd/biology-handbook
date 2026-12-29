"""M2, Chapter 7, fig:m2-07-po-data. Published numbers of ATP for each atom of oxygen, from data/M2/atp-per-oxygen."""

import csv
from pathlib import Path

from _m2_07 import Plot, diamond, inch, square
from bhb.figlib import figure

DATA = Path(__file__).resolve().parents[2] / "data/M2/atp-per-oxygen/extract/ratios.csv"
with open(DATA, encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))
KEYS = ["hinkle1979", "lemasters1984", "beavis1986", "stoner1987", "hinkle1991"]
SAY = {"liver": "rat liver", "heart": "beef heart"}


@figure(
    "m2-07-po-data",
    size=(5.35, 3.1),
    alt=(
        "A chart with five rows, one for each paper from 1979 to 1991, and an axis of ATP for each oxygen atom from 1 to 3.2. Black"
        " squares for electrons from NADH lie between 2.0 and 2.75. Open diamonds for electrons from succinate lie between 1.3 and"
        " 1.75. Dashed lines mark the old whole numbers 2 and 3, full grey lines mark 1.5 and 2.5. No point reaches its dashed line."
    ))
def draw(c):
    inch(c)
    p = Plot(c, (1.30, 0.0, 5.15, 2.25), (1.0, 3.2), (-0.5, 5.0))
    c.arrow(p(1.0, -0.5), (5.25, 0.0), width=0.8)
    for x in (1.0, 1.5, 2.0, 2.5, 3.0):
        a = p(x, 0)[0]
        c.segment((a, 0), (a, -0.06), width=0.8)
        c.text((a, -0.19), f"{x:.1f}")
        if x > 1:
            old = x in (2.0, 3.0)
            c.segment((a, 0), (a, 2.25), color="muted" if old else "ink", width=1.2 if old else 1.4, dash="dashed" if old else "solid", layer=1)
    c.text((3.2, -0.46), "ATP for each oxygen atom")
    for k, key in enumerate(KEYS):
        rows = [r for r in ROWS if r["source"] == key]
        y = p(1, 4.2 - k)[1]
        c.text((0.0, y), rows[0]["year"], pos="right", gap=0)
        c.text((0.42, y), SAY[rows[0]["organ"]], pos="right", gap=0)
        for r in rows:
            x = p(float(r["ratio"]), 0)[0]
            if r["low"]:
                a, b = p(float(r["low"]), 0)[0], p(float(r["high"]), 0)[0]
                c.segment((a, y), (b, y), width=1.4)
                for q in (a, b):
                    c.segment((q, y - 0.05), (q, y + 0.05), width=1.2)
            if r["enters"] == "NADH":
                square(c, (x, y), r=0.058, word=None)
            else:
                diamond(c, (x, y), full=False, r=0.082, word=None)
    square(c, (3.62, 2.48), r=0.058, word=None)
    c.text((3.70, 2.48), "from NADH", pos="right", gap=2)
    diamond(c, (1.72, 2.48), full=False, r=0.082, word=None)
    c.text((1.82, 2.48), "from succinate", pos="right", gap=2)
