"""M2, Chapter 15, fig:m2-15-switch. The liver cell with glucagon and with insulin."""

from _m2_15 import card, inch, lines, phosphate
from bhb.figlib import figure, tint

NAMES = ["phosphorylase", "synthase", "pyruvate kinase", "enzyme with two ends"]
STATES = {"glucagon": ["on", "off", "off", "removes|the signal"], "insulin": ["off", "on", "on", "makes|the signal"]}
PANELS = 4
WIDE, ROW = 2.6, 0.5


def column(c, x, hormone):
    marked = hormone == "glucagon"
    card(c, x, -0.08, x + WIDE, 2.62)
    c.text((x + WIDE / 2, 2.45), rf"\textbf{{{hormone} leads}}")
    for k, (name, state) in enumerate(zip(NAMES, STATES[hormone], strict=True)):
        y = 2.08 - ROW * k
        on = state == "on" or k == 3
        c.text((x + 0.13, y), rf"\textbf{{{k + 1}}}")
        c.rounded_rect(x + 0.26, y - 0.14, x + 1.74, y + 0.14, 0.12, fill=tint("protein", 0.68) if on else "white", color="protein",
                       width=1.5 if on else 0.9)
        c.text((x + 0.97, y), name)
        if marked:
            phosphate(c, (x + 1.66, y + 0.15))
        lines(c, (x + 2.17, y), state)
    y = 0.13
    if marked:
        lines(c, (x + 0.68, y + 0.02), "glycogen,|small molecules")
        c.arrow((x + 1.27, y), (x + 1.56, y), color="series1", width=2.4)
        c.text((x + 1.88, y), "glucose")
        c.arrow((x + 2.22, y), (x + 2.52, y), color="series1", width=2.4)
    else:
        c.text((x + 0.48, y), "glucose")
        c.arrow((x + 0.86, y), (x + 1.3, y), color="series1", width=2.4)
        lines(c, (x + 1.86, y + 0.02), "glycogen,|pyruvate")


@figure(
    "m2-15-switch",
    size=(5.27, 2.76),
    alt=(
        "Two columns for the liver cell. Left, glucagon: a phosphate disc sits on each of four enzymes. Phosphorylase is on,"
        " synthase is off, pyruvate kinase is off, and the enzyme with two ends removes the signal. An arrow leads from glycogen"
        " and from small molecules to glucose, which leaves the cell. Right, insulin: the four enzymes have no phosphate."
        " Phosphorylase is off, synthase is on, pyruvate kinase is on, and the enzyme with two ends makes the signal. An arrow"
        " leads from glucose to glycogen and to pyruvate."
    ))
def switch(c):
    inch(c)
    column(c, 0, "glucagon")
    column(c, 2.68, "insulin")
