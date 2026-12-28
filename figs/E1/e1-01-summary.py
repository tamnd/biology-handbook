"""E1, Chapter 1, fig:e1-01-summary. Three questions that decide if a change is evolution. Our own drawing."""

from _e1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [("Is it a change in a population?", "one body in one life"),
        ("Is the difference inherited?", "food, light or season"),
        ("Do the shares change over generations?", "no evolution seen")]


@figure("e1-01-summary", size=(w(1), 3.1),
        alt="A chart with three question boxes from top to bottom. Is it a change in a population? No leads to one body"
            " in one life. Is the difference inherited? No leads to food, light or season. Do the shares change over"
            " generations? No leads to no evolution seen. Yes from the last box leads down to a red box with the"
            " word evolution.")
def summary(c):
    c.view(-0.1, 11.0, -0.1, 5.7)
    for k, (q, no) in enumerate(ROWS):
        y = 5.2 - 1.6 * k
        c.rounded_rect(0, y - 0.38, 6.3, y + 0.38, 0.15, color="ink", width=0.9, fill="white")
        c.text((3.15, y), q, pos="center")
        c.arrow((6.35, y), (7.25, y), color="ink", width=1.0)
        c.text((6.75, y + 0.28), "no", pos="center", color="mutedtext")
        c.text((7.35, y), no, pos="right")
        c.arrow((3.15, y - 0.42), (3.15, y - 1.18), color="ink", width=1.0)
        c.text((3.3, y - 0.78), "yes", pos="right", color="mutedtext")
    c.rounded_rect(1.6, 0.02, 4.7, 0.78, 0.15, color="accent", width=1.2, fill=tint("accent", 0.88))
    c.text((3.15, 0.4), "evolution", pos="center", color="accent")
