"""G2, Chapter 6, fig:g2-06-spliceosome. A human spliceosome after the first step, from its coordinates (PDB 5XJC)."""

import csv
from pathlib import Path

import numpy as np
from _g2_06 import CODE, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "human-spliceosome" / "extract"
RNA_COLOR = {"U2": "series1", "U5": "series3", "U6": "series2", "pre": "series4"}


def table(name):
    with (HERE / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def xyz(rows):
    return np.array([[float(r[k]) for k in "xyz"] for r in rows])


def view():
    """The two directions of the page: the widest spread of the RNA lies along the page."""
    rna = table("rna.csv")
    at = xyz(rna)
    _, _, vt = np.linalg.svd(at - at.mean(axis=0), full_matrices=False)
    if vt[2] @ np.cross(vt[0], vt[1]) < 0:
        vt[2] = -vt[2]
    return rna, vt


def strands(rna):
    """The pieces of each RNA: a gap in the numbers starts a new piece."""
    out = []
    for r in rna:
        n = int(r["residue"])
        last = out[-1][-1] if out else None
        near = last and last["chain"] == r["chain"] and n - int(last["residue"]) in (1, 2)
        if near and n == 1 and r["chain"] == "pre":
            near = False  # the chain is cut here: the first base of the intron has left the exon
        if near:
            out[-1].append(r)
        else:
            out.append([r])
    return [p for p in out if len(p) > 1]


@figure(
    "g2-06-spliceosome",
    size=(5.29, 3.5),
    alt=(
        "A wide cloud of pale grey dots, the proteins, a little under 30 nanometres across. Four coloured threads of RNA "
        "are folded in and out of it: U2 blue, U5 green, U6 orange and the precursor purple. They meet in the middle, where two small white "
        "circles mark the end of exon 1 and the base A of the branch. A bar shows 5 nanometres."
    ))
def spliceosome(c):
    inch(c)
    rna, vt = view()
    s, mid = 1 / 84, np.array([1.86, 1.62])

    def flat(p, scale, o, where, vt=vt):
        q = (np.atleast_2d(p) - o) @ vt.T
        return where + q[:, :2] * scale, q[:, 2]

    ca = xyz(table("protein.csv"))
    o = ca.mean(axis=0)
    p, _ = flat(ca, s, o, mid)
    for q in p:
        c.circle(q, 0.021, fill=tint("muted", 0.72), color=None, layer=BACK)
    for piece in strands(rna):
        q, _ = flat(xyz(piece), s, o, mid)
        c.spline(q, color=RNA_COLOR[piece[0]["chain"]], width=1.5)
    c.segment((0.05, 0.3), (0.05 + 50 * s, 0.3), width=1.6)
    c.text((0.05 + 50 * s, 0.3), "5 nm", pos="right", gap=4)
    at = {(r["chain"], r["residue"]): xyz([r]) for r in rna}
    for n in ("-1", "144"):
        q, _ = flat(at["pre", n], s, o, mid)
        c.circle(q[0], 0.05, fill="white", color="ink", width=1.1)
    # the key
    for k, (word, col) in enumerate((("U2 RNA", RNA_COLOR["U2"]), ("U5 RNA", RNA_COLOR["U5"]), ("U6 RNA", RNA_COLOR["U6"]), ("precursor", RNA_COLOR["pre"]))):
        y = 2.75 - 0.27 * k
        c.segment((3.85, y), (4.1, y), color=col, width=2.0)
        c.text((4.15, y), word, pos="right", gap=1)
    y = 2.75 - 0.27 * 4
    for u, v in ((3.88, 0.02), (3.95, -0.03), (4.02, 0.03), (4.08, -0.02)):
        c.circle((u, y + v), 0.026, fill=tint("muted", 0.72), color=None)
    c.text((4.15, y), "protein", pos="right", gap=1)
    y = 2.75 - 0.27 * 5
    c.circle((3.98, y), 0.05, fill="white", color="ink", width=1.1)
    lines(c, (4.15, y + 0.07), "end of exon 1|and branch A", pos="below right", align="left", gap=1)
