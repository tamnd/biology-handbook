"""F3, Chapter 14, fig:f3-14-oxidation-level. The rule that counts the bonds of a carbon, and five one-carbon
molecules in order of their level."""

from _f3_kit import CODE, Mol, chem, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-oxidation-level",
    size=(5.29, 3.0),
    alt="Two parts. On the left, the counting rule: a central carbon with four bonds drawn out, one to O"
    " marked plus one, one to N marked plus one, one to H marked minus one, one to another C marked zero,"
    " and below it a double bond from C to O marked plus two. On the right, a ladder of five one-carbon"
    " molecules drawn as rungs rising left to right, each with its oxidation level below it: methane C H 4"
    " at minus four, methanol C H 3 O H at minus two, methanal C H 2 O at zero, formic acid H C O O H at"
    " plus two, and carbon dioxide C O 2 at plus four. An upward arrow along the ladder is labelled more"
    " oxidised, a downward arrow more reduced. A caption reads each step up raises the level by two.")
def oxidation_level(c):
    inch(c)
    c.text((0.75, 1.2), "each bond counts", pos="center", color="muted")
    m = Mol(c, (0.75, 0.3), "C:C 0,0; O:O C 90; N:N C 0; H:H C 180; C1:C C 270", b=0.45, width=1.3, hi="C")
    for n, (dx, dy), s, col in (
        ("O", (0.07, -0.2), "+1", "accent"),
        ("N", (-0.17, -0.13), "+1", "accent"),
        ("H", (0.17, 0.13), "-1", "dna"),
        ("C1", (-0.07, 0.18), "0", "muted"),
    ):
        c.label(m[n] + (dx, dy), s, pos={"O": "right", "C1": "left"}.get(n, "center"), gap=0, color=col)
    Mol(c, (0.4, -0.72), "C:C 0,0; O:O C 0 =", b=0.36, width=1.3)
    c.label((0.95, -0.72), "+2", pos="right", gap=0, color="accent")
    c.segment((1.68, 1.3), (1.68, -1.3), color="muted", width=0.7)
    xs = [2.12 + 0.69 * i for i in range(5)]
    for i, (x, form, name) in enumerate(
        zip(
            xs,
            ("CH4", "CH3OH", "CH2O", "HCOOH", "CO2"),
            ("methane", "methanol", "methanal", "formic|acid", "carbon|dioxide"),
            strict=True,
        )
    ):
        y = -0.78 + 0.4 * i
        c.segment((x - 0.29, y), (x + 0.29, y), width=1.4)
        chem(c, (x, y + 0.14), form)
        c.label((x, y - 0.13), ("-4", "-2", "0", "+2", "+4")[i], pos="center", color="accent")
        lines(c, (x, y - 0.22), name, pos="below", gap=0, color="muted")
    c.arrow((2.0, -0.1), (4.1, 1.12), color="accent", width=1.3)
    c.text((2.85, 0.68), "more oxidised", pos="left", gap=0, color="accent")
    c.arrow((5.15, 0.1), (3.6, -0.8), color="dna", width=1.3)
    c.text((4.5, -0.72), "more reduced", pos="center", color="dna")
    c.text((3.5, -1.42), "each step up raises the level by two", pos="center", color="muted")
