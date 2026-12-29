"""A2, Chapter 2, fig:a2-02-heat-balance. Heat made and heat lost by the reference man at rest and on a bicycle. The width of each arrow is in
proportion to its power: 82 W at rest, 540 W on the bicycle. How the loss is shared is a drawing."""

import numpy as np

from _a2_02 import CODE, GREY, PALE, RED, SHADE, broad, closed, line, oval, person, put, say, sh, trunk_of, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two outlines of a person side by side. Left, at rest on a chair in a cool room: two thin arrows leave the back of the body, one from the skin and one with water vapour. Right, on a bicycle: the arrows"
       " together are about seven times as wide, and most of the heat leaves with the vapour of sweat, as one wide arrow. A dashed inner line marks the warm core with 37 degrees.")
WIDE = 0.36 / 540          # inches for each watt
SPLIT = {82: (60, 22), 540: (105, 435)}


def core(c, q, hip, neck, skull):
    """The warm core of the trunk and of the head."""
    at = trunk_of(hip, neck)
    c.polygon(q(closed(at(-0.02, 0.022), at(0.40, 0.030), at(0.75, 0.042), at(0.92, 0.0), at(0.75, -0.040), at(0.40, -0.030), at(-0.02, -0.026), n=6)), fill=RED, color="accent", width=0.8, dash="dashed")
    c.polygon(q(oval(skull[0] - 0.012, skull[1] + 0.018, 0.046, 0.040, 30)), fill=RED, color="accent", width=0.8, dash="dashed")


def rest_pose():
    return (0.0, 0.29), (-0.015, 0.60), (0.012, 0.715)


def bike_pose():
    return (-0.02, 0.57), (0.20, 0.83), (0.275, 0.925)


def wheel(c, q, x, r=0.185):
    p = q([(x, r)])[0]
    s = np.hypot(*(q([(x + r, r)])[0] - p))
    c.circle(tuple(p), s, fill=None, color="ink", width=2.0)
    for i in range(8):
        a = np.pi * i / 8
        d = np.array([np.cos(a), np.sin(a)]) * s
        c.path([p - d, p + d], color="muted", width=0.4)
    c.circle(tuple(p), 0.025, fill="ink", color=None)


def losses(c, root, power, tops, top, into=0.0):
    """The two arrows that leave the back of the body: the upper one from the skin, the lower one with water vapour."""
    skin, wet = SPLIT[power]
    assert skin + wet == power
    a, b = skin * WIDE, wet * WIDE
    x, y = root
    ys, yw = y + b / 2, y - a / 2
    broad(c, [(x, yw), (tops[1] + 0.45, yw), (tops[1] + 0.12, yw + 0.10), (tops[1], yw + 0.42), (tops[1], top)], b, fill=SHADE)
    broad(c, [(x + into, ys), (tops[0] + 0.22, ys), (tops[0] + 0.05, ys + 0.06), (tops[0], ys + 0.24), (tops[0], top)], a, fill="accent")


@figure("a2-02-heat-balance", size=(w(1), 2.95), panels=2, cols=2, alt=ALT)
def balance(a, b):
    a.view(0, 2.6, 0, 2.62)
    losses(a, (1.45, 1.10), 82, (0.92, 0.45), 1.98)
    q = put(1.45, 0.12, 1.95)
    hip, neck, skull = rest_pose()
    for x0, x1 in ((-0.10, -0.085), (0.16, 0.175)):
        a.polygon(q([(x0, -0.035), (x1, -0.035), (x1, 0.20), (x0, 0.20)]), fill="ink", color="ink", width=0.6)
    a.polygon(q([(-0.12, 0.195), (0.19, 0.195), (0.19, 0.225), (-0.12, 0.225)]), fill=PALE, color="ink", width=0.9)
    a.polygon(q([(-0.115, 0.22), (-0.092, 0.22), (-0.10, 0.52), (-0.123, 0.52)]), fill=PALE, color="ink", width=0.9)
    person(a, q, hip, neck, [(0.05, 0.42), (0.19, 0.36)], [(0.07, 0.42), (0.21, 0.35)], [(0.25, 0.30), (0.245, 0.02)], [(0.27, 0.30), (0.285, 0.02)], skull, shirt="white", legs="white")
    core(a, q, hip, neck, skull)
    a.path([q([(-0.31, -0.035)])[0], q([(0.45, -0.035)])[0]], width=0.8)
    p = q([(skull[0] + 0.03, skull[1] + 0.02)])[0]
    a.path([p, (p[0] + 0.42, p[1] + 0.10)], width=0.6)
    say(a, p[0] + 0.44, p[1] + 0.10, "37 °C", pos="right", gap=0)
    say(a, 0.45, 2.21, "vapour")
    say(a, 0.96, 2.21, "skin")
    say(a, 0.72, 0.86, "82 W")
    a.caption = "at rest"
    b.view(0, 2.6, 0, 2.62)
    losses(b, (1.62, 1.35), 540, (1.02, 0.45), 1.98, 0.12)
    q = put(1.52, 0.06, 1.72)
    hip, neck, skull = bike_pose()
    wheel(b, q, -0.21)
    wheel(b, q, 0.40)
    for pts in ([(-0.21, 0.185), (-0.045, 0.46), (0.31, 0.47), (0.08, 0.17), (-0.21, 0.185)], [(-0.045, 0.52), (0.08, 0.17)], [(0.31, 0.47), (0.40, 0.185)], [(0.31, 0.47), (0.295, 0.575), (0.36, 0.60)]):
        b.path(q(pts), color="ink", width=2.0)
    line(b, *q([(-0.10, 0.525), (-0.04, 0.535), (0.03, 0.52)]), width=3.4)
    b.path(q([(0.08, 0.17), (0.105, 0.085)]), color="ink", width=1.6)
    b.path(q([(0.08, 0.17), (0.055, 0.255)]), color="ink", width=1.6)
    person(b, q, hip, neck, [(0.27, 0.68), (0.36, 0.605)], [(0.28, 0.70), (0.37, 0.61)], [(0.16, 0.40), (0.09, 0.115)], [(0.21, 0.47), (0.045, 0.285)], skull, shirt="white", legs="white", tilt=-12)
    core(b, q, hip, neck, skull)
    say(b, 0.45, 2.42, "vapour")
    say(b, 1.02, 2.42, "skin")
    say(b, 0.92, 1.02, "540 W")
    b.caption = "on a bicycle"
