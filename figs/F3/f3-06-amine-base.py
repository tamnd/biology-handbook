"""F3, Chapter 6, fig:f3-06-amine-base. The lone pair of methylamine takes a proton."""

from _f3_06 import PKA
from _f3_kit import CODE, Mol, f, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-06-amine-base",
    size=(4.75, 1.8),
    alt="On the left, a methylamine molecule, written H3C joined to NH2, with a lone pair of electrons drawn"
    " as two dots on the nitrogen. A curved arrow runs from the lone pair to a nearby proton, a small"
    " circle marked H plus. A reaction arrow points right. On the right is the product, the methylammonium"
    " ion, written H3C joined to NH3 with a plus charge. A caption reads the nitrogen lone pair takes the"
    " proton; the ammonium ion that forms has pKa 10.6.")
def amine_base(c):
    inch(c)
    m = Mol(c, (0.25, 0), "C1:H3C 0,0; N:NH2 C1 0", b=0.5, width=1.2)
    q = m.lone("N", 90, color="accent")
    c.circle((1.5, 0.42), 0.14, color="ink", width=1.0, fill=tint("accent", 0.85))
    c.label((1.5, 0.42), f("H+"), pos="center")
    push(c, q + (0.02, 0.05), (1.34, 0.47), bend=-0.14)
    go(c, 1.95, 2.75, 0)
    m = Mol(c, (3.35, 0), "C1:H3C 0,0; N:NH3+ C1 0", b=0.5, width=1.2)
    c.text((0.6, -0.3), "methylamine", pos="center")
    c.text((3.7, -0.3), "methylammonium", pos="center")
    lines(
        c,
        (2.2, -0.55),
        f"the lone pair of nitrogen takes the proton;|the ammonium ion that forms has {PKA} 10.6",
        pos="below",
        gap=0,
        color="muted",
    )
