"""F2, Chapter 1, fig:summary. The chapter in one picture: the body, the atom, and the element against the isotope."""

from _f2_01 import CODE, cloud, nucleus, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-01-summary", size=(w(0.95), 2.5), panels=3,
        alt="Three panels left to right. The first, the body, a bar split into oxygen, carbon, hydrogen and nitrogen"
            " filling 96 percent and a small rest. The second, the atom, a fuzzy electron cloud with a small nucleus"
            " of protons and neutrons at its centre. The third, the element and the isotope, two nuclei with 6"
            " protons each, one with 6 neutrons and one with 8.")
def summary(a, b, c):
    # panel 1: the body as a bar
    a.caption, b.caption, c.caption = "the body", "the atom", "two isotopes"
    parts = [("O", 65, "plastid"), ("C", 18, "energy"), ("H", 10, "water"), ("N", 3, "dna"), ("", 4, "muted")]
    y = 1.6
    for sym, pct, col in parts:
        h = pct / 100 * 3.2
        a.polygon([(-0.5, y - h), (0.5, y - h), (0.5, y), (-0.5, y)], fill=tint(col, 0.55), color="ink", width=0.8)
        if pct > 5:
            a.text((0.55, y - h / 2), f"{sym}, {pct}\\%", pos="right")
        y -= h
    a.segment((0.55, y + 0.18), (0.8, y - 0.02), color="muted", width=0.5)
    a.text((0.8, y - 0.02), "N, 3\\%, and the rest", pos="right")

    # panel 2: the atom
    cloud(b, 0, 0, 1.7, seed=3, dots=500, size=0.07)
    nucleus(b, 0, 0, 4, 4, r=0.18)

    # panel 3: element against isotope, same protons, different neutrons
    for x, neutrons in ((-1.0, 6), (1.0, 8)):
        nucleus(c, x, 0.5, 6, neutrons, r=0.2)
        lines(c, (x, -0.6), rf"6 protons\\{neutrons} neutrons", pos="below")
