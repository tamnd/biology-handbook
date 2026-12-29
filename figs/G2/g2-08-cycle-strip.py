"""G2, Chapter 8, fig:g2-08-cycle-strip. One round of the ribosome on the message of beta-globin, in four panels."""

import numpy as np
from _g2_08 import AMINO, BODY, BODY2, CODE, OLD, POL, RNA, end, inch, say, tile, tint  # noqa: F401
from bhb.figlib import BACK, figure

PANELS = 4
STEP = 0.545  # from one codon to the next
MESSAGE = ["CAU", "CUG", "ACU"]


def body(c, x, y):
    """The ribosome with its P site at x."""
    c.rounded_rect(x - 0.86, y - 0.32, x + 0.86, y + 0.06, 0.16, fill=BODY2, color=OLD, width=0.9, layer=BACK)
    c.rounded_rect(x - 0.92, y + 0.08, x + 0.92, y + 0.95, 0.26, fill=BODY, color=OLD, width=0.9, layer=BACK)


def carrier(c, x, y, anticodon, lean, chain, color=RNA):
    """A tRNA whose anticodon, written from 5' to 3', stands over a codon at x. Its tip leans to one side."""
    for k, b in enumerate(reversed(anticodon)):
        tile(c, x + 0.17 * (k - 1), y + 0.32, b, w=0.155, h=0.18)
    pts = [(x, y + 0.42), (x, y + 0.6), (x + lean * 0.06, y + 0.66), (x + lean * 0.13, y + 0.66)]
    c.path(pts, color=color, width=7.2)
    c.path(pts, color=tint(color, 0.45), width=5.6)
    tip = np.array([x + lean * 0.2, y + 0.7])
    c.path([(x + lean * 0.13, y + 0.66), tip], color=color, width=1.2)
    for k, name in enumerate(chain):
        p = tip + (-0.03 * lean if len(chain) > 1 else 0, 0.06 + 0.165 * k)
        c.rounded_rect(p[0] - 0.17, p[1] - 0.078, p[0] + 0.17, p[1] + 0.078, 0.06, fill=tint(AMINO, 0.72), color=AMINO, width=0.7)
        c.text(p, r"\strut " + name, size="scriptsize")
    return tip


@figure(
    "g2-08-cycle-strip",
    size=(5.35, 3.55),
    alt=(
        "Four panels with the same ribosome, sites E, P and A, on the message CAU CUG ACU from 5 prime to 3 prime. 1: the "
        "tRNA for histidine with anticodon GUG holds the chain Met Val His in the P site, and the tRNA for leucine with "
        "anticodon CAG comes to the A site with a helper and GTP. 2: the chain has moved to leucine on the tRNA in the A "
        "site. 3: the ribosome has moved three bases to the right, the tRNA for leucine with the chain is in the P site and "
        "the empty one in the E site. 4: the empty tRNA has left and the codon ACU is free."
    ))
def cycle_strip(c):
    inch(c)
    chain, longer = ["His", "Val", "Met"], ["Leu", "His", "Val", "Met"]
    for n in range(4):
        x0, y = (n % 2) * 2.68, -(n // 2) * 1.82
        xs = [x0 + 0.72 + STEP * k + 0.0 for k in range(3)]
        p = xs[0] if n < 2 else xs[1]
        body(c, p, y)
        c.segment((x0 + 0.13, y - 0.02), (x0 + 2.18, y - 0.02), color=RNA, width=2.4)
        c.polygon([(x0 + 2.27, y - 0.02), (x0 + 2.17, y + 0.035), (x0 + 2.17, y - 0.075)], fill=RNA, color=RNA, width=0.3)
        end(c, (x0 + 0.13, y - 0.02), 5, pos="left", gap=1)
        end(c, (x0 + 2.27, y - 0.02), 3, pos="right", gap=1)
        for x, codon in zip(xs, MESSAGE, strict=True):
            for k, b in enumerate(codon):
                tile(c, x + 0.17 * (k - 1), y + 0.12, b, w=0.155, h=0.18)
        for k, site in enumerate("EPA"):
            say(c, p + STEP * (k - 1), y - 0.18, site)
        c.text((x0 - 0.05, y + 1.28), rf"\textbf{{{n + 1}}}")
        if n == 0:
            carrier(c, xs[0], y, "GUG", 1, chain)
            carrier(c, xs[1] + 0.42, y + 0.44, "CAG", -1, ["Leu"])
            u = xs[1] + 0.77
            c.spline([(u - 0.14, y + 0.84), (u + 0.1, y + 0.76), (u + 0.32, y + 0.88), (u + 0.3, y + 1.14), (u + 0.02, y + 1.2), (u - 0.18, y + 1.04)], closed=True, fill=tint(POL, 0.72), color=POL, width=0.9)
            c.text((u + 0.07, y + 0.98), "GTP", size="scriptsize")
            c.arrow((xs[1] + 0.2, y + 0.66), (xs[1] + 0.02, y + 0.42), color="ink", width=1.2)
        elif n == 1:
            carrier(c, xs[0], y, "GUG", 1, [])
            carrier(c, xs[1], y, "CAG", -1, longer)
        elif n == 2:
            carrier(c, xs[0], y, "GUG", 1, [])
            carrier(c, xs[1], y, "CAG", 1, longer)
            c.arrow((p + 0.45, y + 1.12), (p + 0.95, y + 1.12), color="ink", width=1.3)
        else:
            carrier(c, xs[0] - 0.42, y + 0.6, "GUG", 1, [])
            c.arrow((xs[0] + 0.05, y + 0.42), (xs[0] - 0.12, y + 0.66), color="ink", width=1.2)
            carrier(c, xs[1], y, "CAG", 1, longer)
