"""F3, Chapter 14, fig:f3-14-hydride. A hydride beside a proton, and the move of a hydride from a donor to an
acceptor."""

from _f3_kit import CODE, Mol, ball, dots, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-14-hydride",
    size=(4.49, 2.3),
    alt="Two parts. On the left, two particles compared: a hydride drawn as the letter H with two dots beside"
    " it and a minus sign, labelled a hydride, one proton and two electrons; and a proton drawn as the"
    " letter H with a plus sign and no dots, labelled a proton, one proton and no electrons. On the right,"
    " the move: a carbon carrying an O H above and an H at its right, labelled the donor carbon, with a"
    " single curved arrow, marked one pair, running from this carbon-to-hydrogen bond across to a ball"
    " lettered A, the acceptor, on the right. A caption reads one curved arrow carries the hydrogen and"
    " its pair from the donor to the acceptor.")
def draw_hydride(c):
    inch(c)
    for y, col, sign, words in (
        (0.55, "accent", "-", "a hydride:|one proton,|two electrons"),
        (-0.55, "dna", "+", "a proton:|one proton,|no electrons"),
    ):
        c.circle((0.3, y), 0.24, fill=tint(col, 0.85), color=None)
        c.label((0.33, y), r"\mathrm{H}^{" + sign + "}", pos="center", color=col)
        if col == "accent":
            dots(c, (0.18, y), 180, "accent")
        lines(c, (0.62, y), words, pos="right", align="left", gap=0, color=col)
    c.segment((1.8, 0.95), (1.8, -0.95), color="muted", width=0.7)
    m = Mol(c, (2.65, 0.1), "C:C 0,0; O:OH C 90; R1:R C 180; H1:H C 0; H2:H C 270", b=0.42, width=1.3, hi="H1 C-H1")
    push(c, m.mid("C", "H1", 0.5) + (0, 0.05), (3.98, 0.16), bend=0.26)
    ball(c, (4.12, 0.1), 0.13, "A", fill="dna", k=0.7)
    c.text((4.02, -0.2), "acceptor", pos="center", color="dna")
    c.text((2.6, -0.65), "the donor carbon", pos="center")
    c.text((3.5, 0.62), "one pair", pos="center", color="accent")
    lines(
        c,
        (2.2, -1.05),
        "one curved arrow carries the hydrogen and its pair|from the donor to the acceptor",
        pos="below",
        gap=0,
        color="muted",
    )
