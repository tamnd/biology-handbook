"""Helpers shared by the figures of E1, Chapter 10, "Why most animals and plants have sex". Each figure is drawn in
centimetres on the page: `sheet` fixes the view, so that a length in the program is a length in print."""

import math

from bhb.figlib import tint

CODE = "E1"
CM = 2.54
GREY = tint("ink", 0.45)
PALE = tint("ink", 0.85)
MUD = tint("ink", 0.78)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the view to a sheet of `width` by `height` centimetres."""
    c.view(0, width, 0, height)


def words(c, x, y, text, pos="center", color="ink", gap=None):
    """Words at the size of the captions of a drawing."""
    kw = {} if gap is None else {"gap": gap}
    c.text((x, y), text, pos=pos, size="footnotesize", color=color, **kw)


def num(c, x, y, text, pos="center", color="ink"):
    """A number at the size of the captions of a drawing."""
    c.text((x, y), str(text), pos=pos, size="footnotesize", color=color, math=False)


def bar(c, x, y0, y1, width, fill=GREY, edge="ink"):
    """An upright bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.7)


def block(c, x0, x1, y0, y1, fill, edge="ink", width=0.6):
    """A filled rectangle."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)


def female(c, x, y, r=0.13, fill="ink"):
    """A female in the count: a filled dot."""
    c.circle((x, y), r, color=fill, width=0.8, fill=fill)


def male(c, x, y, r=0.12):
    """A male in the count: an open square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color="ink", width=1.0)


def oval(x, y, a, b, turn=0.0, n=24):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    out = []
    for k in range(n):
        s = 2 * math.pi * k / n
        p, q = a * math.cos(s), b * math.sin(s)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def bend(p, q, r, n=14):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1]) for t in (k / n for k in range(n + 1))]


def at(x, y, s, turn=0.0, flip=1):
    """A function that moves points of a small drawing to (x, y), at the scale s, turned by `turn` degrees."""
    t = math.radians(turn)

    def move(pts):
        return [(x + s * (flip * a * math.cos(t) - b * math.sin(t)), y + s * (flip * a * math.sin(t) + b * math.cos(t)))
                for a, b in pts]
    return move


# Half of the outline of a lizard seen from above, from the nose to the tip of the tail.
SIDE = [(0.0, 1.0), (0.09, 0.93), (0.135, 0.8), (0.1, 0.68), (0.16, 0.56), (0.19, 0.36), (0.16, 0.12), (0.11, -0.04),
        (0.07, -0.3), (0.04, -0.7)]
SPOTS = [(-0.07, 0.56), (0.07, 0.5), (0.0, 0.42), (-0.1, 0.36), (0.1, 0.3), (0.0, 0.24), (-0.07, 0.14), (0.07, 0.08)]


def sway(b):
    """How far the body of the lizard bends to the side at the height b."""
    return 0.0 if b > 0.0 else 0.32 * (b * b) - 0.02 * b


def lizard(c, x, y, s=1.0, pattern="stripes", turn=0.0, width=0.7):
    """A lizard seen from above, about 2.2s long, with its head up. `pattern` is a set of words: stripes, one (a single
    stripe), two (two outer stripes), front or back (stripes on that half), rear or head (spots on that half), middle
    (a row of spots), spots."""
    move = at(x, y, s, turn)
    for sx in (-1, 1):
        for y0, y1, y2 in ((0.52, 0.62, 0.8), (0.08, 0.02, -0.2)):
            c.polyline(move([(sx * 0.13, y0), (sx * 0.34, y1), (sx * 0.42, y2)]), color="ink", width=1.6 * width)
            for k in (-0.05, 0.0, 0.05):
                c.polyline(move([(sx * 0.42, y2), (sx * 0.42 + k, y2 + (0.08 if y0 > 0.3 else -0.08))]), color="ink",
                           width=0.7 * width)
    right = [(a + sway(b), b) for a, b in SIDE]
    left = [(-a + sway(b), b) for a, b in SIDE[1:]]
    c.spline(move(right + [(sway(-1.2), -1.2)] + left[::-1]), color="ink", width=width, closed=True, fill=PALE)
    kinds = set(pattern.split())
    top, low = 0.62, -0.02
    if "stripes" in kinds or "front" in kinds:
        end = 0.32 if "front" in kinds else low
        for a in (-0.09, 0.0, 0.09):
            c.polyline(move([(a, top), (a * 1.15, 0.36), (a, end)] if end < 0.3 else [(a, top), (a * 1.1, end)]),
                       color="accent", width=1.5 * width)
    if "one" in kinds:
        c.polyline(move([(0.0, top), (0.0, low)]), color="accent", width=1.5 * width)
    if "spots" in kinds or "rear" in kinds:
        for a, b in SPOTS:
            if ("rear" in kinds and b > 0.3) or ("one" in kinds and abs(a) < 0.03):
                continue
            c.circle(move([(a, b)])[0], 0.034 * s, color=None, fill="ink")
    if "two" in kinds:
        for a in (-0.11, 0.11):
            c.polyline(move([(a * 0.9, top), (a * 1.1, 0.36), (a * 0.9, low)]), color="accent", width=1.5 * width)
    if "back" in kinds:
        for a in (-0.09, 0.0, 0.09):
            c.polyline(move([(a * 1.1, 0.28), (a, low)]), color="accent", width=1.5 * width)
    for word, marks in (("middle", [(0.0, 0.52), (0.0, 0.36), (0.0, 0.2), (0.0, 0.06)]),
                        ("head", [(-0.07, 0.56), (0.07, 0.52), (0.0, 0.42), (-0.1, 0.37), (0.1, 0.36)])):
        if word in kinds:
            for p in marks:
                c.circle(move([p])[0], 0.034 * s, color=None, fill="ink")
    for sx in (-1, 1):
        c.circle(move([(sx * 0.075, 0.85)])[0], 0.022 * s, color=None, fill="ink")


