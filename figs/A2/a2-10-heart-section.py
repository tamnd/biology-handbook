"""A2, Chapter 10, fig:a2-10-heart-section (section 2). Where the heart lies, and the heart cut open from the front."""

from _a2_10 import badge, heart, lead, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.40


@figure("a2-10-heart-section", size=(W, H), panels=2, cols=2, ratios=(1.0, 2.75), aspect="equal",
        alt="Panel a: the outline of a trunk from the front with the two lungs and the heart between them, its tip towards the left side of the body. Panel b: the heart cut "
            "open. At the left of the page the right atrium above the right ventricle, with a thin wall. At the right of the page the left atrium above the left "
            "ventricle, with a wall about twice as thick. Numbers 1 to 4 mark the four valves in the order of the text. Arrows show blood in from the body and out to "
            "the lungs, and in from the lungs and out to the body. "
            "The right half is dark red, and the left half is bright red.")
def section(p, c):
    p.view(0, 1.40, 0, 3.10)
    b = Body(p, view="front", at=(0.70, 1.62), s=1.40 / 400, about=(0, 1240))
    for name, tone in (("surface/skin", "skin"), ("chest/lung", "air"), ("chest/heart", "blood")):
        b.draw(name, fill=TONE[tone], width=0.8)
    p.caption = "The place"
    c.view(0, 3.88, 0, 3.10)
    a = heart(c, 0.55, -0.02, 0.90)
    a.arrow((0.73, 2.72), (0.72, 2.34))
    a.arrow((0.66, 0.70), (0.65, 1.06))
    a.arrow((0.66, 1.80), (0.80, 1.62), (0.90, 1.36))
    a.arrow((1.12, 0.94), (1.42, 0.98), (1.40, 1.44))
    a.arrow((1.50, 2.08), (1.72, 2.30), (2.06, 2.47), (2.60, 2.51))
    a.arrow((2.94, 2.11), (2.66, 2.07))
    a.arrow((2.94, 1.79), (2.66, 1.81))
    a.arrow((2.24, 1.92), (2.24, 1.58))
    a.arrow((2.26, 0.98), (2.06, 0.86), (1.90, 1.12))
    a.arrow((1.30, 2.50), (1.42, 2.86), (1.78, 3.02), (2.08, 2.90))
    for k, u, v in ((1, 0.98, 1.00), (2, 1.36, 1.60), (3, 2.26, 1.22), (4, 1.88, 1.38)):
        badge(c, *a([(u, v)])[0], k)
    lead(c, (0.79, 1.64), (1.02, 1.64))
    say(c, 0.80, 1.64, "right atrium", pos="left")
    lead(c, (0.86, 0.46), (1.62, 0.66))
    say(c, 0.87, 0.44, "right ventricle", pos="left")
    say(c, 1.06, 2.68, "from the body")
    say(c, 2.16, 3.02, "to the body")
    say(c, 3.03, 2.25, "to the lungs", pos="right")
    say(c, 3.04, 1.40, "from the lungs", pos="right")
    lead(c, (3.10, 1.06), (2.72, 1.60))
    say(c, 3.08, 1.02, "left atrium", pos="right")
    lead(c, (3.06, 0.60), (2.60, 0.72))
    say(c, 3.04, 0.58, "left ventricle", pos="right")
    c.caption = "The cut"
