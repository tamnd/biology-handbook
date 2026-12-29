"""F7, Chapter 14, fig:f7-14-two-weighings. Four steps: many pieces, one is let through, gas breaks it, its parts are weighed."""

import math

import numpy as np
from _f7_14 import BLUE, CODE, PALE, RED, card, chain, fragments, inch, letter, lines, plus, say, spectrum, wave  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 4
W, H = 5.29, 3.55
PIECE = "GTDVQAWIR"


@figure(
    "f7-14-two-weighings",
    size=(W, H),
    alt=(
        "Four panels in a row. 1: three strings of beads of different length fly in. 2: a gate lets one kind of string through and stops the others. 3: the string hits small balls of gas, and copies of it break at different places. "
        "4: the parts give a spectrum. Below, the peptide GTDVQAWIR as nine beads with a dashed line between V and Q. The four beads on the left are named b4, and the five beads on the right y5."
    ))
def strip(c):
    inch(c, W, H)
    names = ("many pieces|fly in", "one ratio|may pass", "gas breaks|the piece", "the parts|are weighed")
    for k, words in enumerate(names):
        x = 0.61 + 1.355 * k
        card(c, x - 0.6, 1.95, x + 0.6, 3.05)
        lines(c, (x, 1.65), words)
        c.text((x - 0.49, 3.05 - 0.13), r"\textbf{" + str(k + 1) + "}")
        if k < 3:
            c.arrow((x + 0.61, 2.5), (x + 0.745, 2.5), color="muted", width=1.2)
    dark, pale, mid = tint(BLUE, 0.35), "white", tint("muted", 0.6)
    # 1
    x = 0.61
    chain(c, wave(x - 0.2, 2.86, 6), fill=pale)
    chain(c, wave(x - 0.42, 2.55, 9), fill=dark)
    chain(c, wave(x - 0.42, 2.24, 4), fill=mid)
    chain(c, wave(x + 0.12, 2.17, 4), fill=pale)
    # 2
    x += 1.355
    for y0, y1 in ((1.98, 2.41), (2.69, 3.02)):
        c.polygon([(x - 0.17, y0), (x - 0.07, y0), (x - 0.07, y1), (x - 0.17, y1)], fill=tint("muted", 0.4), color="ink", width=0.8)
    chain(c, wave(x - 0.3, 2.55, 9), fill=dark)
    chain(c, wave(x - 0.52, 2.18, 4, step=0.09), fill=mid, )
    # 3
    x += 1.355
    b = wave(x - 0.5, 2.78, 9, step=0.1)
    chain(c, [(p + 0.05, q) for p, q in b[:4]], fill=tint(RED, 0.45))
    chain(c, [(p + 0.17, q) for p, q in b[4:]], fill=dark)
    b = wave(x - 0.5, 2.2, 9, step=0.1)
    chain(c, [(p + 0.05, q) for p, q in b[:2]], fill=tint(RED, 0.45))
    chain(c, [(p + 0.17, q) for p, q in b[2:]], fill=dark)
    for p, q in ((-0.02, 2.5), (-0.3, 2.5), (0.3, 2.49), (0.02, 2.95), (-0.1, 2.02)):
        c.circle((x + p, q), 0.028, fill="ink", color="ink", width=0.5)
    # 4: the real spectrum of this piece, scan 9717
    x += 1.355
    c.segment((x - 0.5, 2.1), (x + 0.52, 2.1), width=0.8)
    ions = fragments(PIECE)
    for mz, h in spectrum(9717):
        if mz > 950 or h < 1.5:
            continue
        near = [n[0] for n, t in ions.items() if abs(t - mz) < 0.01]
        col = {"y": BLUE, "b": RED}.get(near[0]) if near else "muted"
        p = x - 0.5 + 1.0 * (mz - 100) / 850
        c.segment((p, 2.1), (p, 2.1 + 0.72 * h / 100), color=col, width=1.1)
    # the names of the parts
    xs = [1.35 + 0.33 * k + (0.2 if k > 3 else 0) for k in range(9)]
    y = 0.75
    c.segment((xs[0], y), (xs[8], y), width=0.9)
    for k, a in enumerate(PIECE):
        c.circle((xs[k], y), 0.125, fill=tint(RED, 0.72) if k < 4 else tint(BLUE, 0.72), color=RED if k < 4 else BLUE, width=1.0)
        letter(c, xs[k], y, a)
    m = (xs[3] + xs[4]) / 2
    c.segment((m, y - 0.26), (m, y + 0.26), width=1.2, dash="dashed")
    for a, b_, col, words in ((xs[0] - 0.12, xs[3] + 0.12, RED, "four from the front: b$_4$"), (xs[4] - 0.12, xs[8] + 0.12, BLUE, "five from the end: y$_5$")):
        c.path([(a, y - 0.2), (a, y - 0.3), (b_, y - 0.3), (b_, y - 0.2)], color=col, width=1.1)
        say(c, (a + b_) / 2, y - 0.5, words, color=col)
    say(c, xs[0] - 0.24, y, "front", pos="left")
    say(c, xs[8] + 0.24, y, "end", pos="right")
