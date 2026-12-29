"""G2, Chapter 11, fig:g2-11-open-chromatin (section 5). A strip of beads, and DNase I counts of ENCODE in two regions and two cell lines (data/G2/open-chromatin)."""

import numpy as np

from _g2_11 import GEN, beads, inch, lump, rows, say
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

W, H = 5.29, 3.6
SETS = ("open-chromatin",)
# the globin region is drawn against the numbers of the chromosome, so that its genes are read from left to right
SPAN = {"globin": (5295000, 5215000), "albumin": (73390000, 73430000)}
TOP = {"globin": 100, "albumin": 40}
TICKS = {"globin": (0, 50, 100), "albumin": (0, 20, 40)}
GENES = {"globin": (("HBE1", 5269945, 5268345), ("HBG2", 5254781, 5253188), ("HBG1", 5249857, 5248269), ("HBD", 5234483, 5232838), ("HBB", 5227071, 5225464)), "albumin": (("ALB", 73404287, 73421482),)}
BOX = {"globin": (0.86, 2.96), "albumin": (3.42, 5.19)}
ROWS = {"K562": 1.36, "HepG2": 0.62}
HIGH = 0.56


def scissors(c, x, y):
    """Scissors with the points down at (x, y)."""
    for s in (-1, 1):
        c.path([(x + s * 0.035, y), (x - s * 0.030, y + 0.22)], color="ink", width=1.6, layer=MARK)
        c.circle((x - s * 0.060, y + 0.275), 0.045, color="ink", width=1.3, layer=MARK)


@figure("g2-11-open-chromatin", size=(W, H),
        alt="On top, a string of beads: at both ends the beads touch, in the middle a stretch of bare thread carries two small coloured proteins, and scissors point to it. Below, four charts in two rows and two "
            "columns. The globin region has many peaks in K562 and none in HepG2. The albumin region has a high peak and several low ones in HepG2 and hardly any in K562. The genes are marked as bars under the "
            "charts.")
def chart(c):
    inch(c, W, H)
    y = 2.98
    xs = [0.18 + 0.225 * k for k in range(8)] + [2.30, 2.64, 2.98] + [3.52 + 0.225 * k for k in range(8)]
    beads(c, [(x, y + 0.015 * (-1) ** k) for k, x in enumerate(xs)], r=0.115, skip=(8, 9, 10))
    lump(c, 2.36, y + 0.03, 0.095, "series1", key=1, layer=MARK)
    lump(c, 2.95, y + 0.03, 0.095, "series2", key=2, layer=MARK)
    scissors(c, 2.655, y + 0.05)
    say(c, 0.96, y + 0.30, "packed")
    say(c, 2.655, y - 0.24, "open")
    say(c, 4.31, y + 0.30, "packed")
    data = {}
    for r in rows("open-chromatin", "signal.csv"):
        data.setdefault((r["region"], r["cells"]), []).append((int(r["start"]) + 100, float(r["signal"])))
    for reg, (a, b) in SPAN.items():
        x0, x1 = BOX[reg]

        def px(p, a=a, b=b, x0=x0, x1=x1):
            return x0 + (p - a) / (b - a) * (x1 - x0)
        say(c, (x0 + x1) / 2, 2.22, "globin genes" if reg == "globin" else "albumin gene")
        for cells, base in ROWS.items():
            pts = sorted((px(p), min(v, TOP[reg]) / TOP[reg] * HIGH + base) for p, v in data[reg, cells])
            fam = "series5" if cells == "K562" else "series1"
            c.path([(pts[0][0], base)] + pts + [(pts[-1][0], base)], closed=True, fill=tint(fam, 0.45), color=fam, width=0.6, layer=FILL)
            c.segment((x0, base), (x1, base), color="ink", width=0.7, layer=MAIN)
            c.segment((x0, base), (x0, base + HIGH), color="ink", width=0.7, layer=MAIN)
            for t in TICKS[reg]:
                q = base + HIGH * t / TOP[reg]
                c.segment((x0 - 0.04, q), (x0, q), color="ink", width=0.7)
                if t != TICKS[reg][1]:
                    say(c, x0 - 0.03, q + (0.03 if t == 0 else -0.02), str(t), pos="left")
            if reg == "globin":
                say(c, 0.02, base + 0.28, cells, pos="right", color=fam)
        for name, s, e in GENES[reg]:
            c.rounded_rect(px(s), 0.42, max(px(e), px(s) + 0.035), 0.52, 0.0, fill="ink", color="ink", width=0.3, layer=MAIN)
        for g, dx in ((("HBE1", 0.0), ("HBG2", 0.0), ("HBB", 0.0)) if reg == "globin" else (("ALB", 0.0),)):
            s, e = next((s, e) for n, s, e in GENES[reg] if n == g)
            say(c, (px(s) + px(e)) / 2 + dx, 0.28, r"\textit{" + g + "}")
        u = abs(px(a) - px(a + 10000))
        c.segment((x0, 0.17), (x0 + u, 0.17), color="ink", width=1.4)
        say(c, x0 + u + 0.05, 0.12, "10,000 base pairs", pos="right")
