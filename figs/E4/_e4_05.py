"""Shared helpers for the figures of E4, chapter 5, Cells with a nucleus. The drawings are our own and are made from the
sizes and the descriptions in the papers that each figure program names. Nothing is traced.

Each drawing is made in inches: the window of the canvas has the size of the picture. One colour keeps one meaning:
    series1   a wall of a hollow bag, an acritarch
    series2   a thread or a sheet of the Yanshan rocks of north China
    series5   the red alga Bangiomorpha
    plastid   a green alga, a blue-green guest
    series4   a fossil fat
    muted     old rock, a restored line, a disputed find
"""

import math

import numpy as np

from bhb.figlib import tint

CODE = "E4"
BAG, THREAD, RED, GREEN, FAT = "series1", "series2", "series5", "plastid", "series4"


def w(frac):
    """The width in inches of a figure that takes this share of the text block."""
    return round(frac * 5.35 - 0.06, 2)


def bar(c, x, y, length, text, side="below"):
    """A scale bar from (x, y) to the right, with its text in the middle."""
    c.segment((x, y), (x + length, y), color="ink", width=1.6)
    c.text((x + length / 2, y + (-0.12 if side == "below" else 0.12)), text, pos="center")


def spiny(c, x, y, r, n=30, long=0.12, wide=0.024, color=BAG, net=0.0, width=0.8):
    """A round bag with n hollow spines that flare at the tip. net is the side of the plates in the middle, 0 for none."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        o = np.array([x, y])
        half = math.pi / n
        pts += [o + r * np.array([math.cos(a - 0.55 * half), math.sin(a - 0.55 * half)]),
                o + u * (r + 0.25 * long) - v * wide * 0.55, o + u * (r + 0.75 * long) - v * wide * 0.55,
                o + u * (r + long) - v * wide * 1.15, o + u * (r + long) + v * wide * 1.15,
                o + u * (r + 0.75 * long) + v * wide * 0.55, o + u * (r + 0.25 * long) + v * wide * 0.55,
                o + r * np.array([math.cos(a + 0.55 * half), math.sin(a + 0.55 * half)])]
    c.polygon([tuple(p) for p in pts], fill=tint(color, 0.72), color=color, width=width)
    if net:
        s = net
        for i in range(-12, 13):
            for j in range(-12, 13):
                cx, cy = x + s * math.sqrt(3) * (i + 0.5 * (j % 2)), y + 1.5 * s * j
                if math.hypot(cx - x, cy - y) < 0.70 * r:
                    c.polygon([(cx + s * math.sin(math.pi / 3 * k), cy + s * math.cos(math.pi / 3 * k)) for k in range(6)],
                              fill=None, color=color, width=0.45)


def uneven(c, x, y, k, color=BAG, width=0.8):
    """A bag of the kind of Tappania: not quite round, with seven outgrowths at uneven places, one of them forked.
    k is the length in inches of 100 micrometres. The outgrowths are 25 to 60 micrometres long."""
    o = np.array([x, y])
    arms = [(20, 0.42, 0.050), (62, 0.28, 0.045), (88, 0.55, 0.050), (150, 0.33, 0.045), (205, 0.46, 0.050), (262, 0.25, 0.045),
            (318, 0.52, 0.050)]

    def rim(deg):
        t = math.radians(deg)
        return k * (0.47 + 0.035 * math.cos(2 * t + 0.6) + 0.02 * math.sin(3 * t))

    for deg, long, wide in arms:
        t = math.radians(deg)
        u, v = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        r0, n, h = rim(deg) - 0.04 * k, long * k, wide * k
        bend = 0.05 * k * (1 if int(deg) % 4 else -1)
        a, tip = o + u * r0, o + u * (r0 + n) + v * bend
        if deg == 88:
            m = o + u * (r0 + 0.55 * n)
            for s in (-1, 1):
                e = o + u * (r0 + n) + v * s * 0.16 * k
                c.polygon([tuple(m - v * h * 0.7), tuple(e - v * h * 0.5), tuple(e + v * h * 0.5), tuple(m + v * h * 0.7)],
                          fill=tint(color, 0.72), color=color, width=width)
            tip = m
        c.polygon([tuple(a - v * h * 1.5), tuple(tip - v * h * 0.7), tuple(tip + u * h * 0.6), tuple(tip + v * h * 0.7),
                   tuple(a + v * h * 1.5)], fill=tint(color, 0.72), color=color, width=width)
    c.spline([tuple(o + rim(d) * np.array([math.cos(math.radians(d)), math.sin(math.radians(d))])) for d in range(0, 360, 20)],
             color=color, width=width, closed=True, fill=tint(color, 0.72))


def coin(c, p, u, half, tall, color, k=0.55, splits=0, width=0.6):
    """One flat cell of a thread, seen from the side. u is the direction of the thread. splits: walls along the thread."""
    v = np.array([-u[1], u[0]])
    t, b = tall / 2, half
    pts = [p - u * t * 0.5 - v * b, p - u * t * 0.96 - v * b * 0.8, p - u * t * 0.96 + v * b * 0.8, p - u * t * 0.5 + v * b,
           p + u * t * 0.5 + v * b, p + u * t * 0.96 + v * b * 0.8, p + u * t * 0.96 - v * b * 0.8, p + u * t * 0.5 - v * b]
    c.polygon([tuple(q) for q in pts], fill=tint(color, k), color=color, width=width)
    for i in range(splits):
        s = math.sin(math.radians(-90 + 180 * (i + 1) / (splits + 1))) * b
        c.segment(tuple(p - u * t * 0.9 + v * s), tuple(p + u * t * 0.9 + v * s), color=color, width=width * 0.8)


def red_thread(c, x, y, height, half, tall=0.062, wide_from=None, wide_half=None, lean=0.0, foot=True, width=0.6):
    """A thread of Bangiomorpha that stands at (x, y): a foot, a row of flat cells, and from the share wide_from of its
    height a wider part whose cells are divided lengthwise."""
    if foot:
        f = half * 1.75
        for dx, dy, rx, ry in ((-0.62, 0.35, 0.55, 0.42), (0.62, 0.35, 0.55, 0.42), (0.0, 0.30, 0.50, 0.46), (-0.32, 1.0, 0.45, 0.40),
                               (0.32, 1.0, 0.45, 0.40)):
            c.spline([(x + f * (dx + rx * math.cos(a)), y + f * (dy + ry * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 9)[:-1]],
                     color=RED, width=width, closed=True, fill=tint(RED, 0.40))
        base = y + f * 1.35
    else:
        base = y
    n = int((height - (base - y)) / tall)
    for i in range(n):
        s = (i + 0.5) / n
        h, sp = half, 0
        if wide_from is not None and s > wide_from:
            q = min(1.0, (s - wide_from) / 0.12)
            h, sp = half + (wide_half - half) * q, (1 if q < 0.5 else 3)
        if i == n - 1:
            h *= 0.85
        p = np.array([x + lean * s * s, base + tall * (i + 0.5)])
        d = np.array([2 * lean * s / (n * tall), 1.0])
        coin(c, p, d / np.hypot(*d), h, tall * 0.97, RED, splits=sp, width=width)


def cut(c, x, y, r, n, color=RED, new=(), width=0.8):
    """A cut across a thread, with n equal wedges. new holds the angles in degrees of the walls that are drawn as new."""
    c.circle((x, y), r, color=color, width=width, fill=tint(color, 0.62))
    if n == 1:
        return
    for k in range(n):
        a = 90 + 360 * k / n
        t = math.radians(a)
        fresh = any(abs((a - b) % 360) < 1 for b in new)
        c.segment((x, y), (x + r * math.cos(t), y + r * math.sin(t)), color="ink" if fresh else color, width=1.7 if fresh else width)


def green_tuft(c, x, y, h, width=1.6):
    """A branched green alga in outline, a few millimetres high."""
    def limb(x0, y0, ang, n, depth):
        a = math.radians(ang)
        x1, y1 = x0 + n * math.sin(a), y0 + n * math.cos(a)
        c.segment((x0, y0), (x1, y1), color=GREEN, width=width * (0.8 ** depth))
        if depth < 3:
            limb(x1, y1, ang * 0.6 - 24, n * 0.68, depth + 1)
            limb(x1, y1, ang * 0.6 + 24, n * 0.68, depth + 1)
    limb(x, y, 0, h * 0.40, 0)


def barrels(c, x, y, half, lengths, color=THREAD, spore=None, vertical=False, width=0.8):
    """A row of barrel-shaped cells that starts at (x, y), broken at both ends."""
    p = 0.0

    def at(a, b):
        return (x + b, y + a) if vertical else (x + a, y + b)

    for i, n in enumerate(lengths):
        h = half * (1 + 0.05 * math.sin(1.7 * i + 0.4))
        pts = [at(p, -h * 0.86), at(p + n * 0.25, -h), at(p + n * 0.75, -h), at(p + n, -h * 0.86),
               at(p + n, h * 0.86), at(p + n * 0.75, h), at(p + n * 0.25, h), at(p, h * 0.86)]
        if i == 0:
            pts = pts[:-1] + [at(p + n * 0.35, h * 0.80), at(p + n * 0.10, h * 0.25), at(p + n * 0.42, -h * 0.20), at(p + n * 0.15, -h * 0.70)]
            pts = pts[1:]
        if i == len(lengths) - 1:
            pts = pts[:3] + [at(p + n * 0.62, -h * 0.55), at(p + n * 0.92, -h * 0.05), at(p + n * 0.58, h * 0.45)] + pts[5:]
        c.polygon(pts, fill=tint(color, 0.60), color=color, width=width)
        if spore == i:
            c.circle(at(p + n / 2, 0), half * 0.25, color=color, width=width, fill=tint(color, 0.05))
        p += n


def steroid(c, x, y, s, sterol, color="ink", hot="series5", width=1.1):
    """The frame of cholesterol (sterol=True) or of the sterane that is left of it. x, y is the middle of ring A."""
    r3 = math.sqrt(3) / 2 * s
    hexa = [(math.radians(30 + 60 * k)) for k in range(6)]

    def ring(cx, cy):
        return [(cx + s * math.cos(a), cy + s * math.sin(a)) for a in hexa]

    A, B, C = ring(x, y), ring(x + 2 * r3, y), ring(x + 3 * r3, y + 1.5 * s)
    for R in (A, B, C):
        c.path(R, color=color, width=width, closed=True)
    ed = x + 4 * r3
    cd, rd = (ed + 0.688 * s, y + 1.5 * s), 0.851 * s
    D = [(cd[0] + rd * math.cos(math.radians(a)), cd[1] + rd * math.sin(math.radians(a))) for a in (144, 72, 0, 288, 216)]
    c.path(D, color=color, width=width)
    c10, c13, c17 = A[0], C[0], D[1]
    c.segment(c10, (c10[0], c10[1] + s * 0.85), color=color, width=width)
    c.segment(c13, (c13[0] - 0.05 * s, c13[1] + s * 0.85), color=color, width=width)
    p = [(c17[0] + 0.30 * s, c17[1] + 0.92 * s)]
    c.segment(c17, p[0], color=color, width=width)
    c.segment(p[0], (p[0][0] - 0.80 * s, p[0][1] + 0.45 * s), color=color, width=width)
    for k, dy in enumerate((0.5, -0.5, 0.5, -0.5)):
        p.append((p[-1][0] + r3, p[-1][1] + dy * s))
    c.path(p, color=color, width=width)
    e = p[-1]
    c.segment(e, (e[0] + r3, e[1] + 0.5 * s), color=color, width=width)
    c.segment(e, (e[0], e[1] - s), color=color, width=width)
    if sterol:
        o = A[3]
        q = (o[0] - r3, o[1] - 0.5 * s)
        c.segment(o, q, color=hot, width=width * 1.4)
        c.text((q[0] - 0.02, q[1]), r"\textbf{OH}", pos="left", color=hot)
        a, b = A[5], B[4]
        n = np.array([-(b[1] - a[1]), b[0] - a[0]])
        n = n / np.hypot(*n) * 0.17 * s
        c.segment(a, b, color=hot, width=width * 1.4)
        d = (np.array(b) - np.array(a)) * 0.14
        c.segment(tuple(np.array(a) + n + d), tuple(np.array(b) + n - d), color=hot, width=width * 1.4)