def aphid(c, x, y, s=0.4, male=False, width=0.6, fill=PALE):
    """An aphid seen from above with its head up, about 2s long. The male is slim and has wings."""
    move = at(x, y, s)
    for sx in (-1, 1):
        for y0, y1, y2 in ((0.4, 0.62, 0.9), (0.2, 0.15, 0.1), (0.0, -0.3, -0.7)):
            c.polyline(move([(sx * 0.2, y0), (sx * 0.62, y1), (sx * 0.86, y2)]), color="ink", width=width)
        c.polyline(move([(sx * 0.1, 0.75), (sx * 0.3, 1.1), (sx * 0.24, 1.5)]), color="ink", width=width)
        if not male:
            c.polyline(move([(sx * 0.3, -0.45), (sx * 0.42, -0.95)]), color="ink", width=1.6 * width)
    a = 0.27 if male else 0.5
    body = [(0, 0.85), (0.2, 0.7), (0.24, 0.5), (a, 0.05), (a * 0.96, -0.4), (a * 0.5, -0.78), (0, -0.88)]
    c.spline(move(body + [(-p, q) for p, q in body[1:-1]][::-1]), color="ink", width=width, closed=True, fill=fill)
    if male:
        for sx in (-1, 1):
            c.spline(move([(sx * 0.1, 0.4), (sx * 0.5, 0.0), (sx * 0.62, -0.7), (sx * 0.42, -1.1), (sx * 0.2, -0.5)]),
                     color="ink", width=width, closed=True, fill="white")
    for sx in (-1, 1):
        c.circle(move([(sx * 0.12, 0.68)])[0], 0.05 * s, color=None, fill="ink")


def sign(c, x, y, kind="f", r=0.085, color="ink", width=0.9):
    """The sign of a female (a circle with a cross) or of a male (a circle with an arrow), about 4r high."""
    c.circle((x, y), r, color=color, width=width)
    if kind == "f":
        c.segment((x, y - r), (x, y - 3 * r), color=color, width=width)
        c.segment((x - 0.8 * r, y - 2 * r), (x + 0.8 * r, y - 2 * r), color=color, width=width)
    else:
        q = r * math.sqrt(0.5)
        tip = (x + 2.6 * q, y + 2.6 * q)
        c.segment((x + q, y + q), tip, color=color, width=width)
        c.polyline([(tip[0] - 1.1 * r, tip[1]), tip, (tip[0], tip[1] - 1.1 * r)], color=color, width=width)


def snail(c, x, y, s=0.5, facing=1, cysts=False, width=0.7, fill=GREY):
    """A mud snail from the side on the ground at height y, about 2.6s long: a pointed shell with whorls, a foot and
    a head with two feelers. With `cysts` the shell is cut open and full of small round cysts."""
    move = at(x, y, s, flip=facing)
    c.spline(move([(-0.75, 0.0), (0.2, 0.0), (1.0, 0.0), (1.28, 0.1), (1.2, 0.36), (0.8, 0.34), (0.0, 0.3)]),
             color="ink", width=width, closed=True, fill=PALE)
    for a, b in ((1.42, 0.72), (1.18, 0.78)):
        c.polyline(move([(1.12, 0.32), (a, b)]), color="ink", width=width)
    c.circle(move([(1.1, 0.27)])[0], 0.035 * s, color=None, fill="ink")
    whorls = [(-1.22, 1.22, 0.1, 0.12), (-1.02, 1.08, 0.17, 0.2), (-0.74, 0.92, 0.24, 0.31),
              (-0.36, 0.76, 0.34, 0.44), (0.18, 0.62, 0.52, 0.56)]
    shell = "white" if cysts else fill
    for a, b, p, q in whorls:
        c.spline([z for z in move(oval(a, b, p, q, 24))], color="ink", width=width, closed=True, fill=shell)
    if cysts:
        spots = [(-0.02, 0.45), (0.2, 0.34), (0.42, 0.45), (0.1, 0.64), (0.34, 0.68), (-0.1, 0.82), (0.16, 0.9),
                 (0.42, 0.88), (-0.42, 0.62), (-0.36, 0.86), (-0.58, 0.78), (-0.76, 0.98), (-0.72, 0.76)]
        for p in move(spots):
            c.circle(p, 0.08 * s, color=None, fill="accent")


def duck(c, x, y, s=1.0, facing=1, width=0.8):
    """A duck that swims with the water line at height y, about 2.4s long."""
    move = at(x, y, s, flip=facing)
    body = [(-1.25, 0.42), (-0.95, 0.24), (-0.8, -0.05), (-0.2, -0.2), (0.45, -0.12), (0.74, 0.12), (0.72, 0.42),
            (0.66, 0.66), (0.74, 0.9), (0.66, 1.1), (0.44, 1.14), (0.27, 0.98), (0.3, 0.74), (0.22, 0.52), (-0.2, 0.46),
            (-0.7, 0.4)]
    c.spline(move(body), color="ink", width=width, closed=True, fill=PALE)
    c.spline(move([(0.72, 0.98), (0.96, 0.94), (1.06, 0.86), (0.92, 0.82), (0.74, 0.84)]), color="ink", width=width,
             closed=True, fill=GREY)
    c.spline(move([(0.2, 0.36), (-0.2, 0.4), (-0.75, 0.34), (-0.45, 0.12), (0.0, 0.08)]), color="ink", width=width,
             closed=True, fill="white")
    c.circle(move([(0.56, 0.98)])[0], 0.045 * s, color=None, fill="ink")


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words. xgap is how far (points) the name of the x
    axis is under the axis; the name of the y axis starts at the axis and stands above its end."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")
