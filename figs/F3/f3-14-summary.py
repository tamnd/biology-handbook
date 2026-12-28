"""F3, Chapter 14, fig:f3-14-summary. Redox with pairs of electrons, and radicals with single ones."""

from _f3_14 import rad, turning
from _f3_kit import CODE, Mol, both, card, dots, f, fish, hexagon, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-summary",
    size=(5.13, 3.2),
    alt="Two panels side by side. The left panel, headed two electrons at a time, shows a carbon climbing a"
    " short ladder from an alcohol to an aldehyde to an acid with its oxidation level rising from minus"
    " one to plus one to plus three, and below it a hydride drawn as an H with two dots and a minus sign"
    " moving on one curved arrow to a flat ring labelled NAD plus. The right panel, headed one electron at"
    " a time, shows a bond A-B breaking evenly into two radicals with dots by two fish-hook arrows, a loop"
    " of three arrows labelled chain, a flat ring that gives an H to stop it, labelled an antioxidant"
    " stops the chain, and an O2 marked with two dots. A line under the panels reads the flavin and oxygen"
    " belong to both sides.")
def summary(c):
    inch(c)
    for x0, x1 in ((0, 2.45), (2.6, 5.1)):
        card(c, x0, -1.2, x1, 1.2)
    c.text((1.22, 1.05), "two electrons at a time", pos="center", color="dna")
    c.text((3.85, 1.05), "one electron at a time", pos="center", color="accent")
    for i, (name, level) in enumerate((("alcohol", "-1"), ("aldehyde", "+1"), ("acid", "+3"))):
        x, y = 0.5 + 0.7 * i, 0.0 + 0.24 * i
        c.segment((x - 0.31, y), (x + 0.31, y), width=1.4)
        c.text((x, y + 0.11), name, pos="center")
        c.label((x, y - 0.12), level, pos="center", color="accent")
    c.text((0.62, 0.72), "level rises", pos="center", color="muted")
    c.label((0.45, -0.55), r"\mathrm{H}^{-}", pos="center", color="accent")
    dots(c, (0.42, -0.43), 90, "accent")
    hexagon(c, (1.4, -0.66), 0.2, width=1.2)
    push(c, (0.48, -0.4), (1.38, -0.42), bend=0.12)
    c.label((1.68, -0.66), f("NAD+"), pos="right", gap=0)
    c.text((1.22, -1.05), "a hydride moves", pos="center", color="dna")
    m = Mol(c, (2.95, 0.55), "A1:A 0,0; D1:B A1 0", b=0.42, width=1.3)
    fish(c, m.mid("A1", "D1", 0.56) + (0, 0.05), m["D1"] + (0.0, 0.12), bend=0.1)
    fish(c, m.mid("A1", "D1", 0.44) + (0, 0.05), m["A1"] + (0.0, 0.12), bend=-0.1)
    c.arrow((3.6, 0.55), (3.9, 0.55), width=1.1)
    rad(c, (4.15, 0.55), "A")
    rad(c, (4.6, 0.55), "B", side="left")
    c.text((3.85, 0.26), "a bond breaks evenly", pos="center")
    turning(c, (3.3, -0.4), 0.3)
    c.text((3.3, -0.4), "chain", pos="center", color="accent")
    c.arrow((4.02, -0.4), (3.68, -0.4), color="dna", width=1.3)
    c.label((3.85, -0.35), r"\mathrm{H}", pos="above", gap=0, color="dna")
    hexagon(c, (4.25, -0.4), 0.18, circle=True, width=1.2)
    rad(c, (4.8, -0.4), "O2")
    c.point((4.8 - 0.155, -0.38), color="accent", r=1.5)
    c.text((3.85, -0.9), "an antioxidant stops the chain", pos="center", color="dna")
    c.text((2.55, -1.36), "the flavin and oxygen belong to both sides", pos="center", color="muted")
