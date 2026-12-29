"""G2, Chapter 11, fig:g2-11-fingers-on-dna (section 3). Zif268 on DNA from PDB entry 1AAY (data/G2/zif268-on-dna)."""

import math
from collections import defaultdict

import numpy as np

from _g2_11 import STRAND, inch, paint, rows, say, smooth, tube_items
from bhb.figlib import figure, tint

W, H = 5.29, 3.55
SETS = ("zif268-on-dna",)
TURN = 2
S = 0.0625       # inches for one angstrom
FINGERS = ((103, 132, "series1"), (133, 160, "series2"), (161, 187, "series4"))
HELICES = ((119, 130), (147, 158), (175, 185))
SIDE = {"ARG": (("CA", "CB", "CG", "CD", "NE", "CZ", "NH1"), ("CZ", "NH2")), "HIS": (("CA", "CB", "CG", "ND1", "CE1", "NE2", "CD2", "CG"),)}


def load():
    at, kind = defaultdict(dict), {}
    for r in rows("zif268-on-dna", "atoms.csv"):
        key = (r["chain"], int(r["number"]))
        at[key][r["atom"]] = np.array([float(r[k]) for k in "xyz"])
        kind[key] = r["residue"]
    return at, kind


def frame(at):
    """Origin and turn: page x runs along the axis of the DNA from the 5' end of strand B, z comes to the reader."""
    mids = np.array([(at["B", i]["C1'"] + at["C", 63 - i]["C1'"]) / 2 for i in range(2, 12)])
    o = mids.mean(axis=0)
    ax = np.linalg.svd(mids - o)[2][0]
    ax = ax if ax @ (mids[-1] - mids[0]) > 0 else -ax
    ref = at["A", 147]["CA"] - o
    up = ref - (ref @ ax) * ax
    up /= np.linalg.norm(up)
    t = math.radians(TURN - 90)
    side = np.cross(ax, up)
    y = math.cos(t) * up + math.sin(t) * side
    m = np.array([ax, y, np.cross(ax, y)])
    assert abs(np.linalg.det(m) - 1) < 1e-9
    return o, m


def rod(line, fam, r):
    """The inside of a helix as a pale rod, so that only the turns in front of it are seen."""
    out = []
    for i in range(len(line) - 1):
        a, b = line[i], line[i + 1]
        d = (b - a)[:2]
        n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9) * r

        def draw(c, a=a, b=b, n=n, d=d):
            c.path([a[:2] + n, b[:2] + d + n, b[:2] + d - n, a[:2] - n], closed=True, fill=tint(fam, 0.62), color=None)
        out.append(((a[2] + b[2]) / 2, draw))
    return out


@figure("g2-11-fingers-on-dna", size=(W, H),
        alt="A short double helix lies across the picture, its two strands in two shades of grey-blue. A protein chain winds along it in three parts of three colours. Each part has a thick helix that lies in "
            "the wide groove, and a small black ball, the zinc ion. Thin side chains reach from the helices to the bases. The letters GCG, TGG and GCG stand under the DNA.")
def fingers(c):
    inch(c, W, H)
    at, kind = load()
    o, m = frame(at)
    c0 = np.array([2.72, 1.93, 0.0])

    def page(p):
        return c0 + S * ((np.asarray(p) - o) @ m.T)
    items = []
    for j, ids in enumerate((range(1, 12), range(51, 62))):
        ch = "BC"[j]
        line = [at[ch, ids[0]]["O5'"]] + [at[ch, i]["P"] for i in ids if "P" in at[ch, i]] + [at[ch, ids[-1]]["O3'"]]
        items += tube_items(page(smooth(line)), STRAND[j], 4.6)
    for i in range(1, 12):
        for ch, n in (("B", i), ("C", 50 + i)):
            x = at[ch, n]
            root = x["N9"] if "N9" in x else x["N1"]
            items += tube_items(np.array([page(x["C4'"]), page(x["C1'"]), page(root)]), tint("muted", 0.45), 1.3, 0.4, cut=2)
            for ring in ([("N1", "C2", "N3", "C4", "C5", "C6")] + ([("C4", "C5", "N7", "C8", "N9")] if "N9" in x else [])):
                q = page(np.array([x[a] for a in ring]))

                def draw(c, q=q):
                    c.path(q[:, :2], closed=True, fill=tint("muted", 0.72), color=tint("muted", 0.50), width=0.8)
                items.append((q[:, 2].mean(), draw))
    for k, (a, b, fam) in enumerate(FINGERS):
        ca = page(np.array([at["A", n]["CA"] for n in range(a, min(b + 2, 188))]))
        items += tube_items(smooth(ca, 8), tint(fam, 0.25), 2.2, 0.9)
        h0, h1 = HELICES[k]
        axis = page(np.array([at["A", n]["CA"] for n in range(h0, h1 + 1)]))
        items += tube_items(smooth(axis, 8), fam, 2.8, 0, cut=2)
        core = np.array([axis[i:i + 4].mean(axis=0) for i in range(len(axis) - 3)])
        mid, way = core.mean(axis=0), np.linalg.svd(core - core.mean(axis=0))[2][0]
        t = (axis - mid) @ way
        items += rod(mid + np.linspace(t.min(), t.max(), 30)[:, None] * way, fam, 1.9 * S)
        z = page(at["Z", 201 + k]["ZN"])

        def ball(c, z=z):
            c.circle(z[:2], 0.075, fill="ink", color="white", width=0.8)
        items.append((z[2] + 0.05, ball))
    for (ch, n), x in at.items():
        if ch == "A" and len(x) > 1:
            fam = next(f for a, b, f in FINGERS if a <= n <= b)
            for part in SIDE[kind[ch, n]]:
                items += [(d + 0.02, f) for d, f in tube_items(page(np.array([x[a] for a in part])), fam, 1.7, 0.6, cut=1)]
    paint(c, items)
    for i in range(2, 11):
        px = (page(at["B", i]["C1'"]) + page(at["C", 63 - i]["C1'"]))[0] / 2
        say(c, px, 0.13, kind["B", i])
    lo = [page(at["B", i]["C1'"])[0] for i in range(2, 11)]
    say(c, min(lo) - 0.34, 0.13, "5'")
    say(c, max(lo) + 0.34, 0.13, "3'")
    say(c, 4.05, 3.10, "third finger", color="series4")
    say(c, 0.86, 1.62, "second finger", color="series2")
    say(c, 4.20, 0.95, "first finger", color="series1")