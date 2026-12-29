"""G2, Chapter 6, fig:g2-06-two-messages. One gene, CALCA, and two messages with different last exons."""

import csv
from pathlib import Path

from _g2_06 import CODE, FIVE, THREE, box, inch  # noqa: F401
from bhb.figlib import figure, tint

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "calca-two-messages" / "extract"
X0, S = 0.3, 4.65 / 5736
SHARED, THYROID, NERVE = tint("rna", 0.45), tint("dna", 0.45), tint("protein", 0.45)
FILL = {"1": SHARED, "2": SHARED, "3": SHARED, "4": THYROID, "5": NERVE, "6": NERVE}


@figure(
    "g2-06-two-messages",
    size=(5.29, 3.35),
    alt=(
        "Three rows. In the middle the gene CALCA to scale, 5,736 bases long, with six numbered boxes on a thin line; boxes 1, 2 and 3 are orange, box 4 "
        "is blue, boxes 5 and 6 are plum. Bent lines above the gene join 1 to 2, 2 to 3 and 3 to 4, and lead to the message 1 2 3 4 of the "
        "thyroid gland. Bent lines below it join 1 to 2, 2 to 3, 3 to 5 and 5 to 6, and lead to the message 1 2 3 5 6 of nerve cells."
    ))
def two_messages(c):
    inch(c)
    with (HERE / "parts.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    ex = {}
    for r in rows:
        a, b = int(r["start"]), int(r["end"])
        u, v = ex.get(r["exon"], (a, b))
        ex[r["exon"]] = (min(a, u), max(b, v))
    page = lambda n: X0 + n * S  # noqa: E731
    y = 1.62
    c.path([(page(0), y), (page(5736), y)], width=1.0)
    for n, (a, b) in ex.items():
        box(c, page(a - 1), page(b), y, 0.26, fill=FILL[n], r=0.0)
    for way, side in (("1234", 1), ("12356", -1)):
        for p, q in zip(way, way[1:], strict=False):
            u, v = page(ex[p][1]), page(ex[q][0] - 1)
            tall = 0.16 + 0.05 * (v - u)
            c.path([(u, y + side * 0.13), ((u + v) / 2, y + side * (0.13 + tall)), (v, y + side * 0.13)], color="ink", width=0.8)
        yy = y + side * 1.0
        x = 0.3
        for n in way:
            size = sum(int(r["length"]) for r in rows if r["exon"] == n and r["message"] == ("calcitonin" if side > 0 else "CGRP"))
            w = size / 5736 * 4.65 * 2.4
            box(c, x, x + w, yy, 0.26, fill=FILL[n], words=n, r=0.0)
            x += w
        c.text((0.3, yy), FIVE, pos="left", gap=2.5)
        c.text((x, yy), THREE, pos="right", gap=2.5)
        c.text((0.3, yy + 0.13), "in the thyroid gland" if side > 0 else "in nerve cells", pos="above right", gap=3)
        c.text((x + 0.3, yy), "calcitonin" if side > 0 else "CGRP", pos="right", gap=3)
    c.text((page(0), y), FIVE, pos="left", gap=2.5)
    c.text((page(5736), y), THREE, pos="right", gap=2.5)
    for n in "456":
        a, b = ex[n]
        c.text((page((a + b) / 2), y), r"\smash{" + n + r"}\vphantom{H}")
    for n in "123":
        a, b = ex[n]
        c.text((page((a + b) / 2), y + 0.13), n, pos="above", gap=3)
    c.text((page(5736) + 0.05, y + 0.18), "the gene CALCA", pos="above left", gap=0)
