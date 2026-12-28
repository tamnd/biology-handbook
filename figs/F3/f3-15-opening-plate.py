"""F3, Chapter 15, fig:f3-15-opening-plate. Four rows: units of a sugar, a fat, a protein and DNA lose water and
join."""

import numpy as np
from _f3_15 import along, chain, pent, ph, ring
from _f3_kit import CODE, Mol, f, inch, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-15-opening-plate",
    size=(5.29, 3.6),
    alt="A plate in four rows, one for each family of the molecules of life. Each row shows small units on"
    " the left, an arrow in the middle marked minus H 2 O for the water that leaves, and what the units"
    " build on the right. Row one, carbohydrates: two sugar rings, one with an O H and one with an H O,"
    " and a long chain of rings labelled starch. Row two, lipids: a fatty acid and glycerol with its three"
    " hydroxyl groups, and three chains on one glycerol labelled a fat. Row three, proteins: two amino"
    " acids, one showing its C O O H and one its H 2 N, and a chain of many labelled a protein. Row four,"
    " nucleic acids: two nucleotides, one with an O H and one with its phosphate, and a chain labelled a"
    " strand of DNA. A caption reads small units join by losing water, and water cuts them apart.")
def opening_plate(c):
    inch(c)
    pitch = 0.84
    for i, (name, made) in enumerate(
        (
            ("carbohydrates", "starch"),
            ("lipids", "a fat"),
            ("proteins", "a protein"),
            ("nucleic acids", "a strand of DNA"),
        )
    ):
        y = 1.25 - pitch * i
        c.text((0.0, y), name, pos="right", gap=0, color="muted")
        c.arrow((2.62, y), (3.2, y), width=1.2)
        c.label((2.91, y + 0.04), f("-H2O"), pos="above", gap=0, color="water")
        c.text((4.3, y - 0.34), made, pos="center")
        if i:
            c.segment((0, y + pitch / 2), (5.2, y + pitch / 2), color="muted", width=0.5)
    y = 1.25
    for x, w, s in ((1.15, "OH", 1), (2.3, "HO", -1)):
        ring(c, (x, y), 0.16)
        c.segment((x + 0.16 * s, y), (x + 0.28 * s, y), width=1.1)
        c.label((x + 0.38 * s, y), f(w), pos="center", color="accent")
    q = [(3.45 + 0.24 * k, y + (0.07 if k % 2 else -0.05)) for k in range(8)]
    c.polyline(q, color="accent", width=1.3)
    for p in q:
        ring(c, p, 0.1)
    y -= pitch
    Mol(
        c,
        (1.55, y - 0.04),
        "C1 0,0; O1:O C1 90 =; O2:OH C1 -30; C2 C1 210; C3 C2 150; C4 C3 210; C5 C4 150; C6 C5 210",
        b=0.17,
        width=1.1,
        hi="O2 C1-O2",
    )
    Mol(
        c,
        (2.33, y),
        "C1 0,0; C2 C1 90 - 0.9; C3 C1 270 - 0.9; O1:HO C1 180; O2:HO C2 180; O3:HO C3 180",
        b=0.2,
        width=1.1,
        hi="O1 O2 O3 C1-O1 C2-O2 C3-O3",
    )
    for k in (-1, 0, 1):
        p = (3.72, y + 0.05 + 0.14 * k)
        c.polyline([(3.6, p[1]), p], color="accent", width=1.4)
        c.polyline([(p[0] + 0.1 * j, p[1] + (0.025 if j % 2 else -0.025) * (j > 0)) for j in range(13)], width=1.1)
    c.segment((3.6, y - 0.09), (3.6, y + 0.19), width=1.8)
    y -= pitch
    for x, w, s in ((1.05, "COOH", 1), (2.33, "H2N", -1)):
        c.circle((x, y), 0.13, fill=tint("protein", 0.6), color="ink", width=1.0)
        c.segment((x + 0.13 * s, y), (x + 0.22 * s, y), width=1.1)
        c.label((x + (0.44 if s > 0 else -0.38), y), f(w), pos="center", color="accent")
    t = np.linspace(0, 1, 200)
    chain(c, along(np.stack([3.45 + 1.7 * t, y + 0.03 + 0.11 * np.sin(2 * np.pi * 3 * t)], axis=1), 0.135), r=0.055)
    y -= pitch
    for x in (1.15, 2.2):
        pent(c, (x, y - 0.03), 0.14)
        c.segment((x, y + 0.11), (x, y + 0.17), width=1.0)
        c.rounded_rect(x - 0.11, y + 0.17, x + 0.11, y + 0.29, 0.03, fill=tint("rna", 0.75), color="ink", width=0.8)
    c.segment((1.28, y), (1.38, y), width=1.1)
    c.label((1.48, y), f("OH"), pos="center", color="accent")
    ph(c, (1.88, y), 0.085)
    c.segment((1.965, y), (2.07, y), width=1.1)
    for k in range(5):
        x = 3.5 + 0.4 * k
        if k < 4:
            c.segment((x + 0.08, y - 0.03), (x + 0.32, y - 0.03), color="accent", width=1.2)
            ph(c, (x + 0.2, y - 0.03), 0.065)
        pent(c, (x, y - 0.03), 0.1)
        c.segment((x, y + 0.07), (x, y + 0.13), width=1.0)
        c.rounded_rect(x - 0.08, y + 0.13, x + 0.08, y + 0.24, 0.03, fill=tint("rna", 0.75), color="ink", width=0.8)
    c.text((2.6, -1.78), "small units join by losing water, and water cuts them apart", pos="center", color="muted")
