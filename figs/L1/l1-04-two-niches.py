"""L1, Chapter 4, fig:l1-04-two-niches (04-neighbours-shrink-the-niche.md). The harvest of four grasses along the ramp of
Ellenberg in 1953 on loam, from data/L1/water-table-grasses (refs/hector2012.yaml)."""

from _l1_04 import CODE, GRASSES, frame, rows, w, words  # noqa: F401
from bhb.figlib import figure

LOOK = {"Alopecurus pratensis": ("series1", "solid"), "Dactylis glomerata": ("series2", "dashed"),
        "Arrhenatherum elatius": ("series3", "solid"), "Bromus erectus": ("series4", "dotted")}


@figure("l1-04-two-niches", size=(w(1), 2.75), panels=2, cols=2, aspect="auto",
        alt="Two graphs side by side with the same axes: water below the surface from 0 to 140 centimetres, and harvest in"
            " grams for each square metre. Panel a, each by itself: foxtail falls from 2,280 at the wettest end to a level"
            " line near 600, brome stays below 450, cock's-foot rises to about 1,300, and false oat-grass to about 3,100 at"
            " 125 centimetres. Panel b, all four together: foxtail falls from about 1,500 to nearly zero within 35"
            " centimetres, brome and cock's-foot stay below about 130, and false oat-grass rises to about 1,800 at 125"
            " centimetres.")
def two_niches(a, b):
    data = rows(GRASSES, "yields.csv")
    for c, col in ((a, "alone_g_per_m2"), (b, "mixed_g_per_m2")):
        c.view(-10, 150, -780, 3700)
        frame(c, (-10, 145), (0, 3200), "water below the surface (cm)", "harvest (g per m²)", xticks=(0, 35, 70, 105, 140),
              yticks=(0, 1000, 2000, 3000), yticklabels=("0", "", "", ""), over=(0.02, 0.05))
        for v in (1000, 2000, 3000):
            c.text((-10, v), f"{v:,}", pos="left", size="footnotesize", gap=2.6, tick=True)
        for name, (color, dash) in LOOK.items():
            pts = [(float(r["water_depth_cm"]), float(r[col])) for r in data if r["grass"] == name]
            c.path(pts, color=color, width=1.4, dash=dash)
            for p in pts:
                c.point(p, color=color, r=1.8)
    words(a, 3, 2350, "foxtail", pos="right", color="series1")
    words(a, 78, 2850, "oat-grass", pos="left", color="series3")
    words(a, 143, 1560, "cock's-foot", pos="left", color="series2")
    words(a, 65, 150, "brome", color="series4")
    words(b, 3, 1600, "foxtail", pos="right", color="series1")
    words(b, 100, 1950, "oat-grass", pos="left", color="series3")
    words(b, 92, 480, "cock's-foot, brome", color="ink")
    a.caption = "each by itself"
    b.caption = "all four together"
