"""Helpers shared by the figures of F12, Chapter 14, "Vaccines and medicines". One unit of a drawing is one inch on the page."""

import numpy as np

from bhb.figlib import tint as mix
from bhb.figlib.bio import shape as sh


def tint(colour, k):
    """A colour with the share k of white. A hex colour gives a hex colour."""
    if not colour.startswith("#"):
        return mix(colour, k)
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


GREY = tint("ink", 0.42)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s=1.0, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def box(x0, y0, x1, y1):
    return np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)


def pawn(c, x, y, s, fill="white", color="ink", width=0.8, cross=False, ring=False):
    """A small person, s tall, with the feet at (x, y)."""
    q = put(x, y, s)
    if ring:
        c.circle((x, y + 0.48 * s), 0.66 * s, color="accent" if ring == "red" else "muted", width=1.1, fill="white")
    c.polygon(q(closed((-0.24, 0.0), (0.24, 0.0), (0.27, 0.14), (0.24, 0.42), (0.11, 0.60), (-0.11, 0.60), (-0.24, 0.42), (-0.27, 0.14))), fill=fill, color=color, width=width)
    c.circle((x, y + 0.78 * s), 0.19 * s, fill=fill, color=color, width=width)
    if cross:
        for d in (-1, 1):
            c.path(q([(-0.42 * d, 0.02), (0.42 * d, 0.98)]), color="accent", width=1.4)


def spike(r, half, h, deg):
    """The three corners of a triangle that stands on a circle of radius r."""
    a = np.radians(deg)
    d, t = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    b = np.sqrt(r * r - half * half)
    return np.array([d * b - t * half, d * (r + h), d * b + t * half])


def germ(c, x, y, r, fill=FAINT, color="ink", spikes=8, turn=0.0, width=1.0):
    """A round germ with triangles on its outside."""
    for i in range(spikes):
        c.polygon(spike(r * 0.98, 0.17 * r, 0.32 * r, turn + 360 * i / spikes) + [x, y], fill="accent" if color == "accent" else GREY, color=color, width=0.7)
    c.circle((x, y), r, fill=fill, color=color, width=width)


def cell(c, x, y, r, notch="tri", deg=0.0, fill="white", h=0.0, half=0.0, width=1.1):
    """A defence cell with one notch at the angle deg. The notch is a triangle, a square or a half circle."""
    half, h = half or 0.24 * r, h or 0.42 * r
    gap = np.degrees(np.arcsin(half / r))
    a = np.radians(np.linspace(deg + gap, deg + 360 - gap, 70))
    d, t = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))]), np.array([-np.sin(np.radians(deg)), np.cos(np.radians(deg))])
    b = np.sqrt(r * r - half * half)
    if notch == "tri":
        cut = [d * (b - h)]
    elif notch == "square":
        cut = [d * (b - h * 0.8) - t * half, d * (b - h * 0.8) + t * half]
    else:
        cut = [d * (b - half * np.sin(v)) - t * half * np.cos(v) for v in np.linspace(0.05, np.pi - 0.05, 14)]
    c.polygon(np.vstack([np.stack([r * np.cos(a), r * np.sin(a)], axis=1), cut]) + [x, y], fill=fill, color="ink", width=width)
    c.circle(tuple(np.array([x, y]) - d * r * 0.30), 0.36 * r, fill=PALE if fill == "white" else RED, color=None)


def antibody(c, x, y, s, deg, color="ink", width=1.6):
    """A small Y. Its open end looks to the angle deg, and (x, y) is the middle between the two tips."""
    a = np.radians(deg)
    d, t = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    p = np.array([x, y])
    fork = p - d * s * 0.45
    for k in (-1, 1):
        c.path([fork, p + t * s * 0.30 * k], color=color, width=width)
    c.path([fork, p - d * s], color=color, width=width)


def vial(c, x, y, s, words="", fill=FAINT):
    """A small bottle for a needle, s tall, with its foot at (x, y)."""
    q = put(x, y, s)
    c.polygon(q([(-0.24, 0), (0.24, 0), (0.24, 0.62), (0.13, 0.74), (0.13, 0.82), (-0.13, 0.82), (-0.13, 0.74), (-0.24, 0.62)]), fill="white", color="ink", width=1.1)
    c.polygon(q(box(-0.22, 0.02, 0.22, 0.50)), fill=fill, color=None)
    c.polygon(q(box(-0.17, 0.82, 0.17, 1.0)), fill=GREY, color="ink", width=0.9)
    if words:
        c.polygon(q(box(-0.24, 0.10, 0.24, 0.46)), fill="white", color="ink", width=0.7)
        say(c, x, y + 0.28 * s, words)


def coin(c, x, y, r):
    c.circle((x + 0.10 * r, y - 0.10 * r), r, fill=GREY, color=None)
    c.circle((x, y), r, fill=SHADE, color="ink", width=1.1)
    c.circle((x, y), 0.78 * r, color="ink", width=0.6)
    c.path([(x - 0.18 * r, y + 0.28 * r), (x + 0.04 * r, y + 0.45 * r), (x + 0.04 * r, y - 0.45 * r)], color="ink", width=1.4)


