"""M1, Chapter 6, fig:m1-06-ribonuclease (section 2). Ribonuclease A drawn from entry 7RSA with its four disulfide bridges, and the same chain pulled straight."""

import numpy as np

from _m1_06 import BRIDGES, View, bridge, head, inch, lead, looking, native, ribbon, say, spin, w
from bhb.figlib import figure

W, H = w(1), 3.5


@figure("m1-06-ribonuclease", size=(W, H), aspect="equal",
        alt="Left: a ribbon drawing of ribonuclease A with three helices and a bent sheet of strands, and four short bars that join parts of the chain. Its two ends are "
            "marked N and C. Right: the same chain as one straight upright line from 1 to 124. Four arcs join the numbers 26 and 84, 40 and 95, 58 and 110, and 65 and 72.")
def ribonuclease(c):
    inch(c)
    c.view(0, W, 0, H)
    chain, _, kind = native()
    rot, mid = looking(chain)
    v = View(c, spin(spin(spin(rot, 2, 90), 1, -50), 0, -10), mid, (1.52, 1.62), 0.068)
    on = ribbon(v, chain, kind, color="protein", k0=0.35)
    for a, b in BRIDGES:
        bridge(c, on[a], on[b], width=2.6)
    for n, words in ((1, "N"), (124, "C")):
        p = v(chain[n]["CA"])
        d = (p - np.array([1.52, 1.62])) / np.hypot(*(p - np.array([1.52, 1.62])))
        head(c, *(p + 0.17 * d), words)
    head(c, 1.52, H - 0.12, "folded")
    # the straight chain
    x, y0, y1 = 3.95, 0.22, H - 0.5

    def at(n):
        return y1 - (n - 1) / 123 * (y1 - y0)

    c.path([(x, y0), (x, y1)], color="protein", width=2.4)
    for a, b in BRIDGES:
        out = 0.11 * (b - a) ** 0.52
        t = np.linspace(0, np.pi, 40)
        m, r = (at(a) + at(b)) / 2, (at(a) - at(b)) / 2
        s = 1 if (a, b) in ((26, 84), (65, 72)) else -1
        c.path([(x + s * out * np.sin(q), m + r * np.cos(q)) for q in t], color="accent", width=1.8)
        for n in (a, b):
            c.circle((x, at(n)), 0.04, fill="accent", color="white", width=0.5)
            say(c, x - s * 0.08, at(n), str(n), pos="left" if s > 0 else "right")
    head(c, x, y1 + 0.13, "N")
    head(c, x, y0 - 0.12, "C")
    head(c, x + 0.45, H - 0.12, "pulled straight")
    lead(c, (x + 0.86, 0.98), (x + 0.68, 1.38))
    say(c, x + 0.92, 0.86, "bridge")
