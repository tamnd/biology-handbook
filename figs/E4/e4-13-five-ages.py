"""E4, Chapter 13, fig:e4-13-five-ages (07-amber-and-the-first-flowers.md). Five ages of the flowering plants from the same genes. Data: Clark and Donoghue 2025, results."""

from _e4_13 import CODE, CRETA, JURA, PERM, TRIAS, box, periods, say, ticks, tint, w, when  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.45
at = when(1.95, 5.2, 300, 90)
RUNS = [(["pollen with three", "furrows"], 130.5, 129.4), (["first accepted", "pollen"], 155.3, 145.0), (["doubtful leaf,", "Jurassic"], 174.7, 163.5),
        (["doubtful pollen,", "Triassic"], 250.6, 201.9), (["oldest relatives", "of the conifers"], 288.4, 226.9)]


@figure("e4-13-five-ages", size=(W, H), aspect="equal",
        alt="Five bars on a scale of time from 300 to 90 million years ago: 131 to 129, 155 to 145, 175 to 164, 251 to 202 and 288 to 227. On the left the fossil that set the oldest age allowed. A dashed line at 126.")
def ages(c):
    c.view(0, W, 0, H)
    periods(c, at, 0.45, 3.0, [("Permian", 298.9, 251.9, PERM), ("Triassic", 251.9, 201.4, TRIAS), ("Jurassic", 201.4, 143.1, JURA), ("Cretaceous", 143.1, 90, CRETA)], 3.14)
    say(c, 0.05, 3.32, "the limit came from", pos="right")
    for k, (words, a, b) in enumerate(RUNS):
        y = 2.72 - 0.5 * k
        say(c, 0.05, y + 0.08, words, pos="right")
        box(c, at(a), at(b), y - 0.08, y + 0.08, tint("accent", 0.2), "ink", 0.8)
        words = f"{int(a + 0.5)} to {int(b + 0.5)}"
        say(c, at(a) - 0.05 if k < 3 else at(b) + 0.05, y, words, pos="left" if k < 3 else "right")
    c.segment((at(125.9), 0.45), (at(125.9), 3.0), color="ink", width=1.0, dash="dashed")
    ticks(c, at, 0.45, [300, 250, 200, 150, 100], words_y=0.09)
