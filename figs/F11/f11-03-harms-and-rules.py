"""F11, Chapter 3, fig:harms-and-rules. Five lanes from 1900 to 2026: harms above, rules below. Data F11/harms-and-rules."""

import csv
from pathlib import Path

from _f11_03 import CODE, harm, mid, rule, w  # noqa: F401
from bhb.figlib import figure, tint

DATA = Path(__file__).resolve().parents[2] / "data/F11/harms-and-rules/extract/harms-and-rules.csv"
X0, PER = 1.06, 0.0328
LANES = {"people": (2.3, ("people",)), "genes": (1.68, ("genes",)), "animals": (1.28, ("animals",)),
         "wild places": (0.88, ("wild places",)), "safety and weapons": (0.44, ("safety and", "weapons"))}
UP = 2.78                    # the long pair of the people has its own line


def at(year):
    return X0 + PER * (year - 1900)


@figure("f11-03-harms-and-rules", size=(w(1), 3.5), aspect="equal",
        alt="A time line from 1900 to 2026 with five lanes. Circles are harms, squares are rules, and a line joins each "
            "pair. People: 1929 and 1931; Macon County, 1932 and 1974; 1937 and 1938; the camps, 1939 and 1947; "
            "thalidomide, 1957 and 1962; London, 2006 and 2007. Genes: 2001 and 2008; 2018 and 2021. Animals: the dog "
            "Pepper, 1965 and 1966. Wild places: DDT, 1945 and 1972; turmeric, 1995 and 2010. Safety and weapons: gas, "
            "1915 and 1925; a laboratory, 2004 and 2004; and a lone square, Asilomar, 1975.")
def lanes(c):
    for year in range(1900, 2026, 25):
        c.segment((at(year), 0.2), (at(year), 3.08), color=tint("ink", 0.8), width=0.7)
        mid(c, at(year), 0.09, str(year))
    for y, name in LANES.values():
        mid(c, 0.02, y if name != ("people",) else 2.55, name, pos="right")
    for y in (2.06, 1.48, 1.08, 0.68):
        c.segment((0.02, y), (5.27, y), color=tint("ink", 0.6), width=0.7)
    with open(DATA, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        y = LANES[r["lane"]][0]
        a, b = int(r["began"]), int(r["rule_year"])
        if (a, b) == (1932, 1974):
            y = UP
        c.segment((at(a), y + 0.075), (at(b), y - 0.075), color="ink", width=1.0)
        harm(c, at(a), y + 0.075, 0.05)
        rule(c, at(b), y - 0.075, 0.045)
    rule(c, at(1975), 0.44 - 0.075, 0.045)
    for name, x, y, pos in (("Macon County", at(1930), UP + 0.06, "left"), ("the camps", at(1939), 2.55, "center"),
                            ("thalidomide", at(1964), 2.3, "right"), ("London", at(2004), 2.3, "left"),
                            ("workers", at(1999), 1.68, "left"), ("the dog Pepper", at(1968), 1.28, "right"),
                            ("DDT", at(1943), 0.93, "left"), ("turmeric", at(1993), 0.88, "left"),
                            ("gas", at(1927), 0.44, "right"), ("Asilomar", at(1977), 0.44, "right"),
                            (("in a", "laboratory"), at(2006.5), 0.44, "right")):
        mid(c, x, y, name, pos=pos)
    harm(c, 1.2, 3.32, 0.06)
    mid(c, 1.31, 3.32, "harm, when it began", pos="right")
    rule(c, 3.2, 3.32, 0.055)
    mid(c, 3.31, 3.32, "rule, when it was made", pos="right")
