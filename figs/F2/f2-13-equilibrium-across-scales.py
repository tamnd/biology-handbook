"""F2, Chapter 13, fig:equilibrium-across-scales. One number, the equilibrium constant, sorts every reaction."""

from _f2_13 import CODE, w
from bhb.figlib import figure

STEP = 0.0325          # inches for one power of ten
MARKS = [(-14, r"K\approx10^{-14}", r"water splits into H$^+$ and OH$^-$"),
         (-7, r"K\approx10^{-7}", r"carbonic acid gives its first H$^+$"),
         (1.7, r"K\approx50", "the HI reaction of this chapter"),
         (60, r"K>10^{60}", "hydrogen burns to water")]


@figure("f2-13-equilibrium-across-scales", size=(w(1), 3.5),
        alt="A tall vertical ladder of the equilibrium constant K, marked in powers of ten from ten to the minus"
            " fourteen at the bottom up to ten to the eighty near the top. Near the bottom, at ten to the minus"
            " fourteen, a line marks the splitting of water into hydrogen and hydroxide ions. A little higher, near"
            " ten to the minus seven, a line marks carbonic acid giving up its first hydrogen ion. Near the middle,"
            " at about fifty, a line marks the hydrogen iodide reaction of this chapter, with reactant and product in"
            " like amounts. Near the top, above ten to the sixty, a line marks the burning of hydrogen to water,"
            " which runs essentially to completion. An arrow on the side notes that a small K means mostly reactant"
            " and a large K means mostly product.")
def equilibrium_across_scales(c):
    c.arrow((0, -17 * STEP), (0, 85 * STEP), width=1.2)
    c.label((0, 85 * STEP), r"K", pos="above")
    for e in (0, 20, 40, 60, 80):
        c.tick((0, e * STEP), (1, 0), length=4)
        c.label((-0.07, e * STEP), "1" if e == 0 else rf"10^{{{e}}}", pos="left")
    for e, value, words in MARKS:
        c.segment((-0.07, e * STEP), (0.28, e * STEP), color="accent", width=1.8)
        c.label((0.34, e * STEP), value, pos="right", color="accent")
        c.text((1.22, e * STEP), words, pos="right")
    c.arrow((0.15, 60 * STEP), (0.15, 72 * STEP), color="accent", width=1.4)
    c.arrow((-0.85, 4 * STEP), (-0.85, 80 * STEP), color="muted", width=1.4)
    c.arrow((-0.85, -1 * STEP), (-0.85, -16 * STEP), color="muted", width=1.4)
    c.text((-0.93, 44 * STEP), r"large $K$:", pos="left")
    c.text((-0.93, 38.5 * STEP), "mostly product", pos="left")
    c.text((-0.93, -5.5 * STEP), r"small $K$:", pos="left")
    c.text((-0.93, -11 * STEP), "mostly reactant", pos="left")
