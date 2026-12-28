"""E1, Chapter 8, fig:e1-08-gull-test (04-change-the-trait.md). The share of hidden gull eggs that predators took.
Data: Tinbergen and others 1962, ref tinbergen1962: 39 of 60 eggs with a shell at 5 cm and 13 of 60 without; 63, 48
and 32 of 150 eggs with a shell at 15, 100 and 200 cm."""

from _e1_08 import CODE, bars, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2
W, H = 2.55, 2.45
BOX = (0.4, 0.5, 2.5, 2.1)


@figure("e1-08-gull-test", size=(w(1), 2.85), panels=PANELS, cols=2,
        alt="Two bar charts of the share of eggs taken, in percent. Left: 65 with a shell at 5 cm and 22 without a"
            " shell. Right: 42, 32 and 21 with a shell at 15, 100 and 200 cm.")
def gull_test(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
    bars(a, BOX, 80, 20, [(["shell at 5 cm"], 100 * 39 / 60, "65", "accent"), (["no shell"], 100 * 13 / 60, "22", "white")],
         "eggs taken (percent)", width=0.55)
    a.caption = "is there a shell?"
    bars(b, BOX, 80, 20, [(["15 cm"], 100 * 63 / 150, "42", "accent"), (["100 cm"], 100 * 48 / 150, "32", "accent"),
                          (["200 cm"], 100 * 32 / 150, "21", "accent")], "eggs taken (percent)")
    b.caption = "how far away is the shell?"
