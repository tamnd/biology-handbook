"""L1, Chapter 4, fig:l1-04-bulbul-map (07-where-people-looked.md). Records of the yellow-vented bulbul and of all birds in squares of
one degree, 2005 to 2024, from data/L1/bulbul-map (refs/gbifbulbul2026.yaml), with the coast of Natural Earth. Only the 144
squares with at least half land are drawn. One degree of longitude is drawn cos(16 deg) = 0.96 as long as one of latitude."""

from _l1_04 import BULBULS, CODE, box, cross, rows, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio.ink import scale_bar

COS = 0.961
ENOUGH = 1072               # bird records: three bulbuls expected at 2.8 in 1,000
SHADES = (0.86, 0.62, 0.36, 0.0)
GREY = tint("ink", 0.72)


def level(n, cuts):
    """0 for no record, else 1 to 4."""
    return 0 if n == 0 else 1 + sum(n >= k for k in cuts)


def key(c, x, y, fill, name, mark=None):
    box(c, x, x + 1, y, y + 1, fill=fill, width=0.4, edge="muted")
    if mark == "dot":
        c.circle((x + 0.5, y + 0.5), 0.26, fill="ink", color=None)
    if mark == "cross":
        cross(c, x + 0.5, y + 0.5, 0.26)
    c.text((x + 1.25, y + 0.5), name, pos="right", gap=0.5, size="footnotesize")


@figure("l1-04-bulbul-map", size=(w(1), 3.1), panels=3, cols=3, aspect="equal",
        alt="Three maps of mainland Southeast Asia from 8 to 24 degrees north, cut into squares of one degree. Panel a,"
            " records of the bulbul: a few dark squares in Thailand and Cambodia, many pale ones,"
            " and nothing in the north. Panel b, records of all birds: dark squares in the north as well as in the south."
            " Panel c, corrected: squares with a dot, where the bulbul was recorded, fill the south up to about 20 degrees"
            " north; squares with a cross, looked at enough with no bulbul, stand mostly in the north; and grey squares,"
            " hardly looked at, lie among them. A scale bar shows 500 kilometres.")
def bulbul_map(a, b, c):
    cells = [r for r in rows(BULBULS, "cells.csv") if float(r["land_share"]) >= 0.5]
    assert len(cells) == 144
    rings = {}
    for r in rows(BULBULS, "coast.csv"):
        rings.setdefault(r["ring"], []).append((float(r["longitude"]) * COS, float(r["latitude"])))
    x0, x1 = 91.6 * COS, 110.2 * COS
    for p in (a, b, c):
        p.view(x0, x1, -1.1, 24.3)
    seen = none = hardly = 0
    for r in cells:
        s, e = float(r["south"]), float(r["west"]) * COS
        birds, bulbuls = int(r["bird_records"]), int(r["bulbul_records"])
        for p, k in ((a, level(bulbuls, (10, 100, 1000))), (b, level(birds, (1000, 10000, 100000)))):
            box(p, e, e + COS, s, s + 1, fill="white" if k == 0 else tint("accent", SHADES[k - 1]) if k < 4 else "accent",
                edge="muted", width=0.3)
        mid = (e + COS / 2, s + 0.5)
        if bulbuls:
            seen += 1
            box(c, e, e + COS, s, s + 1, fill=tint("accent", 0.6), edge="muted", width=0.3)
            c.circle(mid, 0.24, fill="ink", color=None)
        elif birds >= ENOUGH:
            none += 1
            box(c, e, e + COS, s, s + 1, fill="white", edge="muted", width=0.3)
            cross(c, *mid, 0.24)
        else:
            hardly += 1
            box(c, e, e + COS, s, s + 1, fill=GREY, edge="muted", width=0.3)
    assert (seen, none, hardly) == (94, 27, 23)
    for p in (a, b, c):
        for pts in rings.values():
            p.path(pts, color="ink", width=0.6)
    for p, names in ((a, ("1 to 9", "10 to 99", "100 to 999", "1,000 or more")),
                     (b, ("below 1,000", "1,000 to 9,999", "10,000 to 99,999", "100,000 or more"))):
        for k, name in enumerate(names):
            key(p, x0 + 0.4, 5.6 - 1.5 * k, tint("accent", SHADES[k]) if k < 3 else "accent", name)
    key(c, x0 + 0.4, 5.6, tint("accent", 0.6), "bulbul recorded", "dot")
    key(c, x0 + 0.4, 4.1, "white", "enough looks, none", "cross")
    key(c, x0 + 0.4, 2.6, GREY, "hardly looked at")
    scale_bar(c, (x0 + 0.6, 1.2), 500 / 111.2, text="500 km")
    a.caption = "the bulbul"
    b.caption = "all birds"
    c.caption = "corrected"
