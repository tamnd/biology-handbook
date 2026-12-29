"""G2, Chapter 8, fig:g2-08-synthetase. The enzyme for glutamine with its tRNA and ATP, from the entry 1GTR, and the two
steps of the loading."""

import numpy as np
from _g2_08 import AMINO, CODE, POL, RNA, head, inch, lead, rows, say, tint, trna  # noqa: F401
from bhb.figlib import figure

K = 0.0325  # inches for one angstrom


def unit(v):
    return v / np.linalg.norm(v)


def fine(pts, m=5):
    p = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.arange(m) / m:
            a, b, c, d = p[i - 1 : i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.array([*out, p[-2]])


def runs(ids):
    out = [[ids[0]]]
    for a, b in zip(ids, ids[1:], strict=False):
        if b - a > 1:
            out.append([])
        out[-1].append(b)
    return [r for r in out if len(r) > 3]


def phosphate(c, x, y, letters="P"):
    c.circle((x, y), 0.075, fill=tint("#D9A441", 0.45), color="ink", width=0.5)
    c.text((x, y), "P", size="scriptsize")


def adenosine(c, x, y):
    c.rounded_rect(x - 0.11, y - 0.1, x + 0.11, y + 0.1, 0.03, fill=tint("series1", 0.5), color="ink", width=0.5)
    c.text((x, y), "A", size="scriptsize")


def amino(c, x, y):
    c.circle((x, y), 0.085, fill=tint(AMINO, 0.35), color=AMINO, width=0.7)


def linked(c, x, y, n, bead=False):
    """An amino acid (or none), n phosphates and the adenosine in one row; the row begins at x."""
    xs = [x + 0.17 * k for k in range(n + 1 + bead)]
    c.segment((xs[0], y), (xs[-1], y), color="ink", width=1.0)
    for k, u in enumerate(xs):
        if bead and k == 0:
            amino(c, u, y)
        elif k == len(xs) - 1:
            adenosine(c, u + 0.02, y)
        else:
            phosphate(c, u, y)


@figure(
    "g2-08-synthetase",
    size=(5.35, 3.55),
    alt=(
        "Left: a large pale protein, drawn as the path of its chain, lies along the inner side of an L-shaped tRNA from the "
        "tip with the amino acid end to the anticodon. A small ATP lies beside the bent 3 prime end. The anticodon CUG at "
        "the lower end is held by the far end of the protein, 4.3 nanometres away from the ATP. Right: the two steps. An "
        "amino acid and ATP give an amino acid on AMP, and pyrophosphate leaves. Then the amino acid goes to the end of the "
        "tRNA, and AMP leaves."
    ))
def synthetase(c):
    inch(c)
    enzyme, rna, atp = {}, {}, {}
    for r in rows("trna-and-ribosome", "glutamine.csv"):
        p = np.array([float(r[k]) for k in "xyz"])
        if r["part"] == "enzyme":
            enzyme[int(r["number"])] = p
        elif r["part"] == "trna":
            rna.setdefault(int(r["number"]), {})[r["atom"]] = p
        else:
            atp[r["atom"]] = p
    way = {n: a.get("P", a.get("C4'")) for n, a in rna.items()}
    a = np.mean(list(atp.values()), axis=0)
    b = rna[35]["C1'"]
    everyone = np.array(list(way.values()) + list(enzyme.values()))
    mid = everyone.mean(axis=0)
    trunk = np.array(list(way.values()))
    body = np.array(list(enzyme.values()))
    ey = unit(a - b)
    ex = trunk.mean(axis=0) - body.mean(axis=0)
    ex = unit(ex - (ex @ ey) * ey)
    rot = np.array([ex, ey, np.cross(ex, ey)])
    q = (everyone - mid) @ rot[:2].T * K
    o = np.array([1.5, 1.72]) - (q.max(axis=0) + q.min(axis=0)) / 2

    def put(p):
        return (np.atleast_2d(p) - mid) @ rot[:2].T * K + o

    def near(p):
        return float((np.atleast_2d(p) - mid).mean(axis=0) @ rot[2])

    parts = []
    for run in runs(sorted(enzyme)):
        pts = np.array([enzyme[n] for n in run])
        pts[1:-1] = (pts[:-2] + 2 * pts[1:-1] + pts[2:]) / 4
        p = fine(pts)
        for k in range(0, len(p) - 1, 10):
            parts.append((near(p[k : k + 11]), "chain", put(p[k : k + 12])))
    ids = sorted(way)
    p = fine(np.array([way[n] for n in ids]))
    for k, n in enumerate(ids):
        seg = p[k * 5 : k * 5 + 7]
        if len(seg) > 1:
            parts.append((near(seg) + 1, "hot" if n in (34, 35, 36) else "rna", put(seg)))
    parts.append((near(a) + 30, "atp", put(np.array([atp[k] for k in ("PG", "PB", "PA", "C5'", "C1'", "C4") if k in atp]))))
    for i, j in [(k, 73 - k) for k in range(2, 8)] + [(k, 35 - k) for k in range(10, 14)] + [(k, 70 - k) for k in range(27, 32)] + [(k, 114 - k) for k in range(49, 54)]:
        if i in way and j in way:
            line = np.array([way[i], way[j]])
            line = np.array([line[0] + 0.2 * (line[1] - line[0]), line[0] + 0.8 * (line[1] - line[0])])
            parts.append((near(line), "rung", put(line)))
    zs = [z for z, kind, _ in parts if kind == "chain"]
    lo, hi = min(zs), max(zs)
    for z, kind, pts in sorted(parts, key=lambda t: t[0]):
        if kind == "chain":
            c.path(pts, color="white", width=3.4)
            c.path(pts, color=tint(POL, 0.75 - 0.35 * (z - lo) / (hi - lo)), width=1.8)
        elif kind == "rung":
            c.path(pts, color=tint(RNA, 0.45), width=1.4)
        elif kind == "atp":
            c.path(pts, color="white", width=5.0)
            c.path(pts, color="ink", width=2.8)
        else:
            c.path(pts, color="white", width=5.4)
            c.path(pts, color=AMINO if kind == "hot" else RNA, width=3.6)
    u, w = put(a)[0], put(b)[0]
    say(c, 0.56, 1.68, "enzyme", pos="left", gap=0)
    say(c, 0.5, u[1] + 0.02, "ATP", pos="left", gap=0)
    c.path([(0.54, u[1] + 0.02), (0.86, u[1] + 0.05)], color="white", width=2.4)
    lead(c, (0.54, u[1] + 0.02), (0.86, u[1] + 0.05))
    say(c, 2.42, 2.62, "tRNA")
    say(c, 1.5, 0.26, "anticodon", pos="right", gap=0)
    lead(c, (1.46, 0.28), (1.24, 0.62))
    s = 2.86
    c.path([(s, u[1]), (s, w[1])], color="ink", width=0.7)
    for v in (u[1], w[1]):
        c.segment((s - 0.06, v), (s + 0.06, v), color="ink", width=0.7)
    c.text((s + 0.05, (u[1] + w[1]) / 2), r"\strut 4.3~nm", pos="right", gap=0)
    # the steps
    x = 3.62
    say(c, x + 0.2, 3.3, "amino acid")
    say(c, x + 1.0, 3.3, "ATP")
    amino(c, x + 0.2, 3.05)
    c.text((x + 0.42, 3.05), "$+$")
    linked(c, x + 0.68, 3.05, 3)
    head(c, x + 0.5, 2.68, "1", pos="left", gap=0)
    c.arrow((x + 0.7, 2.88), (x + 0.7, 2.44), color="ink", width=1.2)
    c.spline([(x + 0.7, 2.76), (x + 0.86, 2.64), (x + 1.1, 2.62)], color="muted", width=1.0, arrow="->")
    c.segment((x + 1.24, 2.62), (x + 1.41, 2.62), color="ink", width=1.0)
    phosphate(c, x + 1.24, 2.62)
    phosphate(c, x + 1.41, 2.62)
    linked(c, x + 0.53, 2.26, 1, bead=True)
    head(c, x + 0.5, 1.8, "2", pos="left", gap=0)
    c.arrow((x + 0.7, 2.08), (x + 0.7, 1.5), color="ink", width=1.2)
    c.spline([(x + 0.7, 1.92), (x + 0.86, 1.8), (x + 1.1, 1.78)], color="muted", width=1.0, arrow="->")
    linked(c, x + 1.24, 1.78, 1)
    say(c, x + 1.33, 1.53, "AMP")
    q2 = trna(c, x + 0.5, 0.38, 1.0, 1, 0.26, width=7)
    c.segment(q2, q2 + (0.08, 0), color=RNA, width=1.2)
    amino(c, q2[0] + 0.14, q2[1])
    say(c, x + 0.66, 0.62, "tRNA", pos="right", gap=0)
