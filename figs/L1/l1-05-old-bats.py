"""L1, Chapter 5, fig:l1-05-old-bats. Adult mass and record age of the 592 mammals of data/L1/mammal-lives (AnAge, build
15). The arrow for Molossus molossus is the old and the new record (Lonergan et al. 2026: 5.6 years, then 13 years)."""

import math

from _l1_05 import CODE, fit, mammals, w  # noqa: F401
from bhb.figlib import figure


@figure("l1-05-old-bats", size=(w(1), 3.4), aspect="auto",
        alt="A cloud of 592 dots, one for each species of mammal, with the adult mass from 1 gram to 100 tonnes"
            " on the axis below and the longest known life from 1 to 200 years on the axis at the left. A line"
            " rises slowly to the right. Most of the 49 coloured dots of the bats stand above it. Labels mark the"
            " little brown bat, the naked mole-rat, the house mouse, the human and the bowhead whale. An arrow at"
            " one bat goes up from 5.6 to 13 years.")
def old_bats(c):
    rows = mammals()
    lx, hx, ly, hy = 0.2, 8.2, math.log10(1.5), math.log10(250)
    c.view(lx - 0.85, hx + 0.35, ly - 0.45, hy + 0.27)
    c.path([(lx, ly), (hx + 0.25, ly)], color="ink", width=0.9, arrow="->")
    c.path([(lx, ly), (lx, hy + 0.06)], color="ink", width=0.9, arrow="->")
    for v, words in ((1, "10 g"), (3, "1 kg"), (5, "100 kg"), (7, "10 t")):
        c.tick((v, ly), (0, 1))
        c.text((v, ly), "\\strut " + words, pos="below", gap=2, size="footnotesize")
    for v in (2, 5, 10, 20, 50, 100, 200):
        c.tick((lx, math.log10(v)), (1, 0))
        c.label((lx, math.log10(v)), f"{v}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.text(((lx + hx) / 2, ly), "adult mass", pos="below", gap=17, color="mutedtext")
    c.text((lx, hy + 0.06), "record age (years)", pos="above right", gap=2, color="mutedtext")
    pts = [(math.log10(r["mass"]), math.log10(r["life"]), r) for r in rows]
    for x, y, r in pts:
        if r["order"] != "Chiroptera":
            c.point((x, y), color="muted", r=1.0)
    slope, height = fit([p[0] for p in pts], [p[1] for p in pts])
    c.path([(0.4, slope * 0.4 + height), (8.0, slope * 8.0 + height)], color="ink", width=1.4)
    for x, y, r in pts:
        if r["order"] == "Chiroptera":
            c.point((x, y), color="accent", r=1.7)
    marks = {"Myotis lucifugus": ("little brown bat", 1.25, math.log10(75), "above"),
             "Heterocephalus glaber": ("naked mole-rat", 2.6, math.log10(62), "above right"),
             "Mus musculus": ("house mouse", 2.3, math.log10(2.3), "right"),
             "Homo sapiens": ("human", 4.4, math.log10(150), "above"),
             "Balaena mysticetus": ("bowhead whale", 7.0, math.log10(211), "left")}
    for x, y, r in pts:
        if r["species"] in marks:
            word, tx, ty, pos = marks[r["species"]]
            c.segment((x, y), (tx, ty), color="ink", width=0.6)
            c.point((x, y), color="accent" if r["order"] == "Chiroptera" else "ink", r=2.6)
            c.text((tx, ty), "\\strut " + word, pos=pos, gap=1, size="footnotesize")
        if r["species"] == "Molossus molossus":
            c.arrow((x, y), (x, math.log10(13)), color="ink", width=1.5)
            c.point((x, y), color="accent", r=2.6)