def pram(c, x, y, s, fill=SHADE):
    """A pram, s wide, with the ground under the wheels at y."""
    q = put(x, y, s)
    for u in (-0.24, 0.24):
        c.circle(tuple(q([(u, 0.12)])[0]), 0.12 * s, fill="white", color="ink", width=1.0)
        c.circle(tuple(q([(u, 0.12)])[0]), 0.025 * s, fill="ink", color=None)
    c.path(q([(-0.24, 0.12), (0.10, 0.34), (-0.10, 0.34), (0.24, 0.12)]), color="ink", width=1.0)
    a = np.radians(np.linspace(180, 360, 30))
    c.polygon(q(np.stack([0.42 * np.cos(a), 0.56 + 0.26 * np.sin(a)], axis=1)), fill=fill, color="ink", width=1.0)
    c.circle(tuple(q([(0.10, 0.62)])[0]), 0.10 * s, fill="white", color="ink", width=0.8)
    a = np.radians(np.linspace(90, 180, 20))
    c.polygon(q(np.vstack([[(0.0, 0.56)], np.stack([0.42 * np.cos(a), 0.56 + 0.42 * np.sin(a)], axis=1)])), fill=RED, color="ink", width=1.0)
    line(c, *q([(0.41, 0.57), (0.50, 0.68), (0.60, 0.74)]), width=1.6)


def around(c, x, y, a, b, s, pram_wide, lift):
    """Eleven people in an oval ring round a pram. The back row is drawn first."""
    spots = [(-0.72, 0.62), (0.0, 1.0), (0.72, 0.62), (-0.36, 0.92), (0.36, 0.92), (-1.0, 0.0), (1.0, 0.0), (-0.72, -0.80), (0.72, -0.80), (-0.36, -1.0), (0.36, -1.0)]
    for u, v in spots[:7]:
        pawn(c, x + a * u, y + b * v - s / 2, s, fill=PALE)
    pram(c, x, y + lift, pram_wide)
    for u, v in spots[7:]:
        pawn(c, x + a * u, y + b * v - s / 2, s, fill=PALE)


def card(c, q, stamps=((0, 0), (0, 1), (0, 2), (1, 0), (1, 1)), rows=3):
    """The card with stamps: a page 0.62 wide and 0.84 tall, with its lower left corner at the origin."""
    c.polygon(q(box(0, 0, 0.62, 0.84)), fill=tint("#E8C34A", 0.55), color="ink", width=1.0)
    c.path(q([(0.08, 0.74), (0.54, 0.74)]), color="ink", width=1.6)
    for i in range(rows + 1):
        c.path(q([(0.06, 0.62 - 0.17 * i), (0.56, 0.62 - 0.17 * i)]), color="ink", width=0.5)
    for i, k in stamps:
        c.circle(tuple(q([(0.145 + 0.165 * k, 0.535 - 0.17 * i)])[0]), 0.055, color="accent", width=1.0, fill=SHADE)
        c.path(q([(0.11 + 0.165 * k, 0.525 - 0.17 * i), (0.18 + 0.165 * k, 0.545 - 0.17 * i)]), color="accent", width=0.8)


