"""G2, Chapter 2, fig:g2-02-parting. How two strands part in warm water and find each other again, in four steps."""

import numpy as np

from _g2_02 import PAIR, STRAND, fill, inch, part, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.95
SEQ = "GCGCATTATAGCCG"
STEP, WIDE, Y0 = 0.142, 0.60, 0.70


@figure("g2-02-parting", size=(W, H), aspect="equal",
        alt=("Four panels with the same piece of DNA of fourteen pairs, G and C at both ends and A and T in the middle. Panel 1, closed: all "
        "pairs are joined. Panel 2, a bubble: the six pairs in the middle are open. Panel 3, apart: two single strands. Panel 4, "
        "closing: the lower seven pairs are joined again, and the upper parts still stand open."))
def parting(c):
    inch(c, W, H)
    n = len(SEQ)
    k = np.arange(n)

    def closed(i):
        return 0 * i, 0 * i

    def bubble(i):
        g = 0.17 * np.where((i > 3.4) & (i < 9.6), np.sin(np.pi * (i - 3.4) / 6.2), 0.0) ** 0.7
        return g, g

    def apart(i):
        return 0.20 + 0.05 * np.sin(i * 0.75), 0.20 + 0.05 * np.sin(i * 0.62 + 2)

    def closing(i):
        g = 0.24 * np.clip((i - 6.2) / 7.0, 0, 1) ** 0.8
        return g, g
    for j, (shape, words) in enumerate(((closed, "closed"), (bubble, "a bubble"), (apart, "apart"), (closing, "closing"))):
        mid = 0.62 + 1.345 * j
        fine = np.linspace(-0.6, n - 0.4, 120)
        for side, col in ((-1, STRAND[0]), (1, STRAND[1])):
            off = shape(fine)[0 if side < 0 else 1]
            x = mid + side * (WIDE / 2 + 0.03 + off)
            c.path(np.column_stack([x, Y0 + STEP * fine]), color=col, width=2.6)
            for i in k:
                b = SEQ[i] if side < 0 else PAIR[SEQ[i]]
                o = float(shape(np.array(float(i)))[0 if side < 0 else 1])
                a = mid + side * (WIDE / 2 + o)
                e = a - side * (part(b) * WIDE - 0.008)
                y = Y0 + STEP * i
                c.path([(a, y - 0.062), (e, y - 0.062), (e, y + 0.062), (a, y + 0.062)], closed=True, fill=fill(b), color=fill(b), width=0.2)
                c.text(((a + e) / 2, y), r"\strut " + b, pos="center", size="footnotesize")
            for i, end in ((-1.45, "5'" if side < 0 else "3'"), (n + 0.35, "3'" if side < 0 else "5'")):
                o = float(shape(np.array(float(np.clip(i, -0.6, n - 0.4))))[0 if side < 0 else 1])
                say(c, mid + side * (WIDE / 2 + 0.03 + o), Y0 + STEP * i, end)
        say(c, mid, 0.17, f"{j + 1}  {words}")
