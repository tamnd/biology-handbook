"""M2, Chapter 9, fig:m2-09-cut-and-add. Phosphorylase and glycogen synthase at the same free end of glycogen."""

from _m2_09 import ENZ, HOT, SUGAR, enzyme, hexagon, inch, lines, phosphate, tint
from _m2_map import coin
from bhb.figlib import MARK, figure

HOTTER = tint(HOT, 0.45)
LINE = {"color": SUGAR, "width": 1.5, "arrow": "->"}


def name(c, p, words, w):
    x, y = p
    c.rounded_rect(x - w, y - 0.11, x + w, y + 0.11, 0.05, fill=tint(SUGAR, 0.88), color=SUGAR, width=0.8)
    c.text(p, words)


@figure("m2-09-cut-and-add", size=(5.29, 3.0),
        alt="A chain of hexagons at the top with an orange unit at its free end. Left, phosphorylase takes the unit off"
            " with a phosphate, as glucose 1-phosphate, in exchange with glucose 6-phosphate. From there an arrow goes"
            " right, with a coin of UTP, to UDP-glucose, and glycogen synthase adds the unit to the same end.")
def draw(c):
    inch(c)
    r, y = 0.1, 2.52
    xs = [1.05 + 0.2 * k for k in range(9)]
    for k, x in enumerate(xs):
        hexagon(c, (x, y), r, fill=HOTTER if k == 8 else None)
    c.path([(0.62, y), (0.93, y)], color=SUGAR, width=1.2, dash="dotted")
    lines(c, (0.57, y), "glycogen", pos="left", gap=0)
    lines(c, (xs[-1], y + 0.14), "free end", pos="above", gap=0)
    g1, udp, low = (1.15, 1.12), (4.15, 1.12), (1.15, 0.12)
    # cut
    c.spline([(xs[-1] - 0.05, y - 0.13), (2.35, 2.12), (1.50, 1.90), (1.17, 1.55), (1.15, 1.25)], **LINE)
    enzyme(c, (1.62, 1.90), 0.42, 0.36, layer=MARK)
    lines(c, (1.28, 2.10), "phosphorylase", pos="left", gap=0, color=ENZ)
    phosphate(c, (0.42, 1.62))
    c.spline([(0.53, 1.62), (0.85, 1.60), (1.09, 1.42)], color="muted", width=0.9, arrow="->")
    # pay
    c.path([(g1[0] + 0.62, 1.12), (udp[0] - 0.50, 1.12)], **LINE)
    coin(c, (2.32, 1.50), 3, r=0.085, word="above", name="UTP")
    c.spline([(2.34, 1.40), (2.42, 1.22), (2.62, 1.15)], color="muted", width=0.9)
    c.spline([(2.62, 1.09), (2.82, 1.02), (2.92, 0.84)], color="muted", width=0.9, arrow="->")
    c.segment((2.86, 0.70), (3.05, 0.70), width=1.0)
    phosphate(c, (2.86, 0.70))
    phosphate(c, (3.05, 0.70))
    # add
    c.spline([(4.15, 1.25), (4.13, 1.55), (3.80, 1.90), (3.05, 2.12), (xs[-1] + 0.05, y - 0.13)], **LINE)
    enzyme(c, (3.70, 1.92), 0.42, 0.36, layer=MARK)
    lines(c, (4.02, 2.10), "glycogen synthase", pos="right", gap=0, color=ENZ)
    # the sugar with its handle
    name(c, g1, "glucose 1-phosphate", 0.62)
    name(c, udp, "UDP-glucose", 0.42)
    name(c, low, "glucose 6-phosphate", 0.62)
    c.path([(1.15, 0.99), (1.15, 0.25)], color=SUGAR, width=1.5, arrow="<->")
    x, yy = 3.92, 0.72
    c.segment((x, yy), (x + 0.42, yy), width=1.0)
    hexagon(c, (x, yy), r, fill=HOTTER)
    phosphate(c, (x + 0.21, yy))
    phosphate(c, (x + 0.40, yy))
    c.rounded_rect(x + 0.50, yy - 0.09, x + 0.70, yy + 0.09, 0.03, fill="white", color="ink", width=0.7, layer=MARK)
    c.label((x + 0.60, yy), r"\mathrm{U}", pos="center")
