"""F12, Chapter 14, fig:f12-14-tablet (02-medicines-a-tablet-goes-everywhere.md). The way of a tablet through the body in six steps."""

import numpy as np
from _f12_14 import GUT, body, dots, everywhere, organs, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = 1.68, 1.47


@figure("f12-14-tablet", size=(w(1), 3.55), aspect="equal", panels=6, cols=3,
        alt="Six panels, each with the outline of the same body from the front. Panel a: a round tablet in the throat above the stomach. Panel b: crumbs and dots in the stomach. "
            "Panel c: dots in the gut, with an arrow out of it. Panel d: dots in the liver, which is shaded. Panel e: dots all over the body, from the head to the legs. "
            "Panel f: a few dots in the two kidneys and the bladder, with an arrow down and out.")
def draw(*cs):
    for c, words in zip(cs, ("swallowed", "falls apart", "into the blood", "past the liver", "everywhere", "out"), strict=True):
        c.view(0, W, -0.07, H - 0.02)
        c.caption = words
    q = [body(c, W / 2, 0.02, 1.0) for c in cs]
    a, b, d, e, f, g = cs
    organs(a, q[0], on="gullet")
    a.circle(tuple(q[0]([(0.003, 0.92)])[0]), 0.045, fill="accent", color="ink", width=0.8)
    organs(b, q[1], on="stomach")
    for x, y, r in ((0.13, 0.69, 0.026), (0.10, 0.60, 0.022), (0.155, 0.63, 0.016)):
        b.polygon(q[1](sh.blob(r, r, rough=0.18, rs=sh.rng("crumb", r), n=9) + [x, y]), fill="accent", color=None)
    dots(b, q[1]([(0.07, 0.565), (0.12, 0.555), (0.17, 0.72), (0.03, 0.56), (0.145, 0.585), (0.09, 0.71)]), 0.010)
    organs(d, q[2], on="gut")
    way = sh.resample(sh.spline(GUT, 10), n=17)
    dots(d, q[2](way[1:-1]), 0.012)
    d.arrow(tuple(q[2]([(0.20, 0.40)])[0]), tuple(q[2]([(0.66, 0.60)])[0]), color="accent", width=1.6)
    organs(e, q[3], show=("gullet", "stomach", "gut", "liver"), on="liver")
    dots(e, q[3]([(-0.17, 0.62), (-0.16, 0.68), (-0.11, 0.65), (-0.10, 0.71), (-0.05, 0.69), (0.0, 0.715), (-0.19, 0.585)]), 0.013)
    dots(f, everywhere(q[4], 58), 0.017)
    organs(g, q[5], show=("kidneys",), on="kidneys")
    dots(g, q[5]([(-0.14, 0.50), (0.14, 0.50), (-0.135, 0.44), (0.135, 0.45), (0.0, 0.23), (0.035, 0.205), (-0.03, 0.20)]), 0.013)
    p = q[5]([(0.0, 0.14), (0.0, -0.09)])
    g.arrow(tuple(p[0]), tuple(p[1]), color="accent", width=1.8)
    assert np.isfinite(p).all()
