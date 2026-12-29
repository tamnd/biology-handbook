"""L1, Chapter 11, fig:l1-11-willow-fences (07-the-wolves-of-yellowstone.md). Growth of willows a year in the four kinds of
plot, means and 95 percent intervals of Hobbs and others (2024), with a drawing of each plot below."""

from _l1_11 import CODE, SEA, dam, fence, frame, rect, sea, w, willow  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
DATA = [("control", 4.92, 1.79, 8.34), ("fence", 8.17, 5.15, 11.4), ("dam", 8.82, 3.08, 13.7), ("fence and dam", 14.6, 10.3, 18.8)]
X0, X1, Y0, Y1 = 0.45, 5.00, 1.52, 3.18
GROUND = 0.30


@figure("l1-11-willow-fences", size=(W, H), aspect="equal",
        alt="Four dots with bars for the growth of willows in centimetres a year. Control 4.9, bar 1.8 to 8.3. Fence 8.2, bar 5.2 to 11.4. Dam 8.8, bar 3.1 to 13.7. Fence and dam 14.6,"
            " bar 10.3 to 18.8. A small drawing of the plot stands under each.")
def willow_fences(c):
    c.view(0, W, 0, H)
    f = frame(c, (0, 4), (0, 20), "", "growth in centimetres a year", xticks=(), yticks=(0, 5, 10, 15, 20), over=(0.02, 0.06), box=(X0, Y0, X1, Y1))
    for k, (name, mean, low, high) in enumerate(DATA):
        x = f(k + 0.5, 0)[0]
        a, b, m = f(k + 0.5, low), f(k + 0.5, high), f(k + 0.5, mean)
        c.segment(a, b, color="plastid", width=1.6)
        for q in (a, b):
            c.segment((q[0] - 0.07, q[1]), (q[0] + 0.07, q[1]), color="plastid", width=1.6)
        c.point(tuple(m), r=3.2, color="plastid")
        c.text((x + 0.13, m[1]), f"\\strut {mean:.1f}", pos="right", gap=1)
        wet = k in (2, 3)
        if wet:
            rect(c, x - 0.52, GROUND - 0.02, x - 0.20, GROUND + 0.13, fill=SEA, color=None)
            sea(c, x - 0.52, x - 0.20, GROUND + 0.13, high=0.012, waves=2)
            dam(c, x - 0.17, GROUND - 0.02, 0.17)
        c.segment((x - 0.53, GROUND - 0.02), (x + 0.53, GROUND - 0.02), color="membrane", width=1.4)
        fenced = k in (1, 3)
        willow(c, x + 0.16, GROUND, (0.42, 0.62, 0.66, 0.98)[k], key=k, bitten=not fenced, stems=5 if k == 0 else 7, width=1.0)
        if fenced:
            fence(c, x - 0.03 if wet else x - 0.40, x + 0.50, GROUND, 0.46, posts=5)
        c.text((x, 0.11), f"\\strut {name}")
