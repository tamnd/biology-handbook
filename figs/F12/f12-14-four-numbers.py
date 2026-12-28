"""F12, Chapter 14, fig:f12-14-four-numbers (04-medicines-one-hundred-people.md). The four numbers of the trial of Zaman and others 2010."""

import csv
from pathlib import Path

from _f12_14 import FAINT, PALE, SHADE, box, head, say, w
from bhb.figlib import figure

W, H = w(1), 2.05
ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data/F12/rotavirus-trial/extract/rotavirus-trial.csv").open()))[:2]
N = {r["group"]: (int(r["babies_with_it"]), int(r["babies"])) for r in ROWS}
assert N == {"vaccine": (38, 991), "placebo": (71, 978)}


@figure("f12-14-four-numbers", size=(W, H), aspect="equal",
        alt="A table with two rows and two columns, drawn as four boxes. Vaccine: 38 babies badly ill, 991 babies in all. Placebo: 71 badly ill, 978 in all. "
            "To the right of each row stands a block of one hundred small dots: 4 are dark red in the vaccine row and 7 in the placebo row.")
def draw(c):
    c.view(0, W, 0, H)
    head(c, 1.22, H - 0.13, "badly ill")
    head(c, 2.12, H - 0.13, "babies in all")
    head(c, 4.05, H - 0.13, "out of 100")
    for y, name in ((1.35, "vaccine"), (0.47, "placebo")):
        ill, everyone = N[name]
        head(c, 0.70, y, name, pos="left")
        c.polygon(box(0.82, y - 0.30, 1.62, y + 0.30), fill=SHADE, color="ink", width=0.9)
        c.polygon(box(1.70, y - 0.30, 2.54, y + 0.30), fill=FAINT, color="ink", width=0.9)
        say(c, 1.22, y, str(ill))
        say(c, 2.12, y, str(everyone))
        c.arrow((2.62, y), (2.90, y), color="ink", width=1.4)
        k = round(100 * ill / everyone)
        assert k == {"vaccine": 4, "placebo": 7}[name]
        for i in range(100):
            u, v = i // 5, i % 5
            c.circle((3.05 + 0.098 * u, y + 0.24 - 0.12 * v), 0.036, fill="accent" if i < k else PALE, color=None)
        say(c, 5.02, y, str(k), pos="right", color="accent")
