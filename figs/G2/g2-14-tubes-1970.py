"""G2, Chapter 14, fig:g2-14-tubes-1970 (section 3). The tests of 1970 as tubes. A drawing without counts."""

import math

import numpy as np

from _g2_14 import PROT, arc, inch, head, rna, say, tube, w, wave
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
PW = W / 5
WIDE = 0.66


def opened(c, x, y, r=0.13, turn=0, rna_kind="whole", heated=False):
    """A particle whose coat was opened: two arcs, with its RNA and an enzyme."""
    for a in (20, 200):
        c.spline(arc(x, y, r, a + turn, a + turn + 105), color="membrane", width=1.8, cap="round")
    if rna_kind == "whole":
        rna(c, wave(x - 0.10, x + 0.10, y + 0.02, 0.022, 0.09), 1.5)
    elif rna_kind == "cut":
        rs = sh.rng("bits", int(100 * x), int(100 * y))
        for _ in range(5):
            u, v, t = x + rs.uniform(-0.10, 0.10), y + rs.uniform(-0.08, 0.08), rs.uniform(0, math.pi)
            c.path([(u - 0.016 * math.cos(t), v - 0.016 * math.sin(t)), (u + 0.016 * math.cos(t), v + 0.016 * math.sin(t))], color="rna", width=1.7)
    if heated:
        c.path(sh.place(sh.blob(0.055, 0.03, rough=0.35, rs=sh.rng("heat", int(100 * x)), n=16), (x + 0.02, y - 0.07)), closed=True, fill="white", color="protein", width=0.8)
    else:
        c.circle((x + 0.02, y - 0.06), 0.035, n=20, fill=PROT, color="protein", width=0.9)


@figure("g2-14-tubes-1970", size=(W, H), aspect="equal",
        alt="Five tubes in a row, each with opened virus particles. 1: with the four building blocks of DNA; long blue chains are drawn, and below stands: DNA. An arrow leads from tube 1 to tube 2, to which "
            "a DNA cutter was added: the chains are in short pieces. 3: the RNA was destroyed first; hardly any DNA. 4: building blocks of RNA; no DNA. 5: heated virus; no DNA.")
def tubes(c):
    inch(c, W, H)
    y0, high = 1.02, 1.52
    places = [(-0.14, 0.24), (0.13, 0.50), (-0.12, 0.76)]
    for k in range(5):
        x = PW * (k + 0.5)
        head(c, x, H - 0.12, str(k + 1))
        tube(c, x, y0, WIDE, high, 0.76)
        for j, (a, b) in enumerate(places):
            opened(c, x + a, y0 + b, turn=50 * j + 30 * k, rna_kind="cut" if k == 2 else "whole", heated=k == 4)
    # the chains of DNA in tube 1, whole, and in tube 2, in pieces
    x = PW * 0.5
    for a, b, long, t in ((0.03, 0.22, 0.24, 12), (-0.27, 0.45, 0.27, -8), (0.05, 0.76, 0.24, 10), (-0.27, 0.98, 0.50, 3)):
        q = sh.place(wave(0, long, 0, 0.026, 0.12), (0, 0), t) + np.array([x + a, y0 + b])
        c.spline(q, color="dna", width=2.0, cap="round")
    x = PW * 1.5
    rs = sh.rng("pieces", 3)
    for a, b in ((0.08, 0.25), (0.18, 0.22), (0.24, 0.32), (-0.24, 0.46), (-0.15, 0.52), (-0.19, 0.38), (0.08, 0.74), (0.18, 0.80), (0.22, 0.68), (-0.20, 0.98), (-0.06, 1.02), (0.08, 0.96), (0.20, 1.01)):
        t = rs.uniform(0, math.pi)
        c.path([(x + a - 0.026 * math.cos(t), y0 + b - 0.026 * math.sin(t)), (x + a + 0.026 * math.cos(t), y0 + b + 0.026 * math.sin(t))], color="dna", width=2.0)
    c.arrow((PW * 0.5 + 0.36, 2.40), (PW * 1.5 - 0.36, 2.40), color="ink", width=1.4)
    c.path([(PW * 2, 0.05), (PW * 2, H - 0.05)], color="light", width=0.6)
    texts = (("building blocks", "of DNA", "DNA"), ("then a cutter", "of DNA", "short pieces"), ("RNA destroyed", "first", "hardly any"), ("building blocks", "of RNA", "no DNA"), ("virus heated", "first", "no DNA"))
    for k, (a, b, r) in enumerate(texts):
        x = PW * (k + 0.5)
        say(c, x, 0.80, a)
        say(c, x, 0.60, b)
        head(c, x, 0.20, r)
    c.path([(0.05, 0.40), (W - 0.05, 0.40)], color="light", width=0.6)
