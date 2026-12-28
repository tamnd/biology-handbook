"""F12, Chapter 9, fig:f12-09-skulls (section 6). The way of the air in a dog with a long nose and in one with a short nose."""

import numpy as np

from _f12_09 import LONG_NOSE, SHORT_NOSE, cut_head, head, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.72


def flow(c, q, pts):
    p = q(sh.spline(pts, 10))
    c.path(p[:-6], color="ink", width=1.1, dash="dashed")
    c.arrow(p[-7], p[-1], color="ink", width=1.1)


@figure("f12-09-skulls", size=(W, H), aspect="equal",
        alt="Two heads of dogs from the side, cut open. Left, a long nose: the white way of the air runs long and wide from the nostril to the windpipe, and the thin "
            "coloured soft palate ends before the windpipe. Right, a short nose: the way is short and narrow, the folds are crowded, and the thick soft palate hangs into "
            "the opening of the windpipe. Arrows show the air.")
def skulls(c):
    c.view(0, W, 0, H)
    a = put(0.12, 0.52, 1.12)
    cut_head(c, a, **LONG_NOSE)
    flow(c, a, [(2.32, 0.90), (1.90, 0.93), (1.40, 0.94), (1.00, 0.91), (0.72, 0.72), (0.54, 0.42), (0.46, 0.10)])
    b = put(3.12, 0.52, 1.12)
    cut_head(c, b, **SHORT_NOSE)
    flow(c, b, [(1.52, 0.97), (1.20, 0.98), (1.00, 0.955), (0.80, 0.84), (0.60, 0.62), (0.47, 0.34), (0.44, 0.10)])
    head(c, 1.20, 0.13, "long nose")
    head(c, 3.84, 0.13, "short nose")
    say(c, 1.42, 0.62, "soft palate", pos="right")
    c.segment((1.44, 0.72), a(np.array([[1.00, 0.72]]))[0], width=0.6)
    say(c, 1.56, 2.24, "folds that warm the air", pos="right")
    c.segment((1.90, 2.12), a(np.array([[1.46, 1.02]]))[0], width=0.6)
