"""F2, Chapter 5, fig:base-pairs. The two base pairs of DNA drawn flat: adenine with thymine across two hydrogen
bonds, guanine with cytosine across three. The ends of each dotted bond are marked N or O."""

from _f2_05 import CODE, DNA, w  # noqa: F401
from bhb.figlib import figure, tint


def base(c, x, y, letter, wdt=0.9, hgt=1.4):
    c.rounded_rect(x - wdt / 2, y - hgt / 2, x + wdt / 2, y + hgt / 2, 0.14,
                   color=DNA, width=1.0, fill=tint(DNA, 0.82))
    c.text((x, y), letter, pos="center")


def pair(c, cx, left, right, bonds, title):
    gap = 1.9
    lx, rx = cx - gap / 2, cx + gap / 2
    base(c, lx, 0, left)
    base(c, rx, 0, right)
    n = len(bonds)
    for k, (a, b) in enumerate(bonds):
        y = (k - (n - 1) / 2) * 0.42
        c.segment((lx + 0.47, y), (rx - 0.47, y), color="accent", width=1.3, dash="dotted")
        c.text((lx + 0.47, y), a, pos="left", size="footnotesize", color="mutedtext", gap=1.2)
        c.text((rx - 0.47, y), b, pos="right", size="footnotesize", color="mutedtext", gap=1.2)
    c.text((cx, -1.35), title, pos="below", size="footnotesize")


@figure("f2-05-base-pairs", size=(w(0.95), 2.4), aspect="auto",
        alt="Two base pairs drawn as flat shapes. On the left, adenine faces thymine, joined across the middle by two"
            " dotted lines, each a hydrogen bond. On the right, guanine faces cytosine, joined by three dotted lines."
            " The ends of each dotted line are marked N or O. A label notes two bonds for A to T and three for G to C.")
def base_pairs(c):
    pair(c, 2.3, "A", "T", [("N", "N"), ("N", "O")], "A\u2013T: 2 hydrogen bonds")
    pair(c, 7.3, "G", "C", [("O", "N"), ("N", "N"), ("N", "O")], "G\u2013C: 3 hydrogen bonds")
