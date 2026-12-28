"""L5, Chapter 5, fig:l5-05-summary (summary.md). From a look to a name with a step of the scale."""

from _l5_05 import CODE, head, label, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
BOXES = [("Look", ["a list", "of marks"]), ("Ask", ["key, guide,", "app"]), ("Check", ["place, season,", "look-alikes"]), ("Say", ["rank", "and step"])]
STAIRS = [("0", ["not known"]), ("1", ["a guess"]), ("2", ["probable,", "one mark"]), ("3", ["sure, two marks,", "no look-alike left"])]


@figure("l5-05-summary", size=(W, H), aspect="equal",
        alt="A row of four boxes with arrows. Look: a list of marks. Ask: key, guide, app. Check: place, season, look-alikes. Say: rank and step. Below stands a staircase with "
            "four steps: 0 not known, 1 a guess, 2 probable, one mark, 3 sure, two marks and no look-alike left.")
def summary(c):
    c.view(0, W, 0, H)
    wide, gap = 1.12, (W - 4 * 1.12 - 0.04) / 3
    for i, (name, words) in enumerate(BOXES):
        x0 = 0.02 + i * (wide + gap)
        label(c, x0, x0 + wide, H - 0.88, H - 0.03, r=0.07, color="accent" if i == 3 else "ink", width=1.8 if i == 3 else 0.9)
        head(c, x0 + wide / 2, H - 0.19, name)
        for k, s in enumerate(words):
            say(c, x0 + wide / 2, H - 0.44 - 0.19 * k, s)
        if i:
            c.arrow((x0 - gap + 0.03, H - 0.45), (x0 - 0.02, H - 0.45), width=1.4)
    xs = [0.10, 1.05, 2.0, 3.13, W - 0.05]
    for i, (n, words) in enumerate(STAIRS):
        x0, x1, top = xs[i], xs[i + 1], 0.66 + 0.42 * i
        c.polygon([(x0, 0.04), (x1, 0.04), (x1, top), (x0, top)], fill=tint("muted", 0.92 - 0.10 * i), color="ink", width=1.1)
        c.circle((x0 + 0.20, top - 0.20), 0.125, fill="white", color="ink", width=1.0)
        say(c, x0 + 0.20, top - 0.20, r"\textbf{" + n + "}")
        for k, s in enumerate(words):
            say(c, (x0 + x1) / 2, 0.17 + 0.19 * (len(words) - 1 - k), s) if i < 2 else say(c, (x0 + x1) / 2, top - 0.50 - 0.19 * k, s)
