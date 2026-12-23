"""F2, Chapter 1, fig:summary. The chapter in one picture: the body, the atom, and the element against the isotope."""

from _f2_01 import CODE, cloud, nucleus, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-01-summary", size=(w(0.95), 2.5), panels=3,
        alt="Three panels. The first, the body, a bar split into oxygen, carbon, hydrogen and nitrogen filling 96"
            " percent with a small rest. The second, the atom, a faint electron cloud with a small nucleus of"
            " protons and neutrons at its centre. The third, the element and the isotope, two nuclei with the same"
            " number of protons but a different number of neutrons, above the words relative atomic mass is the"
            " average over the isotopes.")
def summary(a, b, c):
    # panel 1: the body as a bar
    parts = [("O", 65, "plastid"), ("C", 18, "energy"), ("H", 10, "water"), ("N", 3, "dna"), ("", 4, "muted")]
    x = 0.0
    for sym, pct, col in parts:
        wseg = pct / 100 * 4.0
        a.polygon([(x, 0), (x + wseg, 0), (x + wseg, 0.7), (x, 0.7)], fill=tint(col, 0.55), color="ink", width=0.8)
        if sym:
            a.text((x + wseg / 2, 0.35), sym, pos="center", size="footnotesize")
        x += wseg
    a.text((2.0, 1.1), "the body: four elements", pos="center", size="footnotesize")

    # panel 2: the atom
    cloud(b, 0, 0, 1.9, seed=3, dots=160, size=0.55)
    nucleus(b, 0, 0, 4, 4, r=0.26)
    b.text((0, -2.5), "the atom: cloud and nucleus", pos="center", size="footnotesize")

    # panel 3: element against isotope, same protons, different neutrons
    nucleus(c, -1.3, 0, 6, 6, r=0.22)
    nucleus(c, 1.3, 0, 6, 8, r=0.22)
    c.text((-1.3, -1.6), "6 protons", pos="center", size="footnotesize")
    c.text((1.3, -1.6), "6 protons", pos="center", size="footnotesize")
    c.text((0, -2.5), "same element, two isotopes", pos="center", size="footnotesize")
