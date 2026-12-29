"""M1, Chapter 8, fig:m1-08-across-scales (section 8). Eight pairs on a ladder of dissociation constants."""

import math

from _m1_08 import inch, say
from bhb.figlib import figure

W, H = 5.29, 3.55
AVOGADRO = 6.022e23
PAIRS = [("glucose, lentil protein", 4.3e-3, "4.3 mmol/L"), ("a sugar, bean protein", 5.9e-5, "59 µmol/L"), ("FAD, MnmG", 1.0e-5, "10 µmol/L"),
         ("oxygen, myoglobin", 9.0e-7, "0.9 µmol/L"), ("dye, antibody", 3.1e-10, "0.31 nmol/L"), ("RNA, Puf4", 1.2e-10, "120 pmol/L"),
         ("dye, best antibody", 2.7e-13, "0.27 pmol/L"), ("biotin, avidin", 1.0e-15, "1 fmol/L")]
GAPS = ["7 nm", "30 nm", "55 nm", "0.12 µm", "1.7 µm", "2.4 µm", "18 µm", "0.12 mm"]
UNITS = {"nm": 1e-9, "µm": 1e-6, "mm": 1e-3}


def gap(k):
    """The mean distance in metres between molecules at the concentration k in mol/L."""
    return (1 / (k * 1000 * AVOGADRO)) ** (1 / 3)


@figure("m1-08-across-scales", size=(W, H),
        alt="A ladder of the dissociation constant in steps of ten, from 10 to the minus 2 down to 10 to the minus 15 moles in a litre, with eight named pairs: "
            "glucose in a lentil protein, a sugar in a bean protein, FAD in MnmG, oxygen in myoglobin, dye in an antibody, RNA in Puf4, dye in the best antibody, "
            "biotin in avidin. A second scale gives the distance between free ligands, 7 nanometres to 0.1 millimetres.")
def across_scales(c):
    inch(c, W, H)
    top, step, x0 = 2.88, 0.205, 0.62

    def y(k):
        return top + step * (math.log10(k) + 2)

    c.segment((x0 - 0.05, top + 0.08), (x0 - 0.05, y(1e-15) - 0.08), width=1.4)
    c.segment((x0 + 0.05, top + 0.08), (x0 + 0.05, y(1e-15) - 0.08), width=1.4)
    for d in range(2, 16):
        c.segment((x0 - 0.05, y(10.0 ** -d)), (x0 + 0.05, y(10.0 ** -d)), width=0.9)
        if d in (3, 6, 9, 12, 15):
            c.label((x0 - 0.10, y(10.0 ** -d)), rf"10^{{-{d}}}", pos="left", tick=True)
    say(c, 0.02, 3.36, r"$K_\mathrm{d}$ (mol/L)", pos="right", gap=0)
    say(c, 1.28, 3.36, "ligand and protein", pos="right", gap=0)
    say(c, 3.12, 3.36, r"$K_\mathrm{d}$", pos="right", gap=0)
    say(c, 4.12, 3.44, "distance between", pos="right", gap=0)
    say(c, 4.12, 3.27, "free ligands", pos="right", gap=0)
    for n, ((name, k, value), g) in enumerate(zip(PAIRS, GAPS, strict=True)):
        size, u = g.split()
        assert abs(gap(k) / (float(size) * UNITS[u]) - 1) < 0.06, (name, gap(k))
        row = 2.84 - 0.385 * n
        c.path([(x0 + 0.02, y(k)), (x0 + 0.24, y(k)), (1.10, row), (1.22, row)], color="muted", width=0.8)
        c.circle((x0, y(k)), 0.045, fill="accent", color="ink", width=0.6)
        say(c, 1.28, row, name, pos="right", gap=0)
        say(c, 3.12, row, value, pos="right", gap=0)
        say(c, 4.42, row, g, pos="right", gap=0)
