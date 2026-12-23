"""F2, Chapter 13, fig:equilibrium-across-scales. One number, the equilibrium constant, sorts every reaction."""

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = -18, 84
XAXIS = 2.6

MARKS = [
    (-14, r"K\approx10^{-14}", "water splits into H+ and OH-"),
    (-7, r"K\approx10^{-7}", "carbonic acid gives its first H+"),
    (1.7, r"K\approx50", "the HI reaction of this chapter"),
    (60, r"K>10^{60}", "hydrogen burns to water"),
]


@figure("f2-13-equilibrium-across-scales", size=(w(1), 3.5), aspect="auto",
        alt="A tall vertical ladder of the equilibrium constant K, marked in powers of ten from ten to the minus"
            " fourteen at the bottom up to ten to the eighty near the top. Near the bottom, at ten to the minus"
            " fourteen, a line marks the splitting of water into hydrogen and hydroxide ions. A little higher, near"
            " ten to the minus seven, a line marks carbonic acid giving up its first hydrogen ion. Near the middle,"
            " at about fifty, a line marks the hydrogen iodide reaction of this chapter, with reactant and product in"
            " like amounts. Near the top, above ten to the sixty, a line marks the burning of hydrogen to water,"
            " which runs essentially to completion. An arrow on the side notes that a small K means mostly reactant"
            " and a large K means mostly product.")
def equilibrium_across_scales(c):
    def Y(e):
        return (e - LO) / (HI - LO) * 6.6 + 0.3
    c.path([(XAXIS, Y(LO)), (XAXIS, Y(HI))], color="ink", width=1.0, arrow="->")
    c.label((XAXIS, Y(HI)), r"\log_{10} K", pos="above", size="footnotesize", color="ink")
    for e in (-14, 0, 20, 40, 60, 80):
        c.tick((XAXIS, Y(e)), (1, 0), length=3.0)
        c.label((XAXIS, Y(e)), str(e), pos="left", size="footnotesize", color="mutedtext", tick=True)
    for e, ksym, words in MARKS:
        c.segment((XAXIS, Y(e)), (XAXIS + 0.5, Y(e)), color="accent", width=1.1)
        c.point((XAXIS, Y(e)), color="accent", r=1.8)
        c.label((XAXIS + 0.6, Y(e)), ksym, pos="right", size="footnotesize", color="accent")
        c.text((XAXIS + 0.6, Y(e) - 0.22), words, pos="right", size="footnotesize", color="ink")
    # the reading arrow on the left
    c.arrow((0.7, Y(0)), (0.7, Y(HI)), color="muted", width=0.8)
    c.arrow((0.7, Y(0)), (0.7, Y(LO)), color="muted", width=0.8)
    c.text((0.7, Y(HI)), "mostly product", pos="above", size="footnotesize", color="mutedtext")
    c.text((0.7, Y(LO)), "mostly reactant", pos="below", size="footnotesize", color="mutedtext")
