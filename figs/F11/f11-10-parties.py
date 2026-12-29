"""F11, Chapter 10, fig:parties. The parties to the Nagoya Protocol on 29 December 2026 from data/F11/nagoya-parties
[@nagoyaparties2026], on the land of Natural Earth at 1:110 million [@naturalearth2024]. The borders are those of the data
and state no view on any territory. The program counts the states of each class and stops if the text would be wrong.
"""

import csv
import os

from _f11_10 import CODE, box, hx, w, words  # noqa: F401
from bhb.figlib import figure, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F11", "nagoya-parties", "extract")
K = 5.29 / 360                                                 # inches for a degree of longitude
TALL = 1.16                                                    # a degree of latitude is drawn a little longer
BASE = 0.82                                                    # the height of the latitude 56 S on the page
FIRST, LATER = tint("series5", 0.1), tint("series5", 0.62)
NOLINE = hx("D3D6DB")


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def at(lon, lat):
    return ((lon + 180) * K, BASE + (lat + 56) * K * TALL)


def classes():
    """The class of each code: first (party on 12 October 2014), later, out."""
    out = {}
    for r in rows("parties.csv"):
        if r["status"] == "party":
            out[r["code"]] = "first" if r["in_force"] == "2014-10-12" else "later"
        else:
            out[r["code"]] = "out"
    return out


def hatch(ring, gap=0.055):
    """Slanted lines inside one outline, by the even-odd rule."""
    us = [x + y for x, y in ring]
    k = int(min(us) / gap) + 1
    while k * gap < max(us):
        u, cuts = k * gap, []
        for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
            a, b = x0 + y0 - u, x1 + y1 - u
            if (a < 0) != (b < 0):
                t = a / (a - b)
                cuts.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
        cuts.sort()
        yield from zip(cuts[::2], cuts[1::2])
        k += 1


@figure("f11-10-parties", size=(w(1), 3.3), aspect="equal",
        alt="A map of the world in four fills. Dark: 50 states that were parties on the first day, 12 October 2014, among "
            "them Viet Nam, India, Indonesia, South Africa and Peru. Middle tone: 92 states that joined later, among them "
            "China, Japan, Brazil and France. White with a border: not parties, among them the United States, Canada, "
            "Russia, Australia, New Zealand and Thailand. Hatched grey: land with no line in the list. Small island states "
            "are dots in the same fills. Viet Nam is marked with a ring and its name. A line below reads: list of 29 "
            "December 2026.")
def parties(c):
    kind = classes()
    states = {k: v for k, v in kind.items() if k != "eur"}
    assert sum(v == "first" for v in states.values()) == 50 and sum(v == "later" for v in states.values()) == 92
    for code in ("vn", "in", "id", "za", "pe"):
        assert kind[code] == "first", code
    for code in ("cn", "jp", "br", "fr"):
        assert kind[code] == "later", code
    for code in ("us", "ca", "ru", "au", "nz", "th", "ss"):
        assert kind[code] == "out", code
    rings = {}
    for r in rows("world.csv"):
        rings.setdefault(r["ring"], (r["code"], []))[1].append(at(float(r["longitude"]), float(r["latitude"])))
    land = {"first": [], "later": [], "out": [], "none": []}
    for code, ring in rings.values():
        if code == "aq":
            continue
        land[kind.get(code, "none")].append(ring)
    fills = {"first": FIRST, "later": LATER, "out": "white", "none": NOLINE}
    for name, outlines in land.items():
        c.shapes(outlines, color="ink", width=0.35, fill=fills[name], spline=False)
    for ring in land["none"]:
        for p, q in hatch(ring):
            c.segment(p, q, color="muted", width=0.4)
    for r in rows("small-countries.csv"):
        c.circle(at(float(r["longitude"]), float(r["latitude"])), 0.026, color="ink", width=0.45,
                 fill=fills[kind.get(r["code"], "none")])
    x, y = at(106.3, 16.0)
    c.circle((x, y), 0.17, color="ink", width=1.3)
    a, b = at(139, 24)
    c.segment((x + 0.155, y + 0.07), (a, b), color="ink", width=0.9)
    words(c, a + 0.01, b + 0.02, "Viet Nam")
    for x, y, fill, label in ((0.05, 0.6, "first", "50 states, parties on the first day"), (0.05, 0.36, "later", "92 states that joined later"),
                              (2.95, 0.6, "out", "not a party"), (2.95, 0.36, "none", "no line in the list")):
        box(c, x, y - 0.07, x + 0.24, y + 0.07, fill=fills[fill], width=0.7)
        if fill == "none":
            for p, q in hatch([(x, y - 0.07), (x + 0.24, y - 0.07), (x + 0.24, y + 0.07), (x, y + 0.07)]):
                c.segment(p, q, color="muted", width=0.4)
        words(c, x + 0.28, y, label)
    c.text((2.645, 0.09), "list of 29 December 2026", pos="center", size="footnotesize", color="mutedtext")
