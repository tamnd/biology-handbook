"""A2, Chapter 5, fig:a2-05-summary (summary.md). The chapter on one page: pull, slide, call."""

from _a2_05 import SHADE, head, sarcomere, small_arm, w
from bhb.figlib import figure

W, H = w(1), 2.45
UNITS = (1, 1, 2, 3, 5, 8, 13)
ALT = ("Three panels. Pull: an arm with a dark muscle on the front and a pale one on the back, and arrows for a large force near the hinge and a small one at the "
       "hand. Slide: a sarcomere drawn long and short, with a dark band of the same width in both. Call: seven bars of growing height for motor units of growing "
       "size, and an arrow from small to large.")


@figure("a2-05-summary", size=(W, H), aspect="equal", alt=ALT)
def summary(c):
    c.view(0, W, 0, H)
    for x, words in ((0.82, "Pull"), (2.62, "Slide"), (4.42, "Call")):
        head(c, x, H - 0.13, words)
    for x in (1.68, 3.56):
        c.segment((x, 0.10), (x, H - 0.10), color="muted", width=0.6)
    a = small_arm(c, 0.34, 0.75, 0.0037, up=92, fore=8)
    p = a.f(47, 12)
    c.arrow(p, (p[0], p[1] + 0.82), color="white", width=5.0)
    c.arrow(p, (p[0], p[1] + 0.80), color="accent", width=2.8)
    q = a.f(275, -40)
    c.arrow(q, (q[0], q[1] - 0.20), color="ink", width=1.8)
    a.hinge(8)
    k = 0.56
    sarcomere(c, 2.62, 1.52, k, 2.7, 0.52, rows=3, end=2.2)
    sarcomere(c, 2.62, 0.62, k, 1.9, 0.52, rows=3, end=2.2)
    for s in (-1, 1):
        c.path([(2.62 + s * 0.75 * k, 0.30), (2.62 + s * 0.75 * k, 1.90)], color="ink", width=0.7, dash="dashed")
    for i, u in enumerate(UNITS):
        x = 3.78 + 0.205 * i
        c.polygon([(x, 0.55), (x + 0.155, 0.55), (x + 0.155, 0.55 + 0.107 * u), (x, 0.55 + 0.107 * u)], fill=SHADE, color="ink", width=0.9)
    c.segment((3.72, 0.55), (5.22, 0.55), color="ink", width=1.0)
    c.arrow((3.80, 0.32), (5.16, 0.32), color="accent", width=1.8)
