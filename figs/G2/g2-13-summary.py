"""G2, Chapter 13, fig:g2-13-summary (summary.md). The four acts and the years."""

from _g2_13 import GEL, KAN, OTHER, STRAND, TET, enzyme, head, inch, ligase, ring, rod, say, strands
from bhb.figlib import BACK, FILL, MAIN, MARK, figure

W, H = 5.29, 3.05
YEARS = ((1970, "cut"), (1972, "join"), (1973, "carry"), (1974, "pause"), (1975, "rules"), (1979, "insulin"), (1982, "approved"))


@figure("g2-13-summary", size=(W, H),
        alt="Four boxes in a row. Cut: an enzyme on two grey strands. Sort: bands in a gel. Join: a grey and an orange piece with a teal ligase. Carry: a ring with a grey and an orange part inside a cell. "
            "Below them a line of years: 1970 cut, 1972 join, 1973 carry, 1974 pause, 1975 rules, 1979 insulin, 1982 approved.")
def summary(c):
    inch(c, W, H)
    wide = (W - 0.04 - 3 * 0.10) / 4
    y0, y1 = 1.40, H - 0.02
    y = 2.10
    for k, word in enumerate(("Cut", "Sort", "Join", "Carry")):
        a = 0.02 + k * (wide + 0.10)
        m = a + wide / 2
        c.rounded_rect(a, y0, a + wide, y1, 0.08, fill="white", color="muted", width=0.8, layer=BACK)
        head(c, a + 0.10, y1 - 0.17, word, pos="right")
        if k == 0:
            strands(c, m - 0.52, m + 0.52, y, gap=0.08, width=2.0)
            enzyme(c, m, y, 1.35)
        if k == 1:
            c.rounded_rect(m - 0.42, y - 0.56, m + 0.42, y + 0.46, 0.03, fill=GEL, color="muted", width=0.8, layer=BACK)
            for dx, hs in ((-0.25, (0.20,)), (0.0, (0.08, -0.26)), (0.25, (0.24, -0.08, -0.42))):
                c.segment((m + dx - 0.09, y + 0.38), (m + dx + 0.09, y + 0.38), color="white", width=2.6, layer=FILL)
                for h in hs:
                    c.segment((m + dx - 0.09, y + h), (m + dx + 0.09, y + h), color="ink", width=2.2, layer=MAIN)
        if k == 2:
            for (p, q), dy, col in (((-0.52, -0.16), 0.055, STRAND[0]), ((-0.52, 0.14), -0.055, STRAND[1]), ((-0.13, 0.52), 0.055, OTHER[0]), ((0.17, 0.52), -0.055, OTHER[1])):
                c.segment((m + p, y + dy), (m + q, y + dy), color=col, width=3.2)
            ligase(c, m - 0.145, y + 0.15, 1.0)
            ligase(c, m + 0.155, y - 0.15, 1.0, turn=180)
        if k == 3:
            rod(c, m, y, 1.06, 0.78, width=1.2)
            ring(c, m, y, 0.24, gene=(0.10, 0.42), color=KAN, thick=5)
    xx = lambda t: 0.34 + (t - 1970) / 12 * (W - 0.80)
    yl = 0.66
    c.arrow((0.10, yl), (W - 0.04, yl), color="ink", width=1.4)
    for t, word in YEARS:
        up = t in (1970, 1973, 1975, 1979)
        c.circle((xx(t), yl), 0.05, fill="ink", color=None, layer=MARK)
        d = 1 if up else -1
        say(c, xx(t), yl + d * 0.40, f"{t}")
        say(c, xx(t), yl + d * 0.21, word)
