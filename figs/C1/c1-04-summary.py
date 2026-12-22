"""C1, Chapter 4, fig:summary. One cell three ways: by mass, by count, and to scale."""

import math

import numpy as np

from _c1_04 import PROTEIN, SMALL, WATER, counts, dry_mass_shares

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

CODE = "C1"

TOP = 12.0         # the height for 100 percent, and for the top power of ten of the count
DRY_PCT = 30       # the dry mass is about 30 percent of the whole; water is the other 70


@figure("c1-04-summary", size=(4.95, 3.2), panels=3, aspect="equal", share=False,
        alt="One cell shown three ways. Left, by mass: a column seventy percent water and thirty percent dry, the dry "
            "part mostly protein. Middle, by count: bars on a scale of factors of ten, water and ions towering over a "
            "short protein bar. Right, to scale: a crowded patch of cytoplasm with big molecules nearly touching in a "
            "pale water fill.")
def summary(mass, count, scale):
    assert 100 - DRY_PCT == 70
    _by_mass(mass)
    _by_count(count)
    _to_scale(scale)


def _by_mass(c):
    w, per, x0 = 3.0, TOP / 100, 0.0
    prot = dict(dry_mass_shares())["protein"] / 100 * DRY_PCT      # protein as a percent of the whole cell, about 16.5
    bands = [(0, 70, WATER, r"\text{water } 70\%", False), (70, 70 + prot, PROTEIN, r"\text{protein}", True),
             (70 + prot, 100, SMALL, r"\text{other dry}", False)]
    for lo, hi, col, name, key in bands:
        c.polygon([(x0, lo * per), (x0 + w, lo * per), (x0 + w, hi * per), (x0, hi * per)],
                  fill=tint("accent", 0.5) if key else tint(col, 0.55), color="accent" if key else "ink", width=0.6)
        c.text((x0 + w + 0.5, (lo + hi) / 2 * per), name, pos="right", color="accent" if key else "ink")
    c.brace((x0 - 0.5, 70 * per), (x0 - 0.5, 100 * per), r"\text{dry } 30\%")
    c.text((x0 + w / 2, TOP + 1.4), r"\text{by mass}", pos="center", color="ink")


def _by_count(c):
    count = dict(counts())
    per = TOP / 11
    rows = [("water", WATER, r"\text{water}"), ("potassium ion", SMALL, r"\text{ions}"),
            ("protein", PROTEIN, r"\text{protein}")]
    w, gap = 2.0, 2.9
    for e in range(0, 12, 2):      # faint marks for the powers of ten
        c.segment((-0.6, e * per), (3 * gap - gap + w, e * per), color="light", width=0.4)
    for i, (comp, col, name) in enumerate(rows):
        x = i * gap
        h = math.log10(count[comp]) * per
        key = comp == "protein"
        c.polygon([(x, 0), (x + w, 0), (x + w, h), (x, h)],
                  fill=tint("accent", 0.5) if key else tint(col, 0.55), color="accent" if key else "ink", width=0.6)
        c.text((x + w / 2, -0.9), name, pos="below", color="accent" if key else "ink")
    c.text((gap, TOP + 1.4), r"\text{by count}", pos="center", color="ink")


def _to_scale(c):
    side = TOP
    square = np.array([(0, 0), (side, 0), (side, side), (0, side)], float)
    c.polygon(square, fill=tint(WATER, 0.25), color="ink", width=0.6)
    room = shape.Room(square, cell=0.3, margin=0.1)
    rs = shape.rng("summary-crowd")
    for i in range(2):      # a couple of ribosomes, two lumps each
        at = room.spots(rs, 1)
        if len(at):
            for d in (-1.0, 1.0):
                pts = shape.place(shape.blob(1.1 + 0.3 * d, rough=0.12, rs=shape.rng("ribo", i, d), n=18),
                                  at=at[0] + (0.9 * d, 0))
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
    c.text((side / 2, TOP + 1.4), r"\text{to scale}", pos="center", color="ink")
