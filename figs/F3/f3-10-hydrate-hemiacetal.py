"""F3, Chapter 10, fig:hydrate-hemiacetal. Water gives a hydrate; an alcohol gives a hemiacetal."""

from _f3_10 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two reactions drawn one above the other, each left to right with a double reaction arrow for a balance. The"
       " top reaction: a carbonyl group plus H O H, water, on the left, and on the right a carbon carrying two O H"
       " groups, labelled a hydrate. The bottom reaction: the same carbonyl group plus R O H, an alcohol, on the"
       " left, and on the right a carbon carrying one O H group and one O R group, labelled a hemiacetal. A note"
       " beside each reads the addition is reversible, so the two sides sit at a balance. A caption reads water gives"
       " a hydrate with two O H groups; an alcohol gives a hemiacetal with an O H and an O R.")


def _balance(c, x0, x1, y):
    """A double reaction arrow for a balance: the forward arrow on top, the back arrow below."""
    c.arrow((x0, y + 0.06), (x1, y + 0.06), color="ink", width=0.7)
    c.arrow((x1, y - 0.06), (x0, y - 0.06), color="ink", width=0.7)


def _carbonyl_up(c, cx, cy, color="ink"):
    c.label((cx, cy), r"\mathrm{C}", pos="center", size="small", color=color)
    double_bond(c, (cx, cy + 0.17), (cx, cy + 0.44), offset=0.045, color=color, width=0.9)
    c.label((cx, cy + 0.58), r"\mathrm{O}", pos="center", size="small", color=color)


@figure("f3-10-hydrate-hemiacetal", size=(w(1), 3.0), aspect="auto", alt=ALT)
def hydrate_hemiacetal(c):
    # top reaction: carbonyl + water -> hydrate
    yt = 2.35
    _carbonyl_up(c, 0.9, yt)
    c.label((1.7, yt + 0.1), r"\mathrm{+\;H_2O}", pos="center", size="small", color="accent")
    _balance(c, 2.6, 3.3, yt + 0.1)
    c.label((4.3, yt + 0.1), r"\mathrm{HO{-}C{-}OH}", pos="center", size="small", color="ink")
    c.text((4.3, yt - 0.35), "a hydrate: two O H groups", pos="center", size="footnotesize", color="mutedtext")

    # bottom reaction: carbonyl + alcohol -> hemiacetal
    yb = 0.95
    _carbonyl_up(c, 0.9, yb)
    c.label((1.7, yb + 0.1), r"\mathrm{+\;ROH}", pos="center", size="small", color="accent")
    _balance(c, 2.6, 3.3, yb + 0.1)
    c.label((4.3, yb + 0.1), r"\mathrm{RO{-}C{-}OH}", pos="center", size="small", color="ink")
    c.text((4.3, yb - 0.35), "a hemiacetal: one O H, one O R", pos="center", size="footnotesize", color="mutedtext")

    # the reactions are reversible
    c.text((2.95, yt + 0.5), "reversible", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.95, yb + 0.5), "reversible", pos="center", size="footnotesize", color="mutedtext")
