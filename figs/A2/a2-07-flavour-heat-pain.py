"""A2, Chapter 7, fig:a2-07-flavour-heat-pain (06-smell-taste-pain-and-warmth.md). (a) The head from the side with the true outlines of the skin, the tongue and the brain (shared outlines of the volume, BodyParts3D); the ways of the air are added by hand. (b) The ranges of two channels after Earley and co-workers 2022: TRPM8 from about 8 to 28 degrees Celsius, TRPV1 from about 40 degrees upwards."""

import numpy as np

from _a2_07 import NERVE, SKIN, lead, say, w
from _a2_body import Body, outlines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.72
COOL, HOT = tint("water", 0.55), tint("energy", 0.45)


def bent(c, pts, **kw):
    """A smooth line with the head of an arrow at its end."""
    p = sh.spline(np.array(pts, float), 12)
    c.path(p[:-4], **kw)
    c.arrow(tuple(p[-6]), tuple(p[-1]), **kw)


def part(c, b, name, fill):
    """One part in the order of drawing, so that a later shape can cover it."""
    for rings in outlines(name, "side"):
        c.polygon([b.p(*q) for q in rings[0]], fill=fill, color="ink", width=0.7)


def head_cut(c):
    b = Body(c, view="side", at=(1.80, 0.06), s=1 / 101, about=(0, 1466))
    skin = outlines("surface/skin", "side")[0][0]
    k = int(np.argmin(skin[:, 1]))
    skin = np.roll(skin, -k, axis=0)
    edge = [b.p(*q) for q in skin if q[1] > 1466]
    c.polygon(edge, fill=SKIN, color="none", width=0)
    c.path(sh.spline(np.array(edge), 4), color="ink", width=1.3)
    part(c, b, "nerves/brain", NERVE)
    # the room of the nose, the throat and the mouth: air
    nose = [(-117, 1559), (-117, 1572), (-108, 1588), (-98, 1601), (-84, 1606), (-68, 1604), (-52, 1594), (-40, 1578), (-31, 1560), (-26, 1538), (-25, 1510), (-27, 1480), (-28, 1466)]
    back = [(-40, 1466), (-39, 1490), (-34, 1512), (-33, 1530), (-40, 1538), (-46, 1549), (-58, 1558), (-80, 1561), (-100, 1560), (-108, 1557)]
    c.polygon([b.p(*q) for q in [*sh.spline(np.array(nose, float), 6), *sh.spline(np.array(back, float), 6)]], fill="white", color="ink", width=0.8)
    c.polygon([b.p(*q) for q in sh.spline(np.array([(-112, 1543), (-96, 1551), (-74, 1553), (-54, 1550), (-42, 1541), (-33, 1528), (-37, 1520), (-60, 1530), (-88, 1530), (-104, 1538)], float), 6, closed=True)], fill="white", color="none", width=0)
    part(c, b, "throat/tongue", tint("energy", 0.62))
    c.path([b.p(*q) for q in ((-90, 1604), (-82, 1605.5), (-68, 1604), (-60, 1599))], color="accent", width=3.6)
    bent(c, [b.p(*q) for q in ((-158, 1536), (-138, 1548), (-114, 1562), (-98, 1578), (-84, 1597))], color="ink", width=1.6)
    bent(c, [b.p(*q) for q in ((-76, 1549), (-52, 1545), (-36, 1538), (-34, 1553), (-46, 1576), (-65, 1597))], color="accent", width=1.6)
    say(c, 0.04, 2.60, "(a)", pos="right")
    say(c, 0.04, 2.10, "patch", pos="right")
    say(c, 0.04, 1.93, "of smell", pos="right")
    lead(c, (0.56, 1.97), b.p(-88, 1605))
    say(c, 0.04, 0.62, "from", pos="right")
    say(c, 0.04, 0.45, "the front", pos="right")
    say(c, 0.40, 0.16, "tongue")
    lead(c, (0.70, 0.20), b.p(-78, 1520))
    say(c, b.p(8, 0)[0], 0.72, "from")
    say(c, b.p(8, 0)[0], 0.55, "behind")


