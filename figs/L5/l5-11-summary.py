"""L5, Chapter 11, fig:l5-11-summary (summary.md). From the dip to a list, and what the list is good for."""

from _l5_11 import CODE, head, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
BOXES = [("Dip", ["15 seconds,", "one place"]), ("Tray", ["in the shade,", "5 minutes"]), ("Name", ["breathing,", "a key"]), ("Return", ["same place,", "10 min at most"])]


@figure("l5-11-summary", size=(W, H), aspect="equal",
        alt="A diagram. In the top row four boxes joined by arrows: dip, with 15 seconds in one place; tray, with shade and 5 minutes; name, with breathing and a key; return, with"
            " the same place and 10 minutes at most. Below, an arrow leads from name to a red box: a list with how sure. From it arrows lead to two boxes: a score, to compare and not"
            " to prove safety; and clean and dry before the next pond.")
def summary(c):
    c.view(0, W, 0, H)
    wide = 1.12
    gap = (W - 4 * wide - 0.04) / 3
    for i, (name, words) in enumerate(BOXES):
        x0 = 0.02 + i * (wide + gap)
        c.rounded_rect(x0, H - 0.88, x0 + wide, H - 0.03, 0.07, color="ink", width=0.9, fill="white")
        head(c, x0 + wide / 2, H - 0.19, name)
        for k, s in enumerate(words):
            say(c, x0 + wide / 2, H - 0.44 - 0.19 * k, s)
        if i:
            c.arrow((x0 - gap + 0.02, H - 0.45), (x0 - 0.02, H - 0.45), width=1.4)
    x = 0.02 + 2 * (wide + gap) + wide / 2
    c.rounded_rect(x - 1.15, 1.16, x + 1.15, 1.70, 0.07, color="accent", width=1.8, fill="white")
    head(c, x, 1.54, "A list")
    say(c, x, 1.32, "each name with 1, 2 or 3")
    c.arrow((x, H - 0.90), (x, 1.73), width=1.4)
    for x0, x1, name, words, a in ((0.02, 2.55, "A score", ["compares like samples,", "says nothing about germs"], x - 0.75),
                                   (2.76, W - 0.02, "Check, clean, dry", ["before the next pond,", "boots, net and tray"], x + 0.40)):
        c.rounded_rect(x0, 0.03, x1, 0.84, 0.07, color="ink", width=0.9, fill="white")
        m = (x0 + x1) / 2
        head(c, m, 0.68, name)
        for k, s in enumerate(words):
            say(c, m, 0.43 - 0.19 * k, s)
        c.arrow((a, 1.14), (a - 0.12 if x0 < 1 else a, 0.87), width=1.4)