def strip(c, q, cols=5, gone=(0, 1, 5), k=1.0):
    """A strip of tablets: two rows. It is 0.2 a column wide and 0.42 tall."""
    c.polygon(q(box(0, 0, 0.2 * cols + 0.04, 0.42)), fill=PALE, color="ink", width=0.9 * k)
    for i in range(2 * cols):
        x, y = q([(0.12 + 0.2 * (i % cols), 0.31 - 0.20 * (i // cols))])[0]
        u = np.hypot(*(q([(1, 0)])[0] - q([(0, 0)])[0]))
        if i in gone:
            c.circle((x, y), 0.068 * u, fill=GREY, color="ink", width=0.7 * k)
            c.path([(x - 0.04 * u, y - 0.03 * u), (x, y + 0.02 * u), (x + 0.04 * u, y - 0.01 * u)], color="white", width=0.8 * k)
        else:
            c.circle((x, y), 0.068 * u, fill="white", color="ink", width=0.8 * k)


def leaflet(c, q, lines=9, k=1.0, wide=0.62, tall=0.95):
    """A leaflet with folds and lines of text, its lower left corner at the origin."""
    c.polygon(q(box(0, 0, wide, tall)), fill="white", color="ink", width=1.0 * k)
    rs = sh.rng("leaflet", lines)
    for i in range(lines):
        y = tall - 0.10 - (tall - 0.18) * i / (lines - 1)
        c.path(q([(0.07, y), (wide - 0.07 - 0.14 * rs.rand(), y)]), color="muted", width=0.9 * k)


def lens(c, x, y, r):
    c.path([(x + 0.72 * r, y - 0.72 * r), (x + 1.75 * r, y - 1.75 * r)], color="ink", width=3.4)
    c.circle((x, y), r, fill="white", color="ink", width=1.6)


# The body from the front, 1.44 tall from the thighs to the crown, with the middle at x = 0.
def _outline():
    trunk = closed((-0.10, 1.00), (0.10, 1.00), (0.29, 0.93), (0.27, 0.70), (0.225, 0.50), (0.25, 0.28), (0.24, 0.16), (0.0, 0.12), (-0.24, 0.16), (-0.25, 0.28), (-0.225, 0.50), (-0.27, 0.70), (-0.29, 0.93))
    parts = [trunk, oval(0, 1.24, 0.145, 0.185), box(-0.07, 0.95, 0.07, 1.15)]
    for d in (-1, 1):
        parts.append(sh.tube(sh.spline([(0.27 * d, 0.90), (0.37 * d, 0.68), (0.42 * d, 0.42), (0.47 * d, 0.20)], 10), 0.105))
        parts.append(oval(0.485 * d, 0.15, 0.055, 0.075))
        parts.append(box(*sorted((0.03 * d, 0.235 * d))[:1], 0.0, *sorted((0.03 * d, 0.235 * d))[1:], 0.26))
    return sh.union(parts, 0.012, blend=2.5)


BODY = _outline()
if isinstance(BODY, tuple):
    BODY = BODY[0]
if isinstance(BODY, list):
    BODY = max(BODY, key=len)

GULLET = [(0.0, 1.13), (0.0, 0.95), (0.01, 0.80), (0.05, 0.72)]
STOMACH = [(0.02, 0.73), (0.08, 0.75), (0.15, 0.76), (0.19, 0.69), (0.17, 0.58), (0.08, 0.52), (-0.02, 0.54), (-0.02, 0.58), (0.06, 0.60), (0.09, 0.66)]
LIVER = [(-0.22, 0.60), (-0.21, 0.71), (-0.10, 0.76), (0.03, 0.74), (0.06, 0.70), (-0.02, 0.64), (-0.12, 0.60), (-0.19, 0.55)]
GUT = [(-0.02, 0.52), (-0.15, 0.48), (-0.10, 0.43), (0.08, 0.46), (0.16, 0.41), (0.04, 0.38), (-0.13, 0.38), (-0.12, 0.31), (0.05, 0.33), (0.15, 0.29), (0.03, 0.25), (-0.09, 0.26)]


def body(c, x, y, s, fill="white", width=1.1):
    q = put(x, y, s)
    c.polygon(q(BODY), fill=fill, color="ink", width=width)
    return q


def organs(c, q, show=("gullet", "stomach", "gut"), on=None, k=1.0):
    """The way of a tablet inside the body. The part `on` is shaded."""
    f = lambda name: SHADE if name == on else "white"  # noqa: E731
    e = lambda name: ("ink", 1.1 * k) if name == on else ("muted", 0.8 * k)  # noqa: E731
    if "gullet" in show:
        col, wd = e("gullet")
        c.polygon(q(sh.tube(sh.spline(GULLET, 8), 0.055)), fill=f("gullet"), color=col, width=wd)
    if "liver" in show:
        col, wd = e("liver")
        c.polygon(q(closed(*LIVER)), fill=RED if on == "liver" else FAINT, color=col, width=wd)
    if "stomach" in show:
        col, wd = e("stomach")
        c.polygon(q(closed(*STOMACH)), fill=f("stomach"), color=col, width=wd)
    if "gut" in show:
        col, wd = e("gut")
        c.polygon(q(sh.tube(sh.spline(GUT, 10), 0.050)), fill=f("gut"), color=col, width=wd)
    if "kidneys" in show:
        col, wd = e("kidneys")
        for d in (-1, 1):
            c.spline([tuple(p) for p in q([(0.12 * d, 0.44), (0.05 * d, 0.36), (0.02 * d, 0.27)])], color="muted", width=1.2 * k)
            c.polygon(q(closed((0.085 * d, 0.57), (0.155 * d, 0.57), (0.195 * d, 0.48), (0.155 * d, 0.39), (0.085 * d, 0.40), (0.105 * d, 0.48))), fill=f("kidneys"), color=col, width=wd)
        c.polygon(q(closed((-0.07, 0.27), (0.07, 0.27), (0.075, 0.20), (0.0, 0.16), (-0.075, 0.20))), fill=f("kidneys"), color=col, width=wd)


def dots(c, pts, r=0.016):
    for p in pts:
        c.circle(tuple(p), r, fill="accent", color=None)


def everywhere(q, n, key="all", apart=0.07):
    """Places all over the body, not too close to each other."""
    rs, out = sh.rng("everywhere", key), []
    while len(out) < n:
        p = np.array([rs.uniform(-0.55, 0.55), rs.uniform(0.03, 1.40)])
        near = sh.resample(BODY, step=0.02, closed=True)
        if sh.inside(BODY, [p])[0] and np.min(np.hypot(*(near - p).T)) > 0.025 and all(np.hypot(*(p - o)) > apart for o in out):
            out.append(p)
    return q(out)
