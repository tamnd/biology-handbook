"""G2, Chapter 13, fig:g2-13-map-puzzle (section 2). Seven lanes of a gel of pBR322 and the two rings that the first lanes allow. The lengths are from data/G2/pbr322."""

from _g2_13 import STRAND, at, inch, lane, rows, say, slab, way
from bhb.figlib import FILL, MARK, figure, tint

W, H = 5.29, 3.45
SETS = ("pbr322",)
LANES = [("P", "PstI"), ("B", "BamHI"), ("V", "PvuII"), ("P+B", "PstI+BamHI"), ("P+V", "PstI+PvuII"), ("B+V", "BamHI+PvuII"), ("P+B+V", "PstI+BamHI+PvuII")]
COL = {"P": "series1", "B": "series2", "V": "series3"}
N = 4361


def lengths():
    out = {}
    for r in rows("pbr322", "extract", "pieces.csv"):
        out.setdefault(r["mix"], []).append(int(r["length"]))
    return out


def comma(n):
    return f"{n:,}"


@figure("g2-13-map-puzzle", size=(W, H),
        alt="Left, a gel with seven lanes. Lanes P, B and V have one band each, 4,361. Lane P+B has 3,236 and 1,125. Lane P+V has 2,816 and 1,545. Lane B+V has 2,670 and 1,691. Lane P+B+V has 1,691, 1,545 and 1,125. "
            "Right, two rings with three marks each. On ring 1, B and V lie on opposite sides of P. On ring 2, B and V lie on the same side of P.")
def puzzle(c):
    inch(c, W, H)
    top, long, x0, pitch = 3.02, 4.15, 0.34, 0.505
    cut = lengths()
    xs = [x0 + pitch * k for k in range(7)]
    xs[-1] += 0.05
    c.view(0, W, 0, H)
    slab(c, 0.04, 0.10, xs[-1] + 0.32, top + 0.13, xs, 0.36, top)
    for x, (word, mix) in zip(xs, LANES):
        say(c, x, top + 0.26, word)
        got = sorted(cut[mix], reverse=True)
        assert sum(got) == N, mix
        lane(c, x, top, 0.38, long, got)
        for n in got:
            low = len(got) == 3 and n != got[0]      # these numbers stand under their bands
            c.text((x, top - way(n, long) + (-0.10 if low else 0.095)), comma(n), pos="center")
    for y, name, spots in ((2.45, "ring 1", {"P": 0, "B": 1125, "V": -1545}), (0.88, "ring 2", {"P": 0, "B": 1125, "V": 1545})):
        x, r = 4.56, 0.46
        for col, dr in zip(STRAND, (0.025, -0.025)):
            c.path([at(x, y, r + dr, k / 90) for k in range(90)], closed=True, color=col, width=1.5, layer=FILL)
        for k, n in spots.items():
            c.segment(at(x, y, r - 0.08, n / N), at(x, y, r + 0.08, n / N), color=COL[k], width=3.0, layer=MARK)
            c.text(at(x, y, r + 0.19, n / N), k)
        say(c, x, y, name)
