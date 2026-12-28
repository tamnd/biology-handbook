"""F12, Chapter 14, fig:f12-14-hundred (04-medicines-one-hundred-people.md). One hundred people from the simulation `hundred` (made-up numbers)."""

import csv
from pathlib import Path

from _f12_14 import PALE, pawn, say, w
from bhb.figlib import figure

W, H = w(1), 3.40
ROWS = [r for r in (Path(__file__).resolve().parents[2] / "sims/F12/hundred/out/people.csv").read_text().splitlines() if not r.startswith("#")]
PEOPLE = [(r["ill_without_medicine"] == "yes", r["ill_with_medicine"] == "yes", r["side_effect"] == "yes") for r in csv.DictReader(ROWS)]
KIND = ["ill" if m else "helped" if o else "side" if s else "well" for o, m, s in PEOPLE]
assert [KIND.count(k) for k in ("well", "ill", "helped", "side")] == [94, 3, 1, 2]
LOOK = {"well": {"fill": PALE, "color": "muted"}, "ill": {"fill": "ink"}, "helped": {"fill": "accent", "ring": "red"}, "side": {"fill": PALE, "color": "muted", "cross": True}}


@figure("f12-14-hundred", size=(W, H), aspect="equal",
        alt="One hundred small people in ten rows of ten. Ninety-four are light and stay well with or without the medicine. Three are dark: they fall ill in both cases. "
            "One is red and stands in a ring: they stay well because of the medicine. Two have a cross: they have a side effect. Beside them stand the four counts, 94, 3, 1 and 2.")
def draw(c):
    c.view(0, W, 0, H)
    for i, k in sorted(enumerate(KIND), key=lambda t: t[1] == "helped"):
        pawn(c, 0.18 + 0.315 * (i % 10), H - 0.29 - 0.335 * (i // 10), 0.235, **LOOK[k])
    x = 3.52
    for y, k, n, words in ((2.86, "well", 94, ("stay well", "either way")), (2.06, "ill", 3, ("fall ill", "either way")), (1.26, "helped", 1, ("stays well through", "the medicine")),
                           (0.46, "side", 2, ("have a", "side effect"))):
        pawn(c, x, y - 0.15, 0.30, **LOOK[k])
        c.text((x + 0.24, y), r"\strut\textbf{" + str(n) + "}", pos="right")
        say(c, x + 0.50, y + 0.09, words[0], pos="right")
        say(c, x + 0.50, y - 0.09, words[1], pos="right")
