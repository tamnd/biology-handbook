"""F6, Chapter 9, fig:f6-09-same-average (04-add-chances-not-scores.md). Two made-up reads of ten letters with the mean score 20."""

from _f6_09 import DOUBT, cell, chance, code, cup, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.20
S = 0.27
READS = (("A", "GATTACAGAT", [20] * 10), ("B", "GATTACAGAT", [22] * 6 + [2] + [22] * 3))


@figure("f6-09-same-average", size=(W, H), aspect="equal",
        alt="Two made-up reads of ten letters, one above the other. Read A has the score 20 under each letter, and a tiny red square on each. Read B has the score 22 under nine letters and the score 2 under the seventh, which has a large red square on it. "
            "For both the mean score is 20. On the right two cups with a mark for one wrong letter: the cup of read A holds 0.10, the cup of read B holds 0.69.")
def average(c):
    c.view(0, W, 0, H)
    say(c, 3.66, 3.02, "mean score")
    say(c, 4.72, 3.02, "wrong letters", color="accent")
    for (name, letters, scores), y in zip(READS, (2.08, 0.62)):
        assert sum(scores) == 200
        head(c, 0.12, y, name)
        for k, (l, s) in enumerate(zip(letters, scores)):
            x = 0.42 + (k + 0.5) * S
            cell(c, x, y, S, l)
            code(c, x, y - 0.26, str(s))
            side = 0.52 * chance(s) ** 0.5  # the area is the chance
            c.polygon([(x - side / 2, y + 0.18), (x + side / 2, y + 0.18), (x + side / 2, y + 0.18 + side), (x - side / 2, y + 0.18 + side)], fill=DOUBT, color="accent", width=0.6)
        total = sum(chance(s) for s in scores)
        code(c, 3.66, y, "20")
        cup(c, 4.60, y - 0.30, 0.56, 0.62, total)
        c.segment((4.34, y + 0.32), (4.86, y + 0.32), color="ink", width=0.8, dash="dashed")
        say(c, 4.92, y + 0.32, "1", pos="right")
        say(c, 4.92, y - 0.12, f"{total:.2f}", pos="right", color="accent")
    c.segment((0.06, 1.42), (W - 0.06, 1.42), color="light", width=0.6)
