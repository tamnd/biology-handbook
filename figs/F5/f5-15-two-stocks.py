"""F5, Chapter 15, fig:f5-15-two-stocks (06-the-measurement-that-decides.md). Two mechanisms that give the rule of the
adder: two stores, each with its own event, or one store for the start of the copying of DNA."""

from _f5_15 import CODE, half, w, words  # noqa: F401
from bhb.figlib import figure, tint

HIGH = 2.6


def box(c, x, y, wide, lines, store=False):
    """A box about (x, y) with lines of words; a store is grey."""
    high = 0.2 + 0.17 * len(lines)
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.06, color="ink", width=0.9,
                   fill=tint("ink", 0.88) if store else "white")
    for k, line in enumerate(lines):
        words(c, x, y + 0.085 * (len(lines) - 1) - 0.17 * k, line)


@figure("f5-15-two-stocks", size=(w(1), HIGH), panels=2, cols=2,
        alt="Left: growth fills two stores, a division protein that leads to division and a starter protein that leads"
            " to the start of copying, with no link between them. Right: growth fills the starter protein, which leads"
            " to the start of copying, and from there to division.")
def stocks(cs):
    a, b = cs
    left, right, wide = 0.6, 1.82, 1.14
    for c in cs:
        half(c, HIGH)
    box(a, (left + right) / 2, 2.02, 0.95, ["growth"])
    for x, store, event in ((left, ["division protein"], ["division"]),
                            (right, ["starter protein"], ["copying starts"])):
        a.segment(((left + right) / 2 + (x - 1.21) * 0.4, 1.835), (x, 1.41), width=1.1, arrow="->")
        box(a, x, 1.22, wide, store, store=True)
        a.segment((x, 1.03), (x, 0.52), width=1.1, arrow="->")
        box(a, x, 0.33, wide, event)
    a.caption = "two stores"
    box(b, right, 2.02, 0.95, ["growth"])
    b.segment((right, 1.835), (right, 1.41), width=1.1, arrow="->")
    box(b, right, 1.22, wide, ["starter protein"], store=True)
    b.segment((right, 1.03), (right, 0.52), width=1.1, arrow="->")
    box(b, right, 0.33, wide, ["copying starts"])
    b.segment((right - wide / 2, 0.33), (left + 0.42, 0.33), width=1.1, arrow="->")
    box(b, left - 0.03, 0.33, 0.9, ["division"])
    b.caption = "division follows"
