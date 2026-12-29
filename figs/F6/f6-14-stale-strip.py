"""F6, Chapter 14, fig:f6-14-stale-strip (section 5). Four presses of a key, with the page and the memory after each."""

from _f6_14 import HOLE, box, code, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.45
STATES = [((1, 0, 0), (3900, 3950, 3400), None), ((1, 2, 0), (3750, 3800, 3250), None), ((1, 3, 0), (3600, 3650, 3100), None), ((1, 3, 4), (3600, 3650, 3100), "3450.0 g")]
WORDS = ["cell 1", "cell 2", "cell 2 again", "cell 3"]


@figure("f6-14-stale-strip", size=(W, H), aspect="equal",
        alt="Four panels. After cell 1 the memory holds 3900, 3950, 3400. After cell 2 it holds 3750, 3800, 3250. After "
            "cell 2 again it holds 3600, 3650, 3100, and the page shows 3 in the place of 2. After cell 3 the page "
            "shows 1, 3, 4 and the output 3450.0 g.")
def stale_strip(c):
    c.view(0, W, 0, H)
    mass = [3900, 3950, 3400]
    for i, (numbers, memory, out) in enumerate(STATES):
        if i in (1, 2):
            mass = [v - 150 for v in mass]
        assert tuple(mass) == memory
        x = 0.03 + 1.325 * i
        head(c, x + 0.62, 3.30, WORDS[i])
        for j, words in enumerate(("mass=...", "mass-150", "mean")):
            y = 3.06 - 0.31 * j
            fresh = numbers[j] == max(numbers)
            code(c, x + 0.29, y - 0.12, "[" + (str(numbers[j]) if numbers[j] else "~") + "]", pos="left", color="accent" if fresh else "ink")
            box(c, x + 0.32, y - 0.24, 0.88, 0.24, "", color="accent" if fresh else "ink", width=1.4 if fresh else 0.8)
            code(c, x + 0.37, y - 0.12, words, pos="right")
        if out:
            c.polygon([(x + 0.32, 1.92), (x + 1.20, 1.92), (x + 1.20, 2.14), (x + 0.32, 2.14)], fill=HOLE, color=None)
            code(c, x + 0.37, 2.03, out, pos="right")
        c.arrow((x + 0.76, 1.82), (x + 0.76, 1.54), width=1.2)
        code(c, x + 0.76, 1.38, "mass")
        for j, v in enumerate(memory):
            box(c, x + 0.44, 0.98 - 0.27 * j, 0.64, 0.27, str(v))
    say(c, W / 2, 0.16, "in the memory after each run")
