"""F5, Chapter 2, fig:f5-02-route-to-chaos (06-two-year-cycles-and-chaos.md). The rule with a crowd from 100 plants for 30
years, with four values of the growth factor."""

from _f5_02 import CODE, axes, crowded, run, w  # noqa: F401
from bhb.figlib import figure


@figure("f5-02-route-to-chaos", size=(w(1), 3.55), panels=4, cols=2,
        alt="Four graphs of plants against 30 years. With 2.6 the dots settle at 1,000, with 3.3 they jump between two"
            " values, with 3.5 between four, and with 3.9 they never repeat.")
def route(cs):
    for c, lam in zip(cs, (2.6, 3.3, 3.5, 3.9)):
        c.view(0, 2.55, 0, 1.6)
        f = axes(c, (0, 31), (0, 1400), (0.5, 0.4, 2.35, 1.32), [(t, str(t)) for t in (0, 10, 20, 30)],
                 [(0, "0"), (500, "500"), (1000, "1,000")], "year", "plants")
        pts = [f(t, n) for t, n in enumerate(run(lambda n, m=lam: crowded(n, m), 100, 30))]
        c.path(pts, color="light", width=0.6)
        for p in pts:
            c.point(p, color="accent", r=1.35)
        c.caption = f"$\\lambda = {lam}$"
