"""G2, Chapter 12, fig:g2-12-lin-4-hairpin. The precursor of lin-4 folded on itself, from miRBase MI0000002, and lin-4 on one place of lin-14."""

import csv
import math
from pathlib import Path

from _g2_12 import BASE, FIVE, THREE, inch, letters
from bhb.figlib import figure

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "lin-4-and-lin-14" / "extract"
with (HERE / "small-rnas.csv").open(encoding="utf-8") as fh:
    SEQ = {r["name"]: r["letters"] for r in csv.DictReader(fh)}
PRE, LIN4 = SEQ["cel-lin-4"], SEQ["cel-lin-4-5p"]
A = PRE.find(LIN4) + 1  # the place of the first letter of lin-4 in the precursor
# the pairs (place, place) of the inner part of the stem, from a count of pair energies by the author's program
PAIRS = [(11, 79), (12, 78), (13, 77), (14, 76), (16, 74), (17, 72), (18, 71), (19, 70), (21, 68), (22, 67), (23, 66), (24, 65),
         (26, 63), (27, 62), (28, 61), (29, 60), (31, 58), (32, 57), (33, 56), (34, 55), (35, 54), (36, 53), (37, 51), (38, 50),
         (39, 49), (40, 48)]
ST = 0.132


def cell(c, x, y, b, mark):
    c.rounded_rect(x - 0.064, y - 0.085, x + 0.064, y + 0.085, 0.01, fill=BASE[b] if mark else "white", color="ink" if mark else "muted", width=0.6)
    c.text((x, y), r"\smash{" + b + r"}\vphantom{H}")


@figure(
    "g2-12-lin-4-hairpin",
    size=(5.29, 3.3),
    alt=(
        "Panel a: a strand of RNA folded back on itself, two rows of letters joined by short lines, with a round loop at the right. In the upper row 21 "
        "coloured letters are lin-4. Two dashed lines stand above the ends of lin-4. Panel b: lin-4 below a piece of the lin-14 message. "
        "Letters 1 to 8 of lin-4 pair at the right, letters 17 to 21 pair at the left, and the letters between them bulge out."
    ))
def lin_4_hairpin(c):
    inch(c)
    c.text((0, 3.2), r"\strut\textbf{(a)}~the hairpin with \textit{lin-4} in it", pos="right", gap=0)
    y, h = 2.45, 0.17
    x = 0.31
    where = {}
    for k, (i, j) in enumerate(PAIRS):
        if k:
            a, b = PAIRS[k - 1]
            up, low = list(range(a + 1, i)), list(range(j + 1, b))[::-1]
            n = max(len(up), len(low))
            for r in range(n):
                x += ST
                if r < len(up):
                    where[up[r]] = (x, y + h + 0.05)
                if r < len(low):
                    where[low[r]] = (x, y - h - 0.05)
        x += ST
        where[i], where[j] = (x, y + h), (x, y - h)
        c.segment((x, y - h + 0.09), (x, y + h - 0.09), width=0.9)
    # the loop, places 41 to 47
    r = 0.235
    cx = x + 0.2
    for n in range(7):
        t = math.radians(128 - 256 * (n + 0.0) / 6)
        where[41 + n] = (cx + 0.07 + r * math.cos(t) * 1.05, y + (r + 0.09) * math.sin(t))
    for n, (u, v) in where.items():
        cell(c, u, v, PRE[n - 1], A <= n < A + len(LIN4))
    a, b = where[11][0] - ST, where[11][0] - 3.2 * ST
    for v in (y + h, y - h):
        c.path([(a, v), (b, v)], color="rna", width=1.8, dash="dashed")
    c.text((b, y + h), FIVE, pos="left", gap=2), c.text((b, y - h), THREE, pos="left", gap=2)
    for u in ((where[A - 1][0] + where[A][0]) / 2, (where[A + 20][0] + where[A + 21][0]) / 2):
        c.path([(u, y + h + 0.15), (u, y + h + 0.45)], width=1.1, dash="dashed")
    c.text(((where[A][0] + where[A + 20][0]) / 2, y + h + 0.1), r"\textit{lin-4}", pos="above", gap=6)
    # (b) one place of the message; the letters 9 to 16 of lin-4 have no partner
    c.text((0, 1.6), r"\strut\textbf{(b)}~\textit{lin-4} on one place of the \textit{lin-14} message", pos="right", gap=0)
    y, s = 0.72, 0.19
    left, right = 0.75, 3.12  # the first letter of the left pairs and of the right pairs
    tl, tr, tm = "UCACA", "CUCAGGGA", "ACCAA"
    letters(c, left, y + 0.05, tl, s, r=0.085)
    letters(c, right, y + 0.05, tr, s, r=0.085)
    gx0, gx1 = left + 4 * s, right
    for n, b in enumerate(tm):
        letters(c, gx0 + (gx1 - gx0) * (n + 1) / 6, y + 0.17, b, r=0.085)
    letters(c, left, y - 0.05, LIN4[16:][::-1], s, r=0.085, up=False)
    letters(c, right, y - 0.05, LIN4[:8][::-1], s, r=0.085, up=False)
    for n, b in enumerate(LIN4[8:16][::-1]):
        letters(c, gx0 + (gx1 - gx0) * (n + 1) / 9, y - 0.17, b, r=0.08, up=False)
    for n in range(5):
        c.segment((left + n * s, y - 0.045), (left + n * s, y + 0.045), width=0.9)
    for n in range(8):
        c.segment((right + n * s, y - 0.045), (right + n * s, y + 0.045), width=0.9)
    e = right + 7 * s
    for v, a, b in ((y + 0.14, FIVE, THREE), (y - 0.14, THREE, FIVE)):
        c.text((left - 0.09, v), a, pos="left", gap=3), c.text((e + 0.09, v), b, pos="right", gap=3)
    for g, u in ((21, left), (17, left + 4 * s), (8, right), (1, e)):
        c.text((u, y - 0.3), str(g), pos="below", gap=1)
