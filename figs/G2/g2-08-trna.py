"""G2, Chapter 8, fig:g2-08-trna. The tRNA for phenylalanine of yeast as a cloverleaf and from the coordinates of 1EHZ."""

import math

import numpy as np
from _g2_08 import AMINO, CODE, end, inch, lead, rows, say, tint  # noqa: F401
from bhb.figlib import figure

ARM = {"acceptor": "#0D9488", "left": "#2B6CB0", "low": "#B7791F", "right": "#7B4397", "free": "#6B7280"}
SHOW = {"H2U": "D", "PSU": r"$\Psi$", "5MU": "T", "M2G": "G", "2MG": "G", "OMC": "C", "OMG": "G", "YYG": "G", "5MC": "C", "7MG": "G", "1MA": "A"}
PAIRS = [(i, 73 - i) for i in range(1, 8)] + [(i, 35 - i) for i in range(10, 14)] + [(i, 70 - i) for i in range(27, 32)] + [(i, 114 - i) for i in range(49, 54)]
S = 0.147  # from one letter to the next
D = 0.108  # half of the distance between two partners


def arm(n):
    if n <= 7 or n >= 66:
        return "acceptor"
    if 10 <= n <= 25:
        return "left"
    if 27 <= n <= 43:
        return "low"
    if 49 <= n <= 65:
        return "right"
    return "free"


def color(n):
    return AMINO if n in (34, 35, 36) else ARM[arm(n)]


def loop(a, b, k):
    """The places of k letters on a round loop that leaves the pair a, b on the right of the way from a to b."""
    a, b = np.array(a, float), np.array(b, float)
    half = np.linalg.norm(b - a) / 2
    lo, hi = max(half, S / 2) + 1e-6, 5.0
    for _ in range(60):
        r = (lo + hi) / 2
        turn = (k + 1) * 2 * math.asin(S / 2 / r) + 2 * math.asin(half / r)
        lo, hi = (r, hi) if turn > 2 * math.pi else (lo, r)
    d = (b - a) / (2 * half)
    out = np.array([d[1], -d[0]])
    m = (a + b) / 2 + out * math.sqrt(r * r - half * half)
    start = math.atan2(*(a - m)[::-1])
    step = 2 * math.asin(S / 2 / r)
    # go round the far side
    u, w = a - m, b - a
    s = 1 if u[0] * w[1] - u[1] * w[0] < 0 else -1
    return [m + r * np.array([math.cos(start + s * step * j), math.sin(start + s * step * j)]) for j in range(1, k + 1)]


def leaf():
    x, y0 = 1.3, 2.05
    at = {}
    for i in range(1, 8):
        at[i] = (x - D, y0 + (7 - i) * S)
        at[73 - i] = (x + D, y0 + (7 - i) * S)
    for k in range(4):
        at[73 + k] = (x + D + 0.02 * k, y0 + (7 + k) * S)
    yd = y0 - 0.36
    for k in range(4):
        at[10 + k] = (x - 0.37 - k * S, yd + D)
        at[25 - k] = (x - 0.37 - k * S, yd - D)
    at[8] = (x - D - 0.03, y0 - 0.145)
    at[9] = (x - 0.27, yd + D + 0.035)
    yr = y0 - 0.36
    for k in range(5):
        at[49 + k] = (x + 0.4 + k * S, yr - D)
        at[65 - k] = (x + 0.4 + k * S, yr + D)
    yb = y0 - 0.78
    for k in range(5):
        at[27 + k] = (x - D, yb - k * S)
        at[43 - k] = (x + D, yb - k * S)
    at[26] = (x - 0.25, yd - D - 0.1)
    for k, p in enumerate(((0.235, -0.74), (0.375, -0.8), (0.52, -0.79), (0.605, -0.67), (0.46, -0.625))):
        at[44 + k] = (x + p[0], y0 + p[1])
    for a, b, k in ((13, 22, 8), (31, 39, 7), (53, 61, 7)):
        for j, p in enumerate(loop(at[a], at[b], k)):
            at[a + 1 + j] = tuple(p)
    return at


