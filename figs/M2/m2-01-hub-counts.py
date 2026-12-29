"""M2, Chapter 1, fig:m2-01-hub-counts. How many human reactions use or make a molecule; data in data/M2/human-reactions."""

import collections
import csv
import os

from _m2_01 import GREY, inch
from bhb.figlib import figure, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "human-reactions", "extract", "human-reactions.csv")
SHOW = [("ATP", "ATP", 2), ("NADH", "NADH", 2), ("L-Glu", "glutamate", 1), ("Ac-CoA", "acetyl-CoA", 1),
        ("2OG", "2-oxoglutarate", 1), ("PYR", "pyruvate", 1), ("L-Ala", "alanine", 0), ("Glc", "glucose", 0),
        ("L-Asp", "aspartate", 0), ("CHOL", "cholesterol", 0), ("G6P", "glucose 6-phosphate", 0),
        ("L-Phe", "phenylalanine", 0), ("CIT", "citrate", 0), ("LACT", "lactate", 0), ("Urea", "urea", 0)]


def counts():
    n = collections.Counter()
    with open(DATA, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            n.update({x.rsplit(" [", 1)[0] for s in ("in_", "out") for x in r[s].split(" | ") if x})
    return n


@figure(
    "m2-01-hub-counts",
    size=(5.2, 3.45),
    alt=(
        "Fifteen bars for the number of human reactions that use or make a molecule. ATP 253, NADH 100, glutamate 57,"
        " acetyl-CoA 46, 2-oxoglutarate 42, pyruvate 35, alanine 17, glucose 16, aspartate 14, cholesterol 14, glucose"
        " 6-phosphate 13, phenylalanine 6, citrate 4, lactate 3, urea 3. ATP and NADH have pale bars, the next four full bars"
        " in colour, the rest grey bars."
    ))
def bars(c):
    inch(c)
    n = counts()
    for k, (key, words, kind) in enumerate(SHOW):
        y, x = -0.222 * k, 3.2 * n[key] / 253
        fill, edge = {2: (tint("accent", 0.75), "accent"), 1: ("accent", "accent"), 0: (GREY, GREY)}[kind]
        c.polygon([(0, y - 0.075), (x, y - 0.075), (x, y + 0.075), (0, y + 0.075)], fill=fill, color=edge, width=0.8)
        c.text((-0.05, y), words, pos="left")
        c.label((x + 0.02, y), str(n[key]), pos="right")
    c.segment((0, 0.12), (0, -0.222 * 14 - 0.12), width=1.0)