def warmth(c):
    x0, x1, y = 3.12, 5.12, 0.74
    at = lambda t: x0 + t / 60 * (x1 - x0)
    say(c, 2.98, 2.60, "(b)", pos="right")
    c.rounded_rect(x0 - 0.10, y - 0.07, x1 + 0.08, y + 0.07, 0.07, fill="white", color="ink", width=0.9)
    c.circle((x0 - 0.10, y), 0.115, fill=HOT, color="ink")
    c.polygon([(x0 - 0.06, y - 0.03), (at(22), y - 0.03), (at(22), y + 0.03), (x0 - 0.06, y + 0.03)], fill=HOT, color="none", width=0)
    for t in range(0, 61, 10):
        c.segment((at(t), y - 0.07), (at(t), y - (0.15 if t % 20 == 0 else 0.11)), color="ink", width=0.9)
        if t % 20 == 0:
            say(c, at(t), y - 0.27, str(t))
    say(c, (x0 + x1) / 2, 0.22, "degrees Celsius")
    v = 1.16
    c.rounded_rect(at(8), v - 0.09, at(28), v + 0.09, 0.03, fill=COOL, color="ink", width=0.9)
    c.polygon([(at(40), v - 0.09), (at(56), v - 0.09), (at(61), v), (at(56), v + 0.09), (at(40), v + 0.09)], fill=HOT, color="ink", width=0.9)
    for t in (8, 28, 40):
        c.path([(at(t), v - 0.09), (at(t), y + 0.07)], color="ink", width=0.6, dash="dashed")
    # a twig of mint and a chilli
    x, z = at(18), 1.66
    c.path([(x, z - 0.32), (x + 0.01, z + 0.10)], color="ink", width=1.2)
    for m in (1, -1):
        for h, s in ((-0.10, 1.0), (0.06, 0.8)):
            leaf = np.array([(0, 0), (0.10, 0.10), (0.24, 0.11), (0.36, 0.02), (0.24, -0.05), (0.10, -0.05)]) * s
            c.polygon(sh.spline(leaf * [m, 1] + [x, z + h], 6, closed=True), fill=tint("wall", 0.42), color="ink", width=0.8)
            c.path([(x, z + h), (x + m * 0.28 * s, z + h + 0.03 * s)], color="ink", width=0.5)
    x = at(50)
    pod = np.array([(-0.30, 0.16), (-0.18, 0.21), (-0.02, 0.15), (0.14, 0.02), (0.28, -0.20), (0.33, -0.33), (0.20, -0.25), (0.02, -0.12), (-0.16, -0.01), (-0.29, 0.06)])
    c.polygon(sh.spline(pod + [x, z], 8, closed=True), fill=HOT, color="ink", width=0.9)
    c.spline([(x - 0.29, z + 0.11), (x - 0.38, z + 0.15), (x - 0.42, z + 0.25)], color="ink", width=2.2)
    say(c, at(18), 2.14, "mint")
    say(c, at(50), 2.14, "chilli")


@figure("a2-07-flavour-heat-pain", size=(W, H), aspect="equal",
        alt="Two parts. (a) A head cut through the middle and seen from the side. One arrow leads from outside through the nostril to a small patch at the roof of "
            "the nose. A second arrow leads from the mouth behind the palate up to the same patch. Labels name the patch of smell, the tongue, and the ways from "
            "the front and from behind. (b) A thermometer lying on its side from 0 to 60 degrees Celsius. Above it a bar from 8 to 28 degrees, with a twig of mint, is the "
            "channel that also answers to menthol, and a bar from 40 degrees upwards, with a chilli, is the channel that also answers to capsaicin.")
def flavour(c):
    c.view(0, W, 0, H)
    head_cut(c)
    warmth(c)