def fine(pts, m=5):
    p = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.arange(m) / m:
            a, b, c, d = p[i - 1 : i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.array([*out, p[-2]])


@figure(
    "g2-08-trna",
    size=(5.35, 3.55),
    alt=(
        "Left: the cloverleaf of the phenylalanine transfer RNA of yeast, 76 letters with 21 base pairs in four stems. The "
        "acceptor stem with the 5 prime and 3 prime ends is at the top, and the anticodon with the letters G, A, A is at "
        "the bottom, coloured. Right: the same molecule from its measured coordinates, a ribbon in the form of an L with "
        "the same colours. The amino acid end is at the top right, the anticodon at the bottom, 7.2 nanometres apart."
    ))
def trna_figure(c):
    inch(c)
    atoms, name = {}, {}
    for r in rows("trna-and-ribosome", "trna-phe.csv"):
        n = int(r["number"])
        name[n] = r["residue"]
        atoms.setdefault(n, {})[r["atom"]] = np.array([float(r[k]) for k in "xyz"])
    at = leaf()
    c.path([at[n] for n in range(1, 77)], color="muted", width=0.7)
    for i, j in PAIRS:
        c.segment(at[i], at[j], color="ink", width=1.3)
    for n in range(1, 77):
        changed = name[n] not in "ACGU"
        hot = n in (34, 35, 36)
        c.circle(at[n], 0.068, n=24, fill=tint(color(n), 0.45 if hot else 0.7), color="ink" if changed else color(n), width=1.1 if changed else 0.4)
        c.text(at[n], SHOW.get(name[n], name[n]), size="scriptsize")
    end(c, (at[1][0] - 0.07, at[1][1]), 5, pos="left")
    end(c, (at[76][0], at[76][1] + 0.06), 3, pos="above", gap=1)
    say(c, at[76][0] + 0.12, at[75][1] + 0.05, "amino acid", pos="right", gap=0)
    say(c, 0.98, at[35][1] - 0.02, "anticodon", pos="left", gap=0)
    # the measured molecule
    p = np.array([atoms[n].get("P", atoms[n]["C4'"]) for n in range(1, 77)])
    sugar = {n: a["C1'"] for n, a in atoms.items()}
    mid = p.mean(axis=0)
    _, _, axes = np.linalg.svd(p - mid)
    q = (np.array(list(sugar.values())) - mid) @ axes[:2].T
    ex, ey = axes[0], axes[1]
    acc, anti = (sugar[76] - mid), (sugar[35] - mid)
    # turn the plane so that the acceptor limb points right and the anticodon limb down
    a = np.array([acc @ ex, acc @ ey])
    b = np.array([anti @ ex, anti @ ey])
    v = a / np.linalg.norm(a) - b / np.linalg.norm(b)
    th = math.pi / 4 - math.atan2(v[1], v[0])
    rot = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    if (rot @ a)[0] < (rot @ b)[0]:
        rot = np.diag([-1, 1]) @ rot
    normal = axes[2] * (1 if np.linalg.det(np.vstack([rot @ axes[:2], axes[2]])) > 0 else -1)
    k = 0.0308
    q = (p - mid) @ axes[:2].T @ rot.T * k
    o = np.array([3.95, 1.75]) - (q.max(axis=0) + q.min(axis=0)) / 2

    def put(x):
        return (np.atleast_2d(x) - mid) @ axes[:2].T @ rot.T * k + o

    def near(x):
        return float((np.atleast_2d(x) - mid).mean(axis=0) @ normal)

    parts = []
    way = fine(p)
    for n in range(1, 77):
        seg = way[(n - 1) * 5 : (n - 1) * 5 + 7]
        if len(seg) > 1:
            parts.append((near(seg) + 1.5, "way", color(n), put(seg)))
    for i, j in PAIRS:
        line = np.array([sugar[i], sugar[j]])
        parts.append((near(line), "rung", color(i), put(line)))
    for n in (34, 35, 36):
        parts.append((near(sugar[n]) + 3, "dot", AMINO, put(sugar[n])[0]))
    for _, kind, col, pts in sorted(parts, key=lambda t: t[0]):
        if kind == "way":
            c.path(pts, color="white", width=5.6)
            c.path(pts, color=col, width=3.8)
        elif kind == "rung":
            c.path(pts, color="white", width=3.0)
            c.path(pts, color=tint(col, 0.35), width=1.7)
        else:
            c.circle(pts, 0.05, fill=col, color="white", width=0.5)
    u, w = put(sugar[76])[0], put(sugar[35])[0]
    c.circle(u, 0.075, fill=tint(AMINO, 0.35), color=AMINO, width=0.8)
    c.path([u, w], color="ink", width=0.8, dash="dashed")
    m = 0.5 * u + 0.5 * w
    c.text(m + (0.1, -0.08), r"\strut 7.2~nm", pos="right", gap=0)
    say(c, u[0] + 0.1, u[1] + 0.2, "amino acid", pos="left", gap=0)
    say(c, w[0] + 0.2, w[1] - 0.05, "anticodon", pos="right", gap=0)
    first = put(p[0])[0]
    c.label(first + (0.0, 0.19), r"5^{\prime}")
