"""F5, Chapter 3, fig:f5-03-boxes-and-arrows. Four equations of change as boxes, flows and influences."""

from _f5_03 import CODE, flow_box, influence, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four diagrams with rounded boxes, each with its equation under it. a: a box named birds with a solid arrow in"
       " marked k and a solid arrow out marked g x; a dashed arrow with a plus goes from the box to the arrow out. b: a"
       " box named plants with a solid arrow in marked r N; a dashed arrow with a plus goes from the box to the arrow"
       " in. c: a box named caffeine with one solid arrow out marked g c; a dashed arrow with a plus goes from the box to"
       " the arrow out. d: a box named water with one solid arrow out marked m and no dashed arrow.")
X0, X1, Y0, Y1 = 0.86, 1.66, 0.42, 0.78
MID = (Y0 + Y1) / 2


def diagram(c, name, into, out, dashed, equation, caption):
    c.view(0, 2.52, 0, 1.22)
    flow_box(c, X0, Y0, X1, Y1, name)
    if into:
        c.arrow((0.16, MID), (X0 - 0.02, MID), width=1.4)
        c.label((0.42, MID), into, pos="below")
    if out:
        c.arrow((X1 + 0.02, MID), (2.36, MID), width=1.4)
        c.label((2.1, MID), out, pos="below")
    if dashed == "out":
        influence(c, (1.42, Y1 + 0.02), (2.02, MID + 0.05), 0.13)
    if dashed == "in":
        influence(c, (1.1, Y1 + 0.02), (0.5, MID + 0.05), 0.13)
    c.label((1.26, 0.17), equation, pos="center")
    c.caption = caption


@figure("f5-03-boxes-and-arrows", size=(w(1), 3.2), panels=4, cols=2, alt=ALT)
def boxes(a, b, d, e):
    diagram(a, "birds", "k", "g\\,x", "out", r"dx/dt = k - g\,x", "egrets on a field")
    diagram(b, "plants", "r\\,N", "", "in", r"dN/dt = r\,N", "water hyacinth")
    diagram(d, "caffeine", "", "g\\,c", "out", r"dc/dt = -g\,c", "caffeine in the blood")
    diagram(e, "water", "", "m", "", r"dw/dt = -m", "a tank with a pump")
