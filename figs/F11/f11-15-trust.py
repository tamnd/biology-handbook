"""F11, Chapter 15, fig:trust. Trust in scientists in sixteen countries, asked in two ways of the same people. The means
come from data/F11/trust-surveys, made from the open data of the survey [@cologna2025; @tispdata2025]."""

import csv
from pathlib import Path

from _f11_15 import CODE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

NAMES = {"EGY": "Egypt", "IND": "India", "NGA": "Nigeria", "KEN": "Kenya", "AUS": "Australia", "BGD": "Bangladesh",
         "MEX": "Mexico", "USA": "United States", "SWE": "Sweden", "CHL": "Chile", "COL": "Colombia",
         "CIV": "Côte d'Ivoire", "DEU": "Germany", "CMR": "Cameroon", "JPN": "Japan", "ETH": "Ethiopia"}
FILE = Path(__file__).resolve().parents[2] / "data/F11/trust-surveys/extract/trust-by-country.csv"
X0, UNIT = 1.2, 0.98                    # the place of 1 on the scale, and inches for one step
STEP, BASE = 0.163, 0.36


def rows():
    with FILE.open(encoding="utf-8") as f:
        got = [(NAMES[r["code"]], float(r["mean_a"]), float(r["mean_b"])) for r in csv.DictReader(f) if r["code"] in NAMES]
    assert len(got) == len(NAMES), "a code is missing in the table"
    return sorted(got, key=lambda r: r[1])


@figure("f11-15-trust", size=(w(1), 3.6), aspect="equal",
        alt="Sixteen countries in rows on a scale from 1 to 5, each with two marks: a circle for A, the "
            "mean of twelve questions on what most scientists are like, and a square for B, confidence "
            "that scientists act in the best interests of the public. In Bangladesh, Cameroon, Ethiopia "
            "and Côte d'Ivoire B is higher; in Chile, Colombia and Mexico it is lower.")
def trust(c):
    at = lambda v: X0 + (v - 1) * UNIT  # noqa: E731
    c.circle((0.09, 3.5), 0.05, color="ink", width=0.8, fill=tint("series1", 0.1))
    words(c, 0.17, 3.5, "A: twelve questions such as: How honest or dishonest are most scientists?")
    box(c, 0.045, 3.285, 0.135, 3.375, fill="white", width=1.1)
    words(c, 0.17, 3.33, "B: How much confidence do you have in scientists to act")
    words(c, 0.17, 3.165, "in the best interests of the public?")
    top = BASE + STEP * len(NAMES)
    for v in range(1, 6):
        c.segment((at(v), BASE), (at(v), top), color=tint("muted", 0.6), width=0.5)
        mid(c, at(v), BASE - 0.12, str(v))
    c.segment((at(1), BASE), (at(5), BASE), color="ink", width=1.0)
    mid(c, at(3), 0.07, "mean of the answers from 1 to 5")
    for k, (name, a, b) in enumerate(rows()):
        y = BASE + STEP * (k + 0.5)
        words(c, X0 - 0.06, y, name, pos="left")
        c.segment((at(1), y), (at(min(a, b)), y), color=tint("muted", 0.75), width=0.4, dash="dotted")
        c.segment((at(a), y), (at(b), y), color="muted", width=1.6)
        box(c, at(b) - 0.045, y - 0.045, at(b) + 0.045, y + 0.045, fill="white", width=1.1)
        c.circle((at(a), y), 0.05, color="ink", width=0.8, fill=tint("series1", 0.1))
