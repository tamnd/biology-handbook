"""G2, Chapter 6, fig:g2-06-beta-globin-map. The gene HBB and its message to one scale, and the codon that an intron splits."""

import csv
from pathlib import Path

from _g2_06 import CODE, EXON, FIVE, RNA, RNA_PALE, THREE, box, inch  # noqa: F401
from bhb.figlib import figure

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "beta-globin" / "extract"
X0, S = 0.3, 4.65 / 1608
START, STOP = 51, 1474  # the first base of the first codon and the last base of the stop codon


def parts():
    with (HERE / "parts.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    return [(r["part"], int(r["start"]), int(r["end"])) for r in rows]


def coded(c, a, b, y, place):
    """The bases a to b of the gene as a box at the height y; `place` gives the page from a place of the gene.
    The part before the first codon and the part behind the stop are lower and paler."""
    for u, v, pale in ((a, min(b, START - 1), True), (max(a, START), min(b, STOP), False), (max(a, STOP + 1), b, True)):
        if v >= u:
            box(c, place(u - 1), place(v), y, 0.14 if pale else 0.26, fill=RNA_PALE if pale else EXON, r=0.0)


@figure(
    "g2-06-beta-globin-map",
    size=(5.29, 3.2),
    alt=(
        "Three rows. The gene: three boxes of 142, 223 and 263 bases with thin lines of 130 and 850 bases between them. The message: "
        "the three boxes stand side by side, 628 bases long. The first 50 and the last 134 bases are pale. Below, large letters show the first "
        "border: G G C, A G at the end of exon 1, then G T T G G T and C C T T A G of the intron, then G, C T G at the start of exon 2, and under "
        "them the amino acids Gly, Arg and Leu."
    ))
def beta_globin_map(c):
    inch(c)
    p = parts()
    exons = [(a, b) for n, a, b in p if n.startswith("exon")]
    y = 2.62
    c.text((0, 3.1), "the gene", pos="right", gap=0)
    page = lambda n: X0 + n * S  # noqa: E731
    c.path([(page(0), y), (page(1608), y)], color="ink", width=1.0)
    for name, a, b in p:
        m = page((a + b - 1) / 2)
        if name.startswith("exon"):
            coded(c, a, b, y, page)
        c.text((m, y + 0.13), rf"${b - a + 1}$", pos="above", gap=2)
    c.text((page(0), y), FIVE, pos="left", gap=2.5)
    c.text((page(1608), y), THREE, pos="right", gap=2.5)
    # the message
    y2, x2 = 1.72, X0 + 1.42
    done = 0
    for a, b in exons:
        place = lambda n, a=a, done=done: x2 + (n - a + 1 + done) * S  # noqa: E731
        coded(c, a, b, y2, place)
        for u, v in ((page(a - 1), place(a - 1)), (page(b), place(b))):
            c.segment((u, y - 0.14), (v, y2 + 0.14), color="muted", width=0.7)
        done += b - a + 1
    assert done == 628
    c.text((x2, y2), FIVE, pos="left", gap=2.5)
    c.text((x2 + done * S, y2), THREE, pos="right", gap=2.5)
    c.text((x2 + done * S + 0.25, y2), r"message, $628$", pos="right", gap=2)
    # the split codon
    y3, w = 0.72, 0.17
    c.text((0, 1.25), "the first border", pos="right", gap=0)
    x = 0.32
    left, right = "GGCAG", "GCTG"
    first = [x + k * w for k in range(5)]
    mid1 = [first[-1] + 0.36 + k * w for k in range(6)]
    mid2 = [mid1[-1] + 0.62 + k * w for k in range(6)]
    last = [mid2[-1] + 0.36 + k * w for k in range(4)]
    box(c, first[0] - 0.1, first[-1] + 0.12, y3, 0.27)
    box(c, last[0] - 0.12, last[-1] + 0.1, y3, 0.27)
    c.segment((first[-1] + 0.12, y3 - 0.17), (last[0] - 0.12, y3 - 0.17), width=1.0)
    for xs, s in ((first, left), (mid1, "GTTGGT"), (mid2, "CCTTAG"), (last, right)):
        for u, ch in zip(xs, s, strict=True):
            c.text((u, y3), r"\smash{" + ch + r"}\vphantom{H}")
    m = (mid1[-1] + mid2[0]) / 2
    c.text((m, y3), r"$\cdots$")
    c.text((m, y3 - 0.17), "intron 1", pos="below", gap=3)
    c.text((first[0] - 0.1, y3), FIVE, pos="left", gap=2.5)
    c.text((last[-1] + 0.1, y3), THREE, pos="right", gap=2.5)
    for a, b, word in ((first[0], first[2], "Gly"), (last[1], last[3], "Leu")):
        c.segment((a - 0.07, y3 - 0.2), (b + 0.07, y3 - 0.2), color=RNA, width=2.0)
        c.text(((a + b) / 2, y3 - 0.2), word, pos="below", gap=3)
    low = 0.17
    for u, v in ((first[3], first[4]), (last[0], last[0])):
        c.segment((u - 0.07, y3 - 0.2), (v + 0.07, y3 - 0.2), color=RNA, width=2.0)
        t = (u + v) / 2 if u != v else u
        c.path([(t, y3 - 0.22), (t, low), (m + (-0.2 if t < m else 0.2), low)], color=RNA, width=1.0)
    c.text((m, low), "Arg")
