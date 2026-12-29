"""G2, Chapter 12, fig:g2-12-argonaute. Human Argonaute2 with a guide and a short target, from its coordinates (PDB 4W5O)."""

import csv
from pathlib import Path

import numpy as np
from _g2_12 import inch, lines
from bhb.figlib import BACK, figure, tint

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "argonaute-with-guide" / "extract"
ACTIVE = ("597", "669", "807")  # the three amino acids that hold the metal of the cut
S = 1 / 24.5  # inches for one angstrom


def table(name):
    with (HERE / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def xyz(rows, keys):
    return np.array([[float(r[k]) for k in keys] for r in rows if r[keys[0]]])


@figure(
    "g2-12-argonaute",
    size=(5.29, 3.45),
    alt=(
        "A cloud of pale grey dots, the protein, about 9 nanometres across. An orange thread, the guide, winds through the middle of it, and a "
        "blue thread, the target, winds around one end of the guide, and eight short bars join the two. Three dark dots near the middle "
        "mark the amino acids that make the cut. A bar shows 2 nanometres."
    ))
def argonaute(c):
    inch(c)
    pro, rna = table("protein.csv"), table("rna.csv")
    ca = xyz(pro, "xyz")
    o = ca.mean(axis=0)
    guide = [r for r in rna if r["strand"] == "guide" and r["x"]]
    target = [r for r in rna if r["strand"] == "target" and r["x"]]
    C, B = ("x", "y", "z"), ("bx", "by", "bz")
    g, t = xyz(guide, C), xyz(target, C)
    both = np.concatenate([g[:17], t])
    _, _, vt = np.linalg.svd(both - both.mean(axis=0), full_matrices=False)
    if vt[2] @ np.cross(vt[0], vt[1]) < 0:
        vt[2] = -vt[2]
    vt = np.array([-vt[0], -vt[1], vt[2]])
    mid = np.array([1.75, 1.6])

    def flat(p):
        return mid + ((np.atleast_2d(p) - o) @ vt.T)[:, :2] * S

    for q in flat(ca):
        c.circle(q, 0.03, fill=tint("muted", 0.72), color=None, layer=BACK)
    at = {(r["strand"], int(r["number"])): flat(xyz([r], C))[0] for r in guide + target}
    foot = {(r["strand"], int(r["number"])): flat(xyz([r], B))[0] for r in guide + target}
    for k in range(1, 9):  # target letter k pairs with guide letter 10 - k
        c.segment(at["guide", 10 - k], at["target", k], color="ink", width=1.0)
    for k in (1, *range(10, 18)):
        c.segment(at["guide", k], foot["guide", k], color=tint("rna", 0.3), width=1.6)
    c.spline([at["guide", k] for k in range(1, 18)], color="rna", width=2.6)
    c.spline([at["target", k] for k in range(1, 10)], color="dna", width=2.6)
    for n in ACTIVE:
        r = [x for x in pro if x["number"] == n]
        c.circle(flat(xyz(r, "xyz"))[0], 0.055, fill="ink", color="white", width=0.7)
    for k, dx, dy in ((1, -0.06, -0.2), (17, 0.19, -0.03)):
        q = at["guide", k] + np.array([dx, dy])
        c.circle(q, 0.11, fill="white", color=None)
        c.text(q, str(k))
    c.segment((0.02, 0.05), (0.02 + 20 * S, 0.05), width=1.6)
    c.text((0.02 + 20 * S, 0.05), "2 nm", pos="right", gap=4)
    x = 3.75
    for k, (word, col) in enumerate((("guide", "rna"), ("target", "dna"))):
        y = 2.75 - 0.3 * k
        c.segment((x, y), (x + 0.25, y), color=col, width=2.6)
        c.text((x + 0.32, y), word, pos="right", gap=1)
    y = 2.15
    c.circle((x + 0.125, y), 0.055, fill="ink", color="white")
    lines(c, (x + 0.32, y + 0.08), "holds the metal|for the cut", pos="below right", align="left", gap=1)
    y = 1.6
    for u, v in ((0.03, 0.02), (0.1, -0.03), (0.18, 0.03), (0.25, -0.02)):
        c.circle((x + u, y + v), 0.03, fill=tint("muted", 0.72), color=None)
    c.text((x + 0.32, y), "protein", pos="right", gap=1)
