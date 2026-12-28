"""A1, Chapter 16, fig:a1-16-province (06-records-of-a-province.md). Animal records of Lâm Đồng in GBIF on 28 December 2026
by records and by species, read from data/A1/province-records/extract/."""

import csv
from pathlib import Path

from _a1_16 import BLUE, BROWN, CODE, GREEN, PLUM, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.4
HERE = Path(__file__).resolve().parents[2] / "data" / "A1" / "province-records" / "extract"


def table(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return {r["name"]: r for r in csv.DictReader(f)}


def shares(key):
    """Birds, other chordates, arthropods and all others in percent of the column."""
    phyla, classes = table("phyla.csv"), table("chordate-classes.csv")
    total = TOTAL[key]
    birds = int(classes["Aves"][key])
    chordates, arthropods = int(phyla["Chordata"][key]), int(phyla["Arthropoda"][key])
    parts = [birds, chordates - birds, arthropods, total - chordates - arthropods]
    return [100 * p / total for p in parts]


TOTAL = {"records": 148919, "species": 1820}
assert [round(s, 1) for s in shares("records")] == [94.4, 3.2, 2.3, 0.1]
assert [round(s, 1) for s in shares("species")] == [26.4, 18.0, 53.0, 2.7]
FILLS = (tint(BLUE, 0.6), tint(GREEN, 0.7), tint(BROWN, 0.65), tint(PLUM, 0.4))


@figure("a1-16-province", size=(W, H), aspect="equal",
        alt="Two horizontal bars, each 100 percent long. The upper bar, records: 148,919: birds 94.4, other chordates 3.2,"
            " arthropods 2.3 and all others 0.1 percent. The lower bar, species: 1,820: birds 26.4, other chordates 18.0,"
            " arthropods 53.0 and all others 2.7 percent. Lines join the end of the bird part in the upper bar with the end of"
            " the bird part in the lower bar. Each part has its own pattern.")
def province(c):
    c.view(0, W, 0, H)
    x0, long, high = 0.1, 5.05, 0.36
    ends = {}
    for key, y in (("records", 1.42), ("species", 0.42)):
        x = x0
        for k, s in enumerate(shares(key)):
            e = x + long * s / 100
            c.polygon([(x, y), (e, y), (e, y + high), (x, y + high)], fill=FILLS[k], color="ink", width=0.7)
            step = 0.09
            if k == 1:                                   # upright lines
                q = x + step / 2
                while q < e:
                    c.segment((q, y), (q, y + high), color=tint(GREEN, 0.3), width=0.4)
                    q += step
            if k == 2:                                   # rows of dots
                q = x + 0.045
                while q < e - 0.02:
                    for r in (0.06, 0.18, 0.3):
                        c.circle((q, y + r), 0.011, color=None, fill=tint(BROWN, 0.1), n=6)
                    q += step
            if k == 0:
                ends[key] = e
            ends[key, k] = (x + e) / 2
            x = e
    c.segment((ends["records"], 1.42), (ends["species"], 0.42 + high), color="muted", width=0.9, dash="dashed")
    c.segment((x0, 1.42), (x0, 0.42 + high), color="muted", width=0.9, dash="dashed")
    c.text((x0, 1.42 + high + 0.14), "\\strut records: 148,919", pos="right")
    c.text((x0, 0.42 + high + 0.14), "\\strut species: 1,820", pos="right")
    c.text((ends["records", 0], 1.42 + high / 2), "\\strut birds 94.4")
    c.text((ends["species", 0], 0.42 + high / 2), "\\strut birds 26.4")
    # the thin parts of the upper bar get their names above it
    y = 1.42 + high
    for k, up, words in ((1, 0.14, "other chordates 3.2"), (2, 0.32, "arthropods 2.3"), (3, 0.5, "all others 0.1")):
        c.text((4.68, y + up), "\\strut " + words, pos="left")
        c.path([(4.72, y + up), (ends["records", k], y + up), (ends["records", k], y + 0.01)], color="ink", width=0.6)
    for k, x, words in ((1, ends["species", 1], "other chordates 18.0"), (2, ends["species", 2], "arthropods 53.0")):
        c.text((x, 0.42 - 0.13), "\\strut " + words)
    c.text((ends["species", 3] - 0.35, 0.42 + high + 0.14), "\\strut all others 2.7")
