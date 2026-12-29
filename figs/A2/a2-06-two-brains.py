"""A2, Chapter 6, fig:a2-06-two-brains (07-what-a-damaged-brain-taught.md). The brain, the cerebellum and the brain stem are the shared outlines of the volume from the left side. The two grooves are drawn by hand. The size of the first area is that of a hen's egg (Broca 1861), the length of the second is 54.5 mm on the left (Annese and others 2014)."""


from _a2_06 import SHADE, hatch, lead, line, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.85
S = 2.28 / 180
SIDE = [(-46, 1590), (-34, 1604), (-14, 1612), (12, 1620), (34, 1632)]
MID = [(8, 1706), (2, 1688), (4, 1666), (-6, 1648), (-10, 1624)]


def brain(c, x, y):
    b = Body(c, view="side", at=(x, y), s=S, about=(-2, 1626))
    b.draw("nerves/brain", fill=TONE["nerve"], width=1.2)
    b.draw("nerves/cerebellum", fill=TONE["plain"], width=0.8)
    for way in (SIDE, MID):
        line(c, *[b.p(*p) for p in way], width=1.0)
    return b


@figure("a2-06-two-brains", size=(W, H), aspect="equal",
        alt="Panel a: a brain from the left side, with the front to the left. The frontal lobe is named. In its lower rear part an egg-shaped hatched area marks the damage of Louis "
            "Leborgne, and a dotted line below the surface shows that it goes on inside. Panel b: the same outline with the temporal lobe named. A hatched area on the inner side of "
            "the temporal lobe marks the parts taken from Henry Molaison, 54 millimetres long on the left and 44 on the right. A bar shows 5 centimetres.")
def two_brains(c):
    c.view(0, W, 0, H)
    a = brain(c, 1.32, 1.50)
    say(c, 0.02, H - 0.12, "(a)~Louis Leborgne", pos="right")
    egg = sh.place(sh.blob(27 * S, 20 * S, rough=0, n=60), a.p(-42, 1634), 12)
    c.polygon(egg, fill=SHADE, color="accent", width=1.6)
    hatch(c, egg, 0.075, color="accent")
    deep = sh.place(sh.blob(40 * S, 25 * S, rough=0, n=60), a.p(-30, 1640), 12)
    c.path(deep, color="accent", width=1.3, dash="dotted", closed=True)
    say(c, 1.03, 2.17, "frontal lobe")
    b = brain(c, 3.96, 1.50)
    say(c, 2.70, H - 0.12, "(b)~Henry Molaison", pos="right")
    area = sh.place(sh.blob(27.25 * S, 7 * S, rough=0, n=60), b.p(-16, 1593), 11)
    c.polygon(area, fill=SHADE, color="accent", width=1.6, dash="dashed")
    hatch(c, area, 0.075, color="accent")
    say(c, 2.72, 0.42, "temporal lobe", pos="right")
    lead(c, (3.30, 0.52), b.p(-28, 1586))
    say(c, 2.72, 0.14, "left 54 mm, right 44 mm", pos="right", color="accent")
    b.bar(42, 1534, 50, "5 cm")
    say(c, 0.10, 0.30, "front", pos="right")
    c.arrow((0.62, 0.50), (0.12, 0.50), color="ink", width=1.4)
