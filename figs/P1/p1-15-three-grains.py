"""P1, Chapter 15, fig:p1-15-three-grains (02-rice-wheat-and-maize-side-by-side.md). Three grains cut lengthwise on
one scale: the dots are endosperm, the hatched part the germ, the dark line the bran. Rice still wears its husk."""

import numpy as np

from _p1_15 import head, say, w, WALL, GREEN, STRAW, GREY
from bhb.figlib import tint
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55
MM = 0.142                       # drawing units for one millimetre
CY = 1.42

ALT = ("Three grains cut lengthwise, each with a skin, a large pale store of small dots, and a germ at the lower end. "
       "(a) Rice: a slim oval, 6 millimetres long, inside a husk of two pointed scales, the germ at the lower left "
       "corner. (b) Wheat: a short plump oval, 6 millimetres long, a tuft of hairs at the top, the germ at the lower "
       "end. (c) Maize: a wedge 11 millimetres long, broad at the top and narrow at the base, a large germ reaching "
       "half way up. A scale bar shows 2 millimetres.")


def endosperm(c, cx, cy, hw, hh, seed, keep):
    rs = sh.rng("P1", "grain" + seed)
    for _ in range(40):
        a = rs.uniform(0, 2 * np.pi)
        r = 0.88 * np.sqrt(rs.uniform(0, 1))
        px = cx + r * hw * np.cos(a)
        py = cy + r * hh * np.sin(a)
        if keep(px, py):
            c.circle((px, py), 0.010, fill=tint(WALL, 0.15), color=None)


def hatched_germ(c, cx, cy, rx, ry):
    t = np.linspace(0, 2 * np.pi, 48)
    c.polygon(np.column_stack([cx + rx * np.cos(t), cy + ry * np.sin(t)]),
              fill=tint("wall", 0.74), color="ink", width=0.8)

    yv = cy - ry + 0.025
    while yv < cy + ry:
        dx = rx * np.sqrt(max(0.0, 1.0 - ((yv - cy) / ry) ** 2))
        if dx > 0.006:
            c.segment((cx - dx, yv), (cx + dx, yv), color=tint("ink", 0.38), width=0.5)
        yv += 0.034


def rice(c, cx):
    hw, hh = 1.1 * MM, 3.0 * MM
    # husk: two pointed scales, a little open at the top
    for s in (-1, 1):
        husk = sh.spline([(cx + s * 0.02, CY - hh - 0.6 * MM), (cx + s * 1.9 * MM, CY - 0.2 * MM),
                          (cx + s * 1.5 * MM, CY + hh - 0.2 * MM), (cx + s * 0.4 * MM, CY + hh + 1.1 * MM)], 10)
        c.spline(husk, color=tint("wall", 0.42), width=1.5, cap="round")
    body = sh.blob(hw, hh, rough=0, n=60) + np.array([cx, CY])
    c.polygon(body, fill=tint(WALL, 0.62), color=GREY, width=0.5)
    c.spline(np.vstack([body, body[:1]]), color="ink", width=1.4)
    endosperm(c, cx, CY, hw, hh, "r", lambda x, y: not (x < cx - 0.1 * MM and y < CY - hh * 0.4))
    hatched_germ(c, cx - 0.22 * MM, CY - hh + 1.25 * MM, 0.42 * MM, 0.8 * MM)


def wheat(c, cx):
    hw, hh = 1.7 * MM, 3.0 * MM
    t = np.linspace(0, 2 * np.pi, 80)
    # a plump ovoid, a little narrower at the top (the brush end), round at the germ end
    taper = 1.0 - 0.16 * np.sin(t)
    body = np.column_stack([cx + hw * np.cos(t) * taper, CY + hh * np.sin(t)])
    c.polygon(body, fill=tint(WALL, 0.62), color=GREY, width=0.5)
    c.spline(np.vstack([body, body[:1]]), color="ink", width=1.4)
    endosperm(c, cx, CY, hw, hh, "w", lambda x, y: y > CY - hh + 1.7 * MM)
    # germ at the lower end, kept inside the outline
    hatched_germ(c, cx, CY - hh + 1.3 * MM, 0.7 * MM, 0.65 * MM)
    # a tuft of hairs at the top
    for dx in np.linspace(-0.8, 0.8, 7):
        c.segment((cx + dx * MM, CY + hh - 0.2 * MM), (cx + dx * 1.3 * MM, CY + hh + 0.9 * MM),
                  color="ink", width=0.35)


def maize(c, cx):
    hw, hh = 2.1 * MM, 5.5 * MM
    # a wedge, broad at the top, narrow at the base
    outline = sh.spline([(cx - 0.6 * MM, CY - hh + 0.4 * MM), (cx + 0.6 * MM, CY - hh + 0.4 * MM),
                         (cx + hw, CY + hh * 0.55), (cx + hw * 0.7, CY + hh),
                         (cx - hw * 0.7, CY + hh), (cx - hw, CY + hh * 0.55)], 12, closed=True)
    c.polygon(outline, fill=tint(WALL, 0.62), color=GREY, width=0.5)
    c.spline(np.vstack([outline, outline[:1]]), color="ink", width=1.4)
    endosperm(c, cx, CY + hh * 0.34, hw * 0.78, hh * 0.52, "m",
              lambda x, y: y > CY - hh * 0.12)
    # a large germ down the centre, reaching toward the narrow base
    hatched_germ(c, cx, CY - hh * 0.42, 0.78 * MM, hh * 0.36)


@figure("p1-15-three-grains", size=(W, H), aspect="equal", alt=ALT)
def three_grains(c):
    c.view(0, W, 0, H)
    rice(c, 1.15)
    wheat(c, 2.45)
    maize(c, 3.95)

    head(c, 1.15, H - 0.14, "(a)")
    head(c, 2.45, H - 0.14, "(b)")
    head(c, 3.95, H - 0.14, "(c)")

    # a two millimetre scale bar
    xb = 4.65
    yb = 0.45
    c.segment((xb, yb), (xb + 2 * MM, yb), color="ink", width=1.6)
    for xx in (xb, xb + 2 * MM):
        c.segment((xx, yb - 0.05), (xx, yb + 0.05), color="ink", width=1.6)
    say(c, xb + MM, yb - 0.17, "2 mm")
