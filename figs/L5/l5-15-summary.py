"""L5, Chapter 15, fig:l5-15-summary (summary.md). The way of a record in four boxes, and the rule for a place."""

from _l5_15 import CODE, PALE, head, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 1.75
BOXES = [("Write", ["what, where,", "when, who,", "evidence"]), ("Send", ["a second", "pair of eyes"]), ("Use", ["read radius", "and day"]), ("Keep", ["paper, plain file,", "another house"])]


@figure("l5-15-summary", size=(W, H), aspect="equal",
        alt="A row of four boxes with arrows. Write: what, where, when, who, evidence. Send: a second pair of eyes. Use: read the radius and the day. Keep: paper, plain file, "
            "another house. Below the row a band with the words: blur the copy, keep the exact page.")
def summary(c):
    c.view(0, W, 0, H)
    wide, gap = 1.13, (W - 4 * 1.13 - 0.04) / 3
    for i, (name, words) in enumerate(BOXES):
        x0 = 0.02 + i * (wide + gap)
        c.rounded_rect(x0, H - 1.05, x0 + wide, H - 0.03, 0.07, color="accent" if i == 0 else "ink", width=1.8 if i == 0 else 0.9, fill="white")
        head(c, x0 + wide / 2, H - 0.19, name)
        for k, s in enumerate(words):
            say(c, x0 + wide / 2, H - 0.45 - 0.19 * k, s)
        if i:
            c.arrow((x0 - gap + 0.03, H - 0.54), (x0 - 0.02, H - 0.54), width=1.4)
    c.rounded_rect(0.02, 0.08, W - 0.02, 0.48, 0.07, color="ink", width=0.9, fill=PALE)
    say(c, W / 2, 0.28, "blur the copy, keep the exact page")
