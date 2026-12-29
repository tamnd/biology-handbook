"""M1, Chapter 13, fig:m1-13-cofactor-counts. How many human enzymes have each cofactor in UniProt: counts of the data set
human-cofactors."""

import csv
import os

from _m1_13 import inch
from bhb.figlib import figure, tint

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "human-cofactors", "extract",
                    "human-cofactors.csv")
DARK, PALE = tint("ink", 0.35), tint("ink", 0.85)
BARS = (("magnesium", "m", "Mg(2+)"), ("zinc", "m", "Zn(2+)"), ("manganese", "m", "Mn(2+)"), ("calcium", "m", "Ca(2+)"),
        ("flavin", "o", "FAD FMN"), ("haem", "h", "heme"), ("iron(II)", "m", "Fe(2+)"),
        ("pyridoxal phosphate", "o", "pyridoxal"), ("thiamine diphosphate", "o", "thiamine"), ("biotin", "o", "biotin"))
K = 0.0043  # inches for one enzyme


def count(words):
    """The rows with a cofactor that begins with one of the words."""
    with open(DATA, encoding="utf-8") as f:
        return sum(any(x.strip().startswith(w) for x in row["cofactors"].split(";") for w in words.split())
                   for row in csv.DictReader(f))


def bar(c, x0, x1, y0, y1, fill):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.6, fill=fill)


@figure("m1-13-cofactor-counts", size=(5.1, 2.9),
        alt="Horizontal bars for the number of human enzymes with each cofactor. Magnesium 734, zinc 333, manganese"
            " 279, calcium 158, flavin 102, haem 91, iron two plus 82, pyridoxal phosphate 52, thiamine diphosphate 13,"
            " biotin 5. Metals are dark, organic molecules pale, and haem, an organic ring with a metal, is half and"
            " half.")
def draw(c):
    inch(c)
    for k, (name, kind, words) in enumerate(BARS):
        n = count(words)
        y = 2.40 - 0.255 * k
        w = K * n
        if kind == "h":
            bar(c, 0, w, y, y + 0.08, DARK)
            bar(c, 0, w, y - 0.08, y, PALE)
        else:
            bar(c, 0, w, y - 0.08, y + 0.08, DARK if kind == "m" else PALE)
        c.text((-0.04, y), name, pos="left", size="small", gap=1)
        c.text((w + 0.02, y), str(n), pos="right", size="small", gap=2)
    c.path([(0, -0.02), (0, 2.55)], color="ink", width=0.8)
    for y, fill, word in ((1.02, DARK, "a metal ion"), (0.72, PALE, "an organic molecule")):
        bar(c, 1.55, 1.73, y - 0.07, y + 0.07, fill)
        c.text((1.76, y), word, pos="right", size="small", gap=2)
