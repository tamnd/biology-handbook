"""C1, Chapter 4, fig:summary. One cell three ways: by mass, by count, and to scale."""

import math

import numpy as np

from _c1_kit import Part, inches
from _c1_04 import PROTEIN, SMALL, WATER, counts, dry_mass_shares

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

CODE = "C1"

TOP, LOW = 1.7, 0.36       # inches: the height for 100 percent and for the top power of ten, and the foot
DRY_PCT = 30       # the dry mass is about 30 percent of the whole; water is the other 70


@figure("c1-04-summary", size=(5.0, 2.45), alt="One cell shown three ways. Left, by mass: a column seventy percent water and thirty percent dry, the dry "
            "part mostly protein. Middle, by count: bars on a scale of factors of ten, water and ions towering over a "
            "short protein bar. Right, to scale: a crowded patch of cytoplasm with big molecules nearly touching in a "
            "pale water fill.")
def summary(c):
    assert 100 - DRY_PCT == 70
    inches(c, 5.0, 2.45)
    for x, words in ((0.9, r"\text{by mass}"), (2.47, r"\text{by count}"), (4.0, r"\text{to scale}")):
        c.text((x, 2.12), words, pos="above", color="ink")
    _by_mass(c)
    _by_count(c)
    _to_scale(Part(c, (3.15, LOW), TOP / 12))


def _by_mass(c):
    x0, x1, per = 0.72, 1.06, TOP / 100
    prot = dict(dry_mass_shares())["protein"] / 100 * DRY_PCT      # protein as a percent of the whole cell, about 16.5
    bands = [(0, 70, WATER, r"\text{water } 70\%", False), (70, 70 + prot, PROTEIN, r"\text{protein}", True),
             (70 + prot, 100, SMALL, r"\text{other dry}", False)]
    for lo, hi, col, name, key in bands:
        c.polygon([(x0, LOW + lo * per), (x1, LOW + lo * per), (x1, LOW + hi * per), (x0, LOW + hi * per)],
                  fill=tint("accent", 0.5) if key else tint(col, 0.55), color="accent" if key else "ink", width=0.6)
        c.text((x1, LOW + (lo + hi) / 2 * per), name, pos="right", color="accent" if key else "ink", gap=3)
    c.brace((x0 - 0.04, LOW + 70 * per), (x0 - 0.04, LOW + 100 * per), r"\text{dry } 30\%")


def _by_count(c):
    count = dict(counts())
    per, x0, w, gap = TOP / 11, 1.97, 0.27, 0.37
    rows = [("water", WATER, r"\text{water}"), ("potassium ion", SMALL, r"\text{ions}"),
            ("protein", PROTEIN, r"\text{protein}")]
    for e in range(0, 12, 2):      # faint marks for the powers of ten
        c.segment((x0 - 0.06, LOW + e * per), (x0 + 2 * gap + w + 0.06, LOW + e * per), color="light", width=0.4)
    for i, (comp, col, name) in enumerate(rows):
        x = x0 + i * gap
        h = math.log10(count[comp]) * per
        key = comp == "protein"
        c.polygon([(x, LOW), (x + w, LOW), (x + w, LOW + h), (x, LOW + h)],
                  fill=tint("accent", 0.5) if key else tint(col, 0.55), color="accent" if key else "ink", width=0.6)
        c.text((x + w / 2 + (0.05 if i == 2 else -0.05 if i == 0 else 0), LOW), name, pos="below", color="accent" if key else "ink", gap=3)


def _to_scale(c):
    side = 12.0
    square = np.array([(0, 0), (side, 0), (side, side), (0, side)], float)
    c.polygon(square, fill=tint(WATER, 0.55), color="ink", width=0.6)
    room = shape.Room(square, cell=0.3, margin=0.1)
    rs = shape.rng("summary-crowd")
    for i, at in enumerate(((3.0, 8.4), (8.6, 3.6))):      # a couple of ribosomes, two lumps each
        for d in (-1.0, 1.0):
            pts = shape.place(shape.blob(1.1 - 0.3 * d, rough=0.12, rs=shape.rng("ribo", i, d), n=18),
                              at=np.array(at) + (0.9 * d, 0.5 * d))
            room.take(pts, margin=0.1)
            c.polygon(pts, fill=tint("dna", 0.5), color="ink", width=0.5)
    n = 0
    for i in range(300):      # many proteins, nearly touching
        r = rs.uniform(0.5, 0.95)
        pts = room.fit(lambda at, r=r, i=i: shape.place(shape.blob(r, rough=0.18, rs=shape.rng("p", i), n=16), at=at),
                       rs, margin=0.08)
        if pts is not None:
            c.polygon(pts, fill=tint(PROTEIN, 0.6), color="ink", width=0.4)
            n += 1
    assert n > 20      # the patch is packed with big molecules that nearly touch
