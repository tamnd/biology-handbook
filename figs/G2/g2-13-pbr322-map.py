"""G2, Chapter 13, fig:g2-13-pbr322-map (section 4). The plasmid pBR322 with its genes and cutting sites, and its pieces in a gel. All positions and lengths are from data/G2/pbr322."""

import math

from _g2_13 import STRAND, arc, at, inch, lane, lead, rows, say, slab, way
from bhb.figlib import FILL, MAIN, MARK, figure, tint

W, H = 5.29, 3.55
SETS = ("pbr322",)
N = 4361
GENE = {"tet": "series1", "bla": "series2", "rop": "series3"}
SITES = {"EcoRI": (-0.10, 0.20), "HindIII": (0.10, 0.20), "BamHI": (0.10, 0.10), "SalI": (0.10, 0.04), "PvuII": (0.0, -0.10), "NdeI": (-0.10, -0.10), "PstI": (-0.08, 0.02), "ScaI": (-0.08, 0.06)}


def head_of(c, x, y, r, share, way_, color):
    """An arrow head on the ring at a share of the way round, that points with (+1) or against (-1) the clock."""
    tip = at(x, y, r, share)
    back = share - way_ * 0.030
    c.path([tip, at(x, y, r + 0.085, back), at(x, y, r - 0.085, back)], closed=True, fill=color, color=color, width=0.4, layer=MAIN)


@figure("g2-13-pbr322-map", size=(W, H),
        alt="Left, a ring of two grey strands with 4,361 letters. A thick blue arrow, tet, runs with the clock from the top to a quarter of the way. A short teal arrow, rop, lies at the foot. A thick orange arrow, bla, runs against the clock on the left. A small open circle marks the origin. "
            "Eight sites stand round the ring: EcoRI at 4,359 at the top, HindIII 29, BamHI 375, SalI 651, PvuII 2,066, NdeI 2,296, PstI 3,611, ScaI 3,846. Right, a gel with three lanes: the ruler of lambda DNA, the plasmid cut by EcoRI with one band, and the plasmid cut by PstI, BamHI and PvuII with three bands.")
def plasmid(c):
    inch(c, W, H)
    x, y, r = 1.78, 1.76, 1.02
    for col, dr in zip(STRAND, (0.03, -0.03)):
        c.path([at(x, y, r + dr, k / 180) for k in range(180)], closed=True, color=col, width=1.7, layer=FILL)
    for g in rows("pbr322", "extract", "genes.csv"):
        a, b, s = int(g["first"]) / N, int(g["last"]) / N, int(g["strand"])
        if g["name"] == "ori":
            c.circle(at(x, y, r, a), 0.07, fill="white", color="ink", width=1.2, layer=MARK)
            c.text(at(x, y, r - 0.22, a), "ori")
            continue
        if s > 0:
            c.path(arc(x, y, r, a, b - 0.028), color=GENE[g["name"]], width=6.5, layer=FILL)
            head_of(c, x, y, r, b, 1, GENE[g["name"]])
        else:
            c.path(arc(x, y, r, a + 0.028, b), color=GENE[g["name"]], width=6.5, layer=FILL)
            head_of(c, x, y, r, a, -1, GENE[g["name"]])
        c.text(at(x, y, r - (0.24 if g["name"] != "rop" else 0.20), (a + b) / 2), r"\textit{" + g["name"] + "}")
    say(c, x, y + 0.10, r"\textbf{pBR322}")
    say(c, x, y - 0.12, "4,361 bp")
    cut = {t["enzyme"]: int(t["cut_after"]) for t in rows("pbr322", "extract", "sites.csv") if t["enzyme"] in SITES}
    assert len(cut) == 8
    place = {"EcoRI": (-0.14, 1.36, "left"), "HindIII": (0.02, 1.46, "right"), "BamHI": (0.66, 1.18, "right"), "SalI": (1.00, 0.90, "right"), "PvuII": (0.24, -1.36, "right"), "NdeI": (-0.16, -1.36, "left"),
             "PstI": (-1.10, 0.62, "left"), "ScaI": (-0.92, 0.94, "left")}
    for name, (dx, dy, pos) in place.items():
        p, q = at(x, y, r - 0.06, cut[name] / N), at(x, y, r + 0.12, cut[name] / N)
        c.segment(p, q, color="ink", width=1.3, layer=MARK)
        lead(c, q, (x + dx, y + dy))
        words = f"{name} {cut[name]:,}"
        if pos == "left":
            say(c, x + dx - 0.03, y + dy, words, pos="left", gap=0)
        else:
            say(c, x + dx + 0.03, y + dy, words, pos="right", gap=0)
    top, long = 3.02, 2.95
    xs = (3.72, 4.27, 4.82)
    slab(c, 3.44, 0.40, 5.12, top + 0.13, xs, 0.36, top)
    ruler = [int(t["length"]) for t in rows("pbr322", "extract", "lambda-pieces.csv")]
    lane(c, xs[0], top, 0.36, long, ruler)
    lane(c, xs[1], top, 0.36, long, [N])
    three = [int(t["length"]) for t in rows("pbr322", "extract", "pieces.csv") if t["mix"] == "PstI+BamHI+PvuII"]
    assert sum(three) == N
    lane(c, xs[2], top, 0.36, long, three)
    for u, word in zip(xs, ("ruler", "EcoRI", "P+B+V")):
        say(c, u, top + 0.27, word)
    c.text((xs[1], top - way(4361, long) + 0.11), "4,361")
    c.text((xs[2], top - way(1691, long) + 0.11), "1,691")
    say(c, xs[2] - 0.22, top - way(1545, long), "1,545", pos="left", gap=0)
    c.text((xs[2], top - way(1125, long) - 0.12), "1,125")
