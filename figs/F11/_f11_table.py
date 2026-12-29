"""The people at the table: the figures that all chapters of F11 share. Chapter 1 draws them first.

Each function takes the canvas, the middle x of the place, the height y of the floor and a scale s. With s = 1 a grown
person who sits is 1.95 units tall, the seat is at 0.62 and a table top is at TABLE = 1.0. The figures are plain: clothes
and hands, no face and no portrait. People wear series1, animals are series2, plants series3 (LABELS of the volume).
"""

import math

from bhb.figlib import tint


def hx(h):
    """A colour RRGGBB in the form that the drawing program takes as a fill."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


TABLE = 1.0                # height of the table top for s = 1
SKIN = {"a": hx("EBCDB0"), "b": hx("8A5A3C"), "c": hx("C6905F"), "d": hx("5E3B28"), "e": hx("DDB08A")}
HAIR = {"black": hx("2B2622"), "grey": hx("B4B8BF"), "brown": hx("5A3E2B")}


def _oval(x, y, rx, ry, a0=0.0, a1=360.0, n=48):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def chair(c, x, y, s=1.0, back=1.42):
    """A plain chair from the front: two posts, two rails, a seat and two front legs."""
    kw = dict(color="ink", width=0.8, closed=True, fill=hx("F3EFE8"))
    for d in (-1, 1):
        c.path([(x + d * 0.25 * s, y), (x + d * 0.30 * s, y), (x + d * 0.30 * s, y + back * s),
                (x + d * 0.25 * s, y + back * s)], **kw)
    for h in (back - 0.16, back - 0.42):
        c.path([(x - 0.27 * s, y + h * s), (x + 0.27 * s, y + h * s), (x + 0.27 * s, y + (h + 0.11) * s),
                (x - 0.27 * s, y + (h + 0.11) * s)], **kw)
    c.path([(x - 0.33 * s, y + 0.56 * s), (x + 0.33 * s, y + 0.56 * s), (x + 0.29 * s, y + 0.66 * s),
            (x - 0.29 * s, y + 0.66 * s)], **kw)


def wheels(c, x, y, s=1.0):
    """The two wheels, the back and the push handles of a wheelchair from the front."""
    c.path([(x - 0.27 * s, y + 0.55 * s), (x + 0.27 * s, y + 0.55 * s), (x + 0.27 * s, y + 1.28 * s),
            (x - 0.27 * s, y + 1.28 * s)], closed=True, color="ink", width=0.8, fill=hx("DDE1E7"))
    for d in (-1, 1):
        c.path(_oval(x + d * 0.37 * s, y + 0.37 * s, 0.055 * s, 0.37 * s), closed=True, color="ink", width=1.1,
               fill="white")
        c.path(_oval(x + d * 0.37 * s, y + 0.37 * s, 0.02 * s, 0.28 * s), closed=True, color="muted", width=0.5)
        c.path([(x + d * 0.27 * s, y + 1.28 * s), (x + d * 0.27 * s, y + 1.36 * s), (x + d * 0.35 * s, y + 1.36 * s)],
               color="ink", width=1.4)


def person(c, x, y, s=1.0, skin="a", hair="black", cut="short", cloth=0.72, seat="chair", legs="muted", hands=True):
    """A person who sits and looks at the reader. cut: short, long, bun, scarf or none. seat: chair, wheels or none."""
    sk, hr, cl = SKIN[skin], HAIR[hair], tint("series1", cloth)
    if seat == "chair":
        chair(c, x, y, s)
    elif seat == "wheels":
        wheels(c, x, y, s)
    for d in (-1, 1):                                          # lower legs and shoes
        c.path([(x + d * 0.05 * s, y + 0.07 * s), (x + d * 0.17 * s, y + 0.07 * s), (x + d * 0.19 * s, y + 0.62 * s),
                (x + d * 0.03 * s, y + 0.62 * s)], closed=True, color="ink", width=0.7, fill=tint(legs, 0.3))
        c.path(_oval(x + d * 0.115 * s, y + 0.045 * s, 0.085 * s, 0.05 * s), closed=True, color="ink", width=0.7,
               fill=hx("3A3F46"))
    c.rounded_rect(x - 0.22 * s, y + 0.55 * s, x + 0.22 * s, y + 0.76 * s, 0.07 * s, color="ink", width=0.7,
                   fill=tint(legs, 0.3))
    if cut == "long":                                          # hair behind the shoulders
        c.rounded_rect(x - 0.2 * s, y + 1.32 * s, x + 0.2 * s, y + 1.86 * s, 0.17 * s, color="ink", width=0.7, fill=hr)
    c.path([(x - 0.07 * s, y + 1.38 * s), (x + 0.07 * s, y + 1.38 * s), (x + 0.07 * s, y + 1.58 * s),
            (x - 0.07 * s, y + 1.58 * s)], closed=True, color="ink", width=0.7, fill=sk)
    c.path([(x - 0.2 * s, y + 0.68 * s), (x + 0.2 * s, y + 0.68 * s), (x + 0.22 * s, y + 1.1 * s),
            (x + 0.27 * s, y + 1.36 * s), (x + 0.17 * s, y + 1.45 * s), (x + 0.07 * s, y + 1.47 * s),
            (x, y + 1.4 * s), (x - 0.07 * s, y + 1.47 * s), (x - 0.17 * s, y + 1.45 * s), (x - 0.27 * s, y + 1.36 * s),
            (x - 0.22 * s, y + 1.1 * s)], closed=True, color="ink", width=0.8, fill=cl)
    c.circle((x, y + 1.7 * s), 0.165 * s, color="ink", width=0.8, fill=sk)
    head = y + 1.7 * s
    if cut in ("short", "long", "bun"):
        cap = _oval(x, head, 0.172 * s, 0.18 * s, 8, 172)
        c.path(cap + [(x - 0.09 * s, head + 0.07 * s), (x + 0.05 * s, head + 0.095 * s)], closed=True, color="ink",
               width=0.7, fill=hr)
    if cut == "bun":
        c.circle((x, head + 0.225 * s), 0.075 * s, color="ink", width=0.7, fill=hr)
    if cut == "scarf":
        c.path(_oval(x, head, 0.18 * s, 0.19 * s, 5, 175) + [(x - 0.1 * s, head + 0.06 * s),
               (x + 0.1 * s, head + 0.06 * s)], closed=True, color="ink", width=0.7, fill=tint("series1", 0.35))
        c.path([(x + 0.16 * s, head + 0.04 * s), (x + 0.27 * s, head - 0.08 * s), (x + 0.2 * s, head - 0.13 * s)],
               closed=True, color="ink", width=0.7, fill=tint("series1", 0.35))
    if hands:
        arms(c, x, y, s, skin, cloth)


def arms(c, x, y, s=1.0, skin="a", cloth=0.72):
    """Two sleeves and two hands that lie on the table. Draw them again after the table, with the same values."""
    sk, cl = SKIN[skin], tint("series1", cloth)
    for d in (-1, 1):
        c.path([(x + d * 0.27 * s, y + 1.36 * s), (x + d * 0.35 * s, y + 1.12 * s), (x + d * 0.17 * s, y + 1.05 * s),
                (x + d * 0.14 * s, y + 1.14 * s), (x + d * 0.24 * s, y + 1.17 * s), (x + d * 0.2 * s, y + 1.3 * s)],
               closed=True, color="ink", width=0.8, fill=cl)
        c.path(_oval(x + d * 0.105 * s, y + 1.085 * s, 0.065 * s, 0.045 * s), closed=True, color="ink", width=0.7,
               fill=sk)


# ------------------------------------------------------------------------------------------ the five places
PATIENT = dict(skin="b", cut="scarf", cloth=0.82)
FARMER = dict(skin="c", hair="grey", cut="none", cloth=0.55)
SCIENTIST = dict(skin="e", hair="black", cut="bun", cloth=0.92)


def patient(c, x, y, s=1.0, seat="chair", hands=True):
    """A patient: a headscarf, a plain gown and a band round one wrist."""
    person(c, x, y, s, seat=seat, hands=hands, **PATIENT)
    if hands:
        band(c, x, y, s)


def band(c, x, y, s=1.0):
    c.path([(x + 0.165 * s, y + 1.05 * s), (x + 0.195 * s, y + 1.06 * s), (x + 0.175 * s, y + 1.15 * s),
            (x + 0.145 * s, y + 1.14 * s)], closed=True, color="ink", width=0.7, fill="white")


def farmer(c, x, y, s=1.0, seat="chair", hands=True):
    """A farmer: grey hair under a wide straw hat, a work shirt with two pockets."""
    person(c, x, y, s, seat=seat, hands=hands, **FARMER)
    head = y + 1.7 * s
    for d in (-1, 1):
        c.path(_oval(x + d * 0.15 * s, head + 0.02 * s, 0.03 * s, 0.06 * s), closed=True, color="ink", width=0.5,
               fill=HAIR["grey"])
        c.path([(x + d * 0.05 * s, y + 1.28 * s), (x + d * 0.15 * s, y + 1.28 * s), (x + d * 0.15 * s, y + 1.2 * s),
                (x + d * 0.05 * s, y + 1.2 * s)], closed=True, color="ink", width=0.5)
    c.path(_oval(x, head + 0.075 * s, 0.34 * s, 0.06 * s), closed=True, color="ink", width=0.8, fill=hx("EADFBF"))
    c.path([(x - 0.16 * s, head + 0.09 * s), (x - 0.11 * s, head + 0.24 * s), (x + 0.11 * s, head + 0.24 * s),
            (x + 0.16 * s, head + 0.09 * s)], closed=True, color="ink", width=0.8, fill=hx("EADFBF"))


def scientist(c, x, y, s=1.0, seat="wheels", hands=True):
    """A scientist in a wheelchair: a white coat with a collar and a pen in the pocket."""
    person(c, x, y, s, seat=seat, hands=hands, **SCIENTIST)
    for d in (-1, 1):
        c.path([(x, y + 1.18 * s), (x + d * 0.07 * s, y + 1.47 * s), (x + d * 0.14 * s, y + 1.36 * s)], color="ink",
               width=0.6)
    c.segment((x, y + 0.8 * s), (x, y + 1.18 * s), color="ink", width=0.5)
    c.segment((x + 0.15 * s, y + 1.2 * s), (x + 0.15 * s, y + 1.3 * s), color="series1", width=1.4)


def child(c, x, y, s=1.0, seat="chair", hands=True):
    """A child: the same figure, smaller, with short brown hair. The floor stays at y."""
    person(c, x, y, 0.76 * s, skin="a", hair="brown", cut="short", cloth=0.5, seat=seat, hands=hands)


def empty_chair(c, x, y, s=1.0):
    """The chair with nobody on it. The last page of the volume comes back to it."""
    chair(c, x, y, s)


def mouse(c, x, y, s=1.0, face=1):
    """A mouse from the side that stands on the height y. face = 1 looks right, -1 left."""
    f, fur = face * s, tint("series2", 0.6)
    c.spline([(x - 0.2 * f, y + 0.05 * s), (x - 0.36 * f, y + 0.03 * s), (x - 0.42 * f, y + 0.12 * s),
              (x - 0.36 * f, y + 0.2 * s)], color="series2", width=1.3)
    c.path(_oval(x + 0.13 * f, y + 0.27 * s, 0.06 * s, 0.065 * s), closed=True, color="ink", width=0.7, fill=fur)
    c.spline([(x - 0.21 * f, y + 0.04 * s), (x - 0.22 * f, y + 0.15 * s), (x - 0.08 * f, y + 0.25 * s),
              (x + 0.08 * f, y + 0.24 * s), (x + 0.2 * f, y + 0.21 * s), (x + 0.31 * f, y + 0.12 * s),
              (x + 0.24 * f, y + 0.07 * s), (x + 0.1 * f, y + 0.03 * s), (x - 0.08 * f, y + 0.02 * s)], closed=True,
             color="ink", width=0.8, fill=fur)
    c.path(_oval(x + 0.09 * f, y + 0.26 * s, 0.065 * s, 0.075 * s), closed=True, color="ink", width=0.7,
           fill=tint("series2", 0.75))
    c.circle((x + 0.2 * f, y + 0.165 * s), 0.013 * s, color="ink", width=0.5, fill="ink")
    for px in (-0.12, 0.1, 0.16):
        c.path(_oval(x + px * f, y + 0.02 * s, 0.045 * s, 0.02 * s), closed=True, color="ink", width=0.6,
               fill=tint("series2", 0.75))
    for dy in (0.05, 0.0, -0.05):
        c.segment((x + 0.28 * f, y + 0.12 * s), (x + 0.4 * f, y + (0.12 + dy) * s), color="muted", width=0.4)


LOOKS = [dict(skin="d", hair="black", cut="short", cloth=0.6), dict(skin="a", hair="grey", cut="bun", cloth=0.8),
         dict(skin="c", hair="black", cut="long", cloth=0.45), dict(skin="e", hair="brown", cut="short", cloth=0.88),
         dict(skin="b", hair="black", cut="scarf", cloth=0.7), dict(skin="a", hair="brown", cut="long", cloth=0.65),
         dict(skin="d", hair="grey", cut="short", cloth=0.85)]


def table(c, x0, x1, y, s=1.0):
    """A long table from x0 to x1 with its floor at y: a top seen a little from above, an edge and two legs."""
    for x in (x0 + 0.12 * s, x1 - 0.22 * s):
        c.path([(x, y - 0.06 * s), (x + 0.1 * s, y - 0.06 * s), (x + 0.1 * s, y + 0.9 * s), (x, y + 0.9 * s)],
               closed=True, color="ink", width=0.9, fill=hx("E3D8C6"))
    c.path([(x0, y + TABLE * s), (x1, y + TABLE * s), (x1 - 0.1 * s, y + 1.2 * s), (x0 + 0.1 * s, y + 1.2 * s)],
           closed=True, color="ink", width=0.9, fill=hx("F3ECDF"))
    c.path([(x0, y + 0.9 * s), (x1, y + 0.9 * s), (x1, y + TABLE * s), (x0, y + TABLE * s)], closed=True, color="ink",
           width=0.9, fill=hx("E3D8C6"))


def committee(c, n, x0, x1, y, s=1.0):
    """n people of different ages and skins behind one table from x0 to x1; the third one uses a wheelchair."""
    xs = [x0 + (x1 - x0) * (k + 0.5) / n for k in range(n)]
    for k, x in enumerate(xs):
        person(c, x, y, s, seat="wheels" if k == 2 else "chair", hands=False, **LOOKS[k % len(LOOKS)])
    table(c, x0, x1, y, s)
    for k, x in enumerate(xs):
        look = LOOKS[k % len(LOOKS)]
        arms(c, x, y, s, look["skin"], look["cloth"])
    return xs


def sheet(c, x, y, s=1.0, lines=3):
    """A page that lies on the table, with grey lines for its words."""
    c.path([(x - 0.17 * s, y), (x + 0.15 * s, y), (x + 0.19 * s, y + 0.15 * s), (x - 0.11 * s, y + 0.15 * s)],
           closed=True, color="ink", width=0.7, fill="white")
    for k in range(lines):
        h = 0.035 + 0.04 * k
        c.segment((x + (-0.12 + 0.4 * h) * s, y + h * s), (x + (0.1 + 0.27 * h) * s, y + h * s), color="muted", width=0.5)
