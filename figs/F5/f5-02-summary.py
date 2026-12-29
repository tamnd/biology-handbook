"""F5, Chapter 2, fig:f5-02-summary (summary.md). The chapter in three pictures: one step with a crowd, a fixed point
that pulls and one that pushes."""

from _f5_02 import CODE, crowded, run, sheet, w, web, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(1), 2.15)


def bare(c, box, xr, lam, start, steps, pulls):
    x0, y0, x1, y1 = box
    f = ph.Frame(c, xr, xr, box=box)
    c.segment((x0, y0), (x1 + 0.08, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + 0.08), width=0.6, arrow="->")
    words(c, (x0 + x1) / 2, y0 - 0.15, "this year")
    words(c, x0 + 0.02, y1 + 0.2, "next year", pos="right")
    c.segment(f(xr[0], xr[0]), f(xr[1], xr[1]), color="muted", width=0.6, dash="dashed")
    xs = [xr[0] + (xr[1] - xr[0]) * i / 100 for i in range(101)]
    c.path([f(x, crowded(x, lam)) for x in xs if xr[0] <= crowded(x, lam) <= xr[1]], color="accent", width=1.3)
    c.path([f(*p) for p in web(lambda n: crowded(n, lam), start, steps, floor=xr[0])], color="ink",
           width=0.9 if pulls else 0.6)
    if not pulls:
        lo = run(lambda n: crowded(n, lam), start, 401)
        a, b = sorted(lo[-2:])
        c.path([f(a, a), f(a, b), f(b, b), f(b, a)], closed=True, color="ink", width=1.4)
    c.point(f(1000, 1000), hollow=not pulls, r=2.4)


@figure("f5-02-summary", size=SIZE,
        alt="Three panels: two boxes, now and next, with arrows for the young and the losses and a dashed arrow for the"
            " crowd; a staircase to a filled circle; a spiral from an open circle to a closed box.")
def summary(c):
    sheet(c, *SIZE)
    for x, name in ((0.0, "(a)"), (2.12, "(b)"), (3.78, "(c)")):
        words(c, x, 1.9, name, pos="right")
    for x, name in ((0.05, "now"), (1.2, "next")):
        c.rounded_rect(x, 0.75, x + 0.62, 1.15, 0.07, color="ink", width=1.0, fill="white")
        words(c, x + 0.31, 0.95, name)
    c.segment((0.67, 0.95), (1.2, 0.95), width=1.1, arrow="->")
    c.segment((0.3, 0.75), (0.3, 0.36), width=1.1, arrow="->")
    words(c, 0.3, 0.24, "losses")
    c.segment((1.51, 1.68), (1.51, 1.15), width=1.1, arrow="->")
    words(c, 1.51, 1.79, "young")
    c.path([(0.36, 1.15), (0.36, 1.45), (1.48, 1.45)], width=0.9, dash="dashed", color="accent", arrow="->")
    words(c, 0.8, 1.58, "crowd $-$", color="accent")
    bare(c, (2.3, 0.35, 3.55, 1.5), (0, 1200), 1.5, 180, 14, True)
    bare(c, (3.93, 0.35, 5.05, 1.5), (600, 1300), 3.3, 950, 7, False)
