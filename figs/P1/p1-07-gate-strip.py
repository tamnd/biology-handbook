"""P1, Chapter 7, fig:p1-07-gate-strip (section 3). How two guard cells of a bean open the gap between them, in four steps."""

import numpy as np

from _p1_07 import GREEN, LEAF, guard, lead, oval, say, turned, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.45
WATER = tint("water", 0.55)
KAL = "rna"


def pair(c, x, open_, water=0.0, ions=0, pump=False, fibres=False, s=1.42):
    f = lambda p: turned(np.asarray(p, dtype=float), (x, 0), 0, s)
    if open_ > 0:
        a, b = guard(open_, 1), guard(open_, -1)
        c.polygon(f(np.vstack([a[:30], b[:30][::-1]])), fill="ink", color=None)
    for m in (1, -1):
        g = guard(open_, m)
        c.polygon(f(g), fill=WATER if water else tint("water", 0.86), color="ink", width=1.6)
        inner = lambda u: 0.135 * open_ * max(0.0, 1 - (2 * u / 0.66) ** 2) ** 0.7
        outer = lambda u: (0.215 + 0.075 * open_) * max(0.0, 1 - (2 * u) ** 2) ** 0.5
        if fibres:
            for u in np.linspace(-0.40, 0.40, 9):
                c.path(f([(m * (inner(u) + 0.008), u), (m * (outer(u * 1.03) - 0.006), u * 1.03)]), color="wall", width=1.3)
        for u in ((-0.24, 0.0, 0.24) if not fibres else ()):
            c.polygon(f(oval(m * (inner(u) + outer(u)) / 2, u, 0.036, 0.024)), fill=GREEN, color=None)
        for k in range(ions):
            u = -0.36 + 0.24 * k
            c.text(f([(m * (inner(u) + outer(u)) / 2, u)])[0], "+", color=KAL, pos="center", size="small")
        if pump:
            for u in (-0.20, 0.20):
                p = f([(m * outer(u), u)])[0]
                c.circle(p, 0.040, fill=KAL, color="ink", width=0.7)
    if open_ == 0:
        c.path(f([(0, -0.32), (0, 0.32)]), color="ink", width=2.0)


@figure("p1-07-gate-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels, each with two guard cells seen from outside. Panel a: the gap is shut, and light reaches pumps on the outer "
            "walls. Panel b: plus signs for potassium go into both cells. Panel c: arrows of water go into the cells. Panel d: both "
            "cells are swollen and bent, stripes of fibres run across them, and a gap lies open between them.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.74, 0.74)
    pair(a, 0, 0, pump=True)
    for m in (-1, 1):
        for u in (0.36, 0.02):
            a.arrow((m * 0.98, u + 0.30), (m * 0.42, u + 0.10), color="dna", width=1.5)
    say(a, 0.94, -0.56, "blue light")
    say(a, -0.86, -0.42, "pump")
    lead(a, (-0.60, -0.383), (-0.33, -0.30))
    a.caption = "light starts the pumps"
    pair(b, 0, 0, ions=4, pump=True)
    for m in (-1, 1):
        for u in (0.44, 0.0, -0.44):
            b.text((m * 0.92, u), "+", color=KAL, pos="center")
            b.arrow((m * 0.82, u), (m * 0.40, u * 0.72), color=KAL, width=1.0)
    say(b, 0.80, -0.62, "potassium")
    b.caption = "potassium goes in"
    pair(d, 0, 0.35, water=1, ions=4)
    for m in (-1, 1):
        for u in (0.30, -0.30):
            d.arrow((m * 0.95, u), (m * 0.42, u * 0.8), color="water", width=0.9)
    say(d, 0.92, 0.0, "water")
    d.caption = "water follows, the pressure rises"
    pair(e, 0, 1, water=1, fibres=True)
    say(e, 0.92, 0.42, "fibres")
    lead(e, (0.65, 0.367), (0.36, 0.23))
    say(e, -0.90, -0.42, "open gap")
    lead(e, (-0.52, -0.36), (-0.03, -0.12))
    e.caption = "fibres across make both cells bend"
