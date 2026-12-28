"""F2, Chapter 16, fig:half-reactions. One redox reaction split into two half-reactions that add back up; the
electrons cancel because as many are given as are taken."""

from _f2_16 import CODE, COPPER, ZINC, ball, electron, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-half-reactions", size=(w(0.9), 2.35),
        alt="Two half-reactions written one above the other, then added like a sum. The top line, the oxidation half,"
            " reads zinc gives two electrons to become a zinc ion. The second line, the reduction half, reads a copper"
            " ion takes two electrons to become copper metal. A horizontal rule sits below, as under a sum. The line"
            " under the rule is the whole reaction, zinc plus a copper ion gives a zinc ion plus copper, with no"
            " electrons left over. A note on the right reads two electrons given, two taken, so they cancel.")
def half_reactions(c):
    ion, blue = "#e9ebee", "#7fb2e3"
    for x0, x1, y, name in ((0, 2.9, 0.75, "oxidation"), (1.75, 4.65, -0.35, "reduction")):
        c.rounded_rect(x0, y - 0.27, x1, y + 0.27, 0.07, color="muted", width=0.9, fill="#f7f7f7")
        if name == "oxidation":
            c.text((x0, y + 0.29), name, pos="above right", gap=0, color="accent")
        else:
            c.text((x1, y + 0.29), name, pos="above left", gap=0, color="accent")
    ball(c, 0.4, 0.75, 0.2, ZINC, r"\mathrm{Zn}")
    c.arrow((0.72, 0.75), (1.12, 0.75), width=1.2)
    ball(c, 1.45, 0.75, 0.2, ion, r"\mathrm{Zn^{2+}}")
    c.label((1.87, 0.75), "+", pos="center")
    ball(c, 3.2, -0.35, 0.2, blue, r"\mathrm{Cu^{2+}}")
    c.label((2.78, -0.35), "+", pos="center")
    c.arrow((3.53, -0.35), (3.93, -0.35), width=1.2)
    ball(c, 4.25, -0.35, 0.2, COPPER, r"\mathrm{Cu}")
    for y in (0.75, -0.35):
        c.label((2.13, y), "2", pos="center")
        electron(c, 2.27, y, 0.055)
        electron(c, 2.43, y, 0.055)
    for x in (2.27, 2.43):
        c.arrow((x, 0.44), (x, -0.25), color="accent", width=1.4)
    c.text((2.14, 0.22), "two electrons", pos="left", color="accent")
    c.segment((0, -0.8), (4.65, -0.8), color="muted", width=0.9)
    c.text((0, -1.05), "sum", pos="right", gap=0)
    c.label((2.325, -1.05), r"\mathrm{Zn}+\mathrm{Cu^{2+}}\rightarrow\mathrm{Zn^{2+}}+\mathrm{Cu}", pos="center")
    c.text((2.325, -1.2), "two electrons given, two taken: they cancel", pos="below", color="accent")
