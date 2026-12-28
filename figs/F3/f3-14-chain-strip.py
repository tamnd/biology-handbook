"""F3, Chapter 14, fig:f3-14-chain-strip. The four steps of the chain in a membrane fat."""

from _f3_14 import rad, span
from _f3_kit import CODE, card, chem, inch, lines  # noqa: F401
from bhb.figlib import figure

PANELS = 4


@figure("f3-14-chain-strip",
    size=(5.29, 2.3),
    alt="Four panels left to right, one for each step of the chain in a membrane fat. Panel one, initiation:"
    " a fatty acid L-H becomes a carbon radical L with a dot, labelled pulls off a hydrogen. Panel two,"
    " propagation: the carbon radical L with a dot meets oxygen and becomes a peroxyl radical L O O with a"
    " dot, labelled adds oxygen. Panel three, propagation: the peroxyl radical meets a second fatty acid"
    " L-H and becomes L O O H, and the second fat becomes a new radical L with a dot, labelled makes a new"
    " radical. A curved arrow under the panels runs from panel three back to panel two, labelled the new"
    " radical runs the loop again. Panel four, termination: two radicals L with a dot join into one bond"
    " L-L, labelled two join, the chain ends.")
def chain_strip(c):
    inch(c)

    def step(i, title, top, low, note):
        x = 0.65 + 1.33 * i
        card(c, x - 0.62, -0.95, x + 0.62, 0.95)
        c.text((x, 0.79), title, pos="center", color="muted")
        c.arrow((x, 0.22), (x, -0.16), color="accent", width=1.3)
        for y, row in ((0.42, top), (-0.36, low)):
            wide = [
                0.1 if p == "+" else span(p.strip(".")) - (0.03 if "-" in p else 0) + (0.07 if "." in p else 0)
                for p in row
            ]
            u = x - (sum(wide) + 0.06 * (len(row) - 1)) / 2
            for p, k in zip(row, wide, strict=True):
                if p == "+":
                    c.label((u + k / 2, y), "+", pos="center", color="muted")
                elif p.endswith("."):
                    rad(c, (u + (k - 0.07) / 2, y), p[:-1])
                else:
                    chem(c, (u + k / 2, y), p)
                u += k + 0.06
        lines(c, (x, -0.87), note, pos="above", gap=0)

    step(0, "initiation", ["L-H"], ["L."], "pulls off|a hydrogen")
    step(1, "propagation", ["L.", "+", "O2"], ["LOO."], "adds|oxygen")
    step(2, "propagation", ["LOO.", "+", "L-H"], ["LOOH", "+", "L."], "makes a|new radical")
    step(3, "termination", ["L.", "+", "L."], ["L-L"], "two join,|the chain ends")
    c.spline(
        [(3.31, -0.98), (3.1, -1.16), (2.65, -1.22), (2.2, -1.16), (1.98, -0.98)], color="accent", width=1.2, arrow="->"
    )
    c.text((2.65, -1.34), "the new radical runs the loop again", pos="center", color="accent")
