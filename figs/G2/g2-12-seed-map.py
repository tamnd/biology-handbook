"""G2, Chapter 12, fig:g2-12-seed-map. Where the end of the lin-14 message has the letters UCAGG, in two worms (Ensembl)."""

import csv
from pathlib import Path

from _g2_12 import RNA, inch, lines
from bhb.figlib import figure, tint

HERE = Path(__file__).resolve().parents[2] / "data" / "G2" / "lin-4-and-lin-14" / "extract"
with (HERE / "sites.csv").open(encoding="utf-8") as fh:
    SITES = list(csv.DictReader(fh))
LENGTH = {"Caenorhabditis elegans": 1604, "Caenorhabditis briggsae": 1400}


@figure(
    "g2-12-seed-map",
    size=(5.29, 2.6),
    alt=(
        "Two horizontal orange lines, the ends of the lin-14 messages of two worms, on a scale from 0 to 1,600 letters behind the stop. The upper line, "
        "Caenorhabditis elegans, has eight marks between 669 and 1,112, and three of them are filled. The lower line, Caenorhabditis briggsae, has seven "
        "marks between 686 and 1,187, and three of them are filled. Grey lines join seven marks of the upper line with the seven of the lower one."
    ))
def seed_map(c):
    inch(c)
    x0, k = 0.2, 4.95 / 1650
    X = lambda n: x0 + n * k  # noqa: E731
    rows = {}
    for name, y in (("Caenorhabditis elegans", 1.75), ("Caenorhabditis briggsae", 0.85)):
        c.segment((X(0), y), (X(LENGTH[name]), y), color=RNA, width=2.6)
        c.segment((X(0), y - 0.09), (X(0), y + 0.09), width=1.2)
        c.text((X(0), y + (0.12 if y > 1 else -0.12)), r"\textit{" + name + "}", pos="above right" if y > 1 else "below right", gap=2)
        rows[name] = [(int(r["place"]), r["whole_seed_match"] == "yes") for r in SITES if r["species"] == name]
    up, low = rows["Caenorhabditis elegans"], rows["Caenorhabditis briggsae"]
    for (a, _), (b, _) in zip([s for s in up if s[0] != 1047], low, strict=True):
        c.segment((X(a), 1.75 - 0.1), (X(b), 0.85 + 0.1), color="muted", width=0.7)
    for sites, y in ((up, 1.75), (low, 0.85)):
        for n, full in sites:
            c.circle((X(n), y), 0.062, fill="ink" if full else "white", color="ink", width=1.1)
    for n in (0, 400, 800, 1200, 1600):
        c.segment((X(n), 0.2), (X(n), 0.26), width=0.8)
        c.text((X(n), 0.2), f"{n:,}", pos="below", gap=2)
    c.segment((X(0), 0.26), (X(1600), 0.26), width=0.8)
    c.circle((3.55, 2.42), 0.062, fill="ink", color="ink", width=1.1)
    c.text((3.65, 2.42), "UCAGGG", pos="right", gap=1)
    c.circle((4.45, 2.42), 0.062, fill="white", color="ink", width=1.1)
    c.text((4.55, 2.42), "UCAGG", pos="right", gap=1)
