"""G2, Chapter 9, fig:g2-09-gene-map. The sixteen changes of the data set on the gene, sorted by what they do."""

from _g2_09 import CODE, EXONS, FIVE, THREE, exon, inch, say, tint, variants
from bhb.figlib import figure

X0, S = 1.2, 2.95 / 1038
CUT, BACK_IN = 560, 1320  # the middle of intron 2 is left out
ROWS = ("promoter", "silent", "missense", "stop", "lost bases", "splice", "tail signal")


def place(p):
    q = p if p <= CUT else p - (BACK_IN - CUT) + 30
    return X0 + (q + 100) * S


@figure(
    "g2-09-gene-map",
    size=(5.29, 3.3),
    alt=(
        "The beta-globin gene at the top, with three exons and a gap in intron 2. Below it seven rows with short bars at the places of the changes and the numbers of the places at the right. "
        "Promoter: -29. Silent: 59 and 125. Missense: 69, 70 and 129. Stop: 102, 298 and 1394. Lost bases: 70, 72, 75 and 306. Splice: 143 and 252. Tail signal: 1584."
    ))
def gene_map(c):
    inch(c)
    y = 3.0
    for a, b in ((-100, CUT), (BACK_IN, 1608 + 60)):
        c.path([(place(a), y), (place(b), y)], width=1.0)
    for v in (place(CUT), place(BACK_IN)):
        c.path([(v - 0.03, y - 0.07), (v + 0.03, y + 0.07)], width=1.0)
    for a, b in EXONS:
        exon(c, place, a, b, y, 0.24)
        for v in (place(a - 1), place(b)):
            c.path([(v, y - 0.14), (v, 0.16)], color="light", width=0.7, layer=0)
    say(c, 4.36, y - 0.02, "place", pos="right", gap=0)
    c.text((place(-100), y), FIVE, pos="left", gap=2.5)
    c.text((place(1668), y + 0.02), THREE, pos="above", gap=2.5)
    found = {}
    for row in variants():
        found.setdefault(row["group"], []).append(int(row["place"]))
    assert set(found) == set(ROWS) and sum(map(len, found.values())) == 16
    for k, name in enumerate(ROWS):
        h = 2.55 - 0.38 * k
        say(c, 0, h, name, pos="right", gap=0)
        c.path([(0, h - 0.13), (5.27, h - 0.13)], color="light", width=0.7)
        for p in found[name]:
            c.path([(place(p), h - 0.1), (place(p), h + 0.12)], width=1.5)
        say(c, 4.36, h, "$" + ",".join(rf"{'{-}' if p < 0 else ''}{abs(p)}" for p in found[name]).replace(",", r",\ ") + "$", pos="right", gap=0)
