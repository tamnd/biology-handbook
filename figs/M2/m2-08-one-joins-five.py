"""M2, Chapter 8, fig:m2-08-one-joins-five. The strip of the chapter: one carbon joins five, and the first sugar is made."""

from _m2_08 import carbon, coin, inch, lines, phosphate, square, sugar
from bhb.figlib import BACK, figure, tint

PANELS = 5  # five numbered steps in one drawing
ST = 0.2


@figure(
    "m2-08-one-joins-five",
    size=(5.35, 3.3),
    alt=(
        "Five numbered steps in two rows. 1: a full disc, carbon dioxide, comes to the second carbon of ribulose 1,5-bisphosphate, a"
        " chain of five discs with a phosphate at each end. 2: on the enzyme rubisco the full disc hangs on the second carbon, so"
        " the substance has six carbons. 3: water cuts the chain between the second and the third carbon, and two"
        " 3-phosphoglycerates of three carbons come out, one of them with the full disc at its end. 4: a coin of ATP puts a"
        " phosphate at the end with the full disc, and 1,3-bisphosphoglycerate is made. 5: a square of NADPH brings electrons, a"
        " phosphate leaves, and glyceraldehyde 3-phosphate is made."
    ))
def strip(c):
    inch(c)
    top, low = 0.0, -1.95
    # 1
    c.text((-0.14, top + 0.62), r"\textbf{1}")
    at = sugar(c, 0.02, top, 5, head=True, tail=True, step=ST, number=True, r=0.08)
    carbon(c, (at[1][0], top + 0.42), True, r=0.08)
    c.arrow((at[1][0], top + 0.31), (at[1][0], top + 0.12), color="accent", width=1.4)
    c.label((at[1][0] + 0.1, top + 0.44), r"\mathrm{CO_{2}}", pos="right")
    lines(c, (0.42, top - 0.38), "ribulose|1,5-bisphosphate")
    c.arrow((1.2, top), (1.46, top), width=1.6)
    # 2
    c.text((1.68, top + 0.62), r"\textbf{2}")
    c.rounded_rect(1.56, top - 0.24, 3.1, top + 0.5, 0.2, fill=tint("protein", 0.86), color="protein", width=1.0, layer=BACK)
    at = sugar(c, 1.93, top - 0.03, 5, head=True, tail=True, step=ST, number=True, r=0.08)
    c.segment(at[1], (at[1][0], top + 0.25), width=1.1, layer=2)
    carbon(c, (at[1][0], top + 0.27), True, r=0.08)
    c.text((2.63, top + 0.33), "rubisco", color="protein")
    lines(c, (2.33, top - 0.43), "six carbons,|held on the enzyme")
    c.arrow((3.19, top), (3.47, top), width=1.6)
    c.label((3.33, top + 0.03), r"\mathrm{H_{2}O}", pos="above")
    # 3
    c.text((3.72, top + 0.62), r"\textbf{3}")
    for y, order, hot in ((top + 0.27, 1, (1,)), (top - 0.1, 1, ())):
        sugar(c, 3.92, y, 3, hot=hot, tail=True, step=ST, number=True, r=0.08)
    lines(c, (4.28, top - 0.43), "two|3-phosphoglycerates")
    # the way to the second row
    c.path([(4.92, top - 0.05), (5.05, top - 0.05), (5.05, -1.02), (-0.16, -1.02), (-0.16, low - 0.03), (-0.07, low - 0.03)], width=1.2, color="muted", arrow="->")
    # row two
    sugar(c, 0.06, low, 3, hot=(1,), tail=True, step=ST, number=True, r=0.08)
    lines(c, (0.36, low - 0.35), "3-phospho-|glycerate")
    c.text((1.23, low + 0.52), r"\textbf{4}")
    c.path([(0.92, low), (1.52, low)], arrow="<->", width=1.5)
    coin(c, (1.03, low + 0.22), 3, r=0.085, word=None)
    c.label((1.0, low + 0.33), r"\mathrm{ATP}", pos="above")
    coin(c, (1.42, low + 0.22), 2, r=0.085, word=None)
    c.label((1.47, low + 0.33), r"\mathrm{ADP}", pos="above")
    sugar(c, 1.92, low, 3, hot=(1,), head=True, tail=True, step=ST, number=True, r=0.08)
    lines(c, (2.12, low - 0.35), "1,3-bisphospho-|glycerate")
    c.text((3.05, low + 0.52), r"\textbf{5}")
    c.path([(2.68, low), (3.42, low)], arrow="<->", width=1.5)
    square(c, (2.8, low + 0.21), cut=True, r=0.075, word=None)
    c.label((2.74, low + 0.33), r"\mathrm{NADPH}", pos="above")
    square(c, (3.3, low + 0.21), cut=True, full=False, r=0.075, word=None)
    c.label((3.4, low + 0.33), r"\mathrm{NADP^{+}}", pos="above")
    c.path([(3.05, low - 0.04), (3.05, low - 0.25)], arrow="->", width=1.0)
    phosphate(c, (3.05, low - 0.38))
    sugar(c, 3.72, low, 3, hot=(1,), tail=True, step=ST, number=True, r=0.08)
    lines(c, (4.1, low - 0.35), "glyceraldehyde|3-phosphate")
