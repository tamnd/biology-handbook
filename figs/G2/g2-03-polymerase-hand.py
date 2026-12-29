"""G2, Chapter 3, fig:g2-03-polymerase-hand. A DNA polymerase closed on its template, primer and triphosphate, drawn from
the coordinates of the entry 3KTQ (Li, Korolev and Waksman 1998)."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, POL, inch, lead, rows, say, tint
from bhb.figlib import figure

S = 0.056  # inches for one angstrom


def unit(v):
    return v / np.linalg.norm(v)


def smooth(pts, passes=2):
    p = np.array(pts, float)
    for _ in range(passes):
        p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
    return p


def fine(pts, m=5):
    p = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.arange(m) / m:
            a, b, c, d = p[i - 1 : i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.array([*out, p[-2]])


@figure(
    "g2-03-polymerase-hand",
    size=(5.3, 3.5),
    alt=(
        "The chain of a DNA polymerase as a tangled line with the shape of a half-closed right hand. Between the thumb "
        "on one side and the fingers on the other lies a short double helix. The end of the primer strand and the "
        "triphosphate, in the accent colour, meet at the palm, where two magnesium ions sit."
    ))
def polymerase_hand(c):
    inch(c)
    atoms = {}
    for r in rows("polymerase-hand", "atoms.csv"):
        atoms.setdefault(r["part"], {}).setdefault(int(r["number"]), {}).setdefault(r["atom"], []).append(np.array([float(r[k]) for k in "xyz"]))
    ca = {n: a["CA"][0] for n, a in atoms["polymerase"].items()}
    thumb = np.mean([ca[n] for n in range(460, 545)], axis=0)
    fingers = np.mean([ca[n] for n in range(636, 700)], axis=0)
    asp = np.mean([ca[610], ca[785]], axis=0)
    dct = {k: v[0] for k, v in next(iter(atoms["triphosphate"].values())).items()}
    rise = dct["C1'"] - asp
    ex = unit(fingers - thumb)
    ey = unit(rise - rise @ ex * ex)
    rot = np.array([ex, ey, np.cross(ex, ey)])
    q = np.radians(-14)
    rot = np.array([[1, 0, 0], [0, np.cos(q), -np.sin(q)], [0, np.sin(q), np.cos(q)]]) @ rot
    mid = np.mean(list(ca.values()), axis=0)
    at = np.array([2.6, 1.7])

    def put(p):
        return at + S * (np.atleast_2d(p) - mid) @ rot[:2].T

    def deep(p):
        return (np.atleast_2d(p) - mid) @ rot[2]

    parts = []
    ids = sorted(ca)
    runs, run = [], [ids[0]]
    for a, b in zip(ids, ids[1:], strict=False):
        if b - a > 1:
            runs.append(run)
            run = []
        run.append(b)
    runs.append(run)
    for run in runs:
        if len(run) < 4:
            continue
        p = fine(smooth([ca[n] for n in run]))
        z = deep(p)
        for k in range(0, len(p) - 1, 10):
            parts.append((z[k : k + 11].mean(), "far" if run[k // 5] < 424 else "chain", put(p[k : k + 12])))
    for part, col in (("template", OLD), ("primer", NEW)):
        ns = sorted(atoms[part])
        p = fine(np.array([atoms[part][n]["C3'"][0] for n in ns]))
        z = deep(p)
        for k in range(0, len(p) - 1, 5):
            parts.append((z[k : k + 6].mean() + 2, col, put(p[k : k + 7])))
        for n in ns:
            a = atoms[part][n]
            foot = a.get("N9", a.get("N1"))[0]
            line = np.array([a["C1'"][0], foot + 3.7 * unit(foot - a["C1'"][0])])
            parts.append((deep(line).mean(), col + "-base", put(line)))
    zs = [p[0] for p in parts if p[1] in ("chain", "far")]
    lo, hi = min(zs), max(zs)
    for z, kind, p in sorted(parts, key=lambda t: t[0]):
        if kind in ("chain", "far"):
            k = 0.72 - 0.45 * (z - lo) / (hi - lo)
            k = max(k, 0.7) if kind == "far" else k
            c.path(p, color="white", width=4.0)
            c.path(p, color=tint(POL, k), width=2.2)
        elif kind.endswith("-base"):
            col = kind[:-5]
            c.path(p, color=tint(col, 0.25), width=1.6)
        else:
            c.path(p, color="white", width=5.2)
            c.path(p, color=kind, width=3.4)
    order = ["PG", "O3B", "PB", "O3A", "PA", "O5'", "C5'", "C4'", "C1'", "N1", "C4"]
    p = put(np.array([dct[k] for k in order]))
    c.path(p, color="white", width=5.0)
    c.path(p, color="ink", width=2.6)
    for k in ("PG", "PB", "PA"):
        c.circle(put(dct[k])[0], 0.055, fill="ink", color="white", width=0.5)
    for a in atoms["magnesium"].values():
        for xyz in a.values():
            for m in xyz:
                c.circle(put(m)[0], 0.05, fill="#0D9488", color="white", width=0.6)
    sugar = dct["C1'"]
    for x, y, words, pos, spot in (
        (0.62, 3.2, "thumb", "left", (1.3, 3.2)),
        (4.45, 2.75, "fingers", "right", (3.95, 2.72)),
        (4.45, 1.05, "palm", "right", (3.62, 1.05)),
        (0.62, 2.45, "template", "left", put(atoms["template"][216]["C3'"][0])[0]),
        (0.62, 1.55, "primer", "left", put(atoms["primer"][101]["C3'"][0])[0]),
        (4.45, 2.1, "triphosphate", "right", put(sugar)[0]),
        (4.45, 1.6, "Mg$^{2+}$", "right", put(atoms["magnesium"][min(atoms["magnesium"])]["MG"][0])[0]),
    ):
        say(c, x, y, words, pos=pos, gap=0)
        s = 0.06 if pos == "right" else -0.06
        c.path([(x - s, y), spot], color="white", width=2.4)
        lead(c, (x - s, y), spot)
