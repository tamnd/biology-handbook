"""F7, Chapter 4, fig:f7-04-five-questions. The strip of the five questions."""

from _f7_04 import CODE, GLASS, PAPER, SHADE, WOOD, box, card, drop, inch, lines, person  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 5
W, STEP = 0.98, 1.06


def what(c, x, y):
    box(c, x - 0.4, y - 0.08, x - 0.2, y + 0.3, fill=tint("accent", 0.4))
    box(c, x - 0.35, y + 0.3, x - 0.25, y + 0.35, fill="ink", width=0.5)
    c.rounded_rect(x - 0.05, y - 0.08, x + 0.38, y + 0.18, 0.04, fill=SHADE, color="ink", width=1.0)
    c.segment((x - 0.1, y + 0.18), (x + 0.43, y + 0.18), color="ink", width=1.8)
    for u in (0.06, 0.17, 0.28):
        c.spline([(x + u, y + 0.25), (x + u + 0.035, y + 0.31), (x + u - 0.02, y + 0.38), (x + u + 0.02, y + 0.44)], color="muted", width=1.1)
    c.spline([(x - 0.34, y - 0.3), (x - 0.1, y - 0.23), (x + 0.2, y - 0.25), (x + 0.36, y - 0.32), (x + 0.1, y - 0.4), (x - 0.22, y - 0.38)],
             closed=True, fill="#9CC3E0", color="ink", width=0.9)


def who(c, x, y):
    person(c, (x - 0.17, y - 0.42), 0.88, arm=-65)
    person(c, (x + 0.24, y - 0.42), 0.5, arm=-55)


def balance(c, x, y):
    c.segment((x, y - 0.38), (x, y + 0.32), color="ink", width=1.6)
    c.segment((x - 0.16, y - 0.38), (x + 0.16, y - 0.38), color="ink", width=1.8)
    a, b = (x - 0.3, y + 0.2), (x + 0.3, y + 0.38)
    c.segment(a, b, color="ink", width=1.4)
    c.circle((x, y + 0.29), 0.035, fill="ink", color="ink", width=0.4)
    for (u, v), r in ((a, 0.09), (b, 0.055)):
        for d in (-0.13, 0.13):
            c.segment((u, v), (u + d, v - 0.3), color="ink", width=0.7)
        c.path([(u - 0.15, v - 0.3), (u + 0.15, v - 0.3), (u + 0.07, v - 0.37), (u - 0.07, v - 0.37)], closed=True, fill=SHADE, color="ink", width=0.9)
        c.circle((u, v - 0.3 + r), r, fill="accent", color="ink", width=0.7)


def do(c, x, y):
    box(c, x - 0.4, y - 0.1, x + 0.0, y + 0.42, fill=GLASS)
    c.polygon([(x + 0.0, y - 0.1), (x + 0.0, y + 0.42), (x + 0.17, y + 0.33), (x + 0.17, y - 0.19)], fill="white", color="ink", width=0.9)
    c.arrow((x - 0.32, y + 0.16), (x - 0.06, y + 0.16), color="accent", width=1.2)
    box(c, x + 0.02, y - 0.42, x + 0.36, y - 0.25, fill="white")
    c.segment((x + 0.13, y - 0.335), (x + 0.25, y - 0.335), color="ink", width=2.4)
    c.arc((x + 0.19, y - 0.26), 0.19, 0, 180, color="accent", width=1.4)


def again(c, x, y):
    box(c, x - 0.3, y - 0.2, x + 0.3, y + 0.36, fill=PAPER)
    box(c, x - 0.3, y + 0.24, x + 0.3, y + 0.36, fill="accent", width=0.8)
    for i in range(4):
        for j in range(3):
            on = (i, j) == (2, 1)
            box(c, x - 0.24 + 0.13 * i, y + 0.12 - 0.13 * j, x - 0.15 + 0.13 * i, y + 0.2 - 0.13 * j, fill="ink" if on else SHADE, color="ink" if on else "muted", width=0.4)


STOPS = [("1", "what?", what), ("2", "who?", who), ("3", "how likely,|how bad?", balance), ("4", "what we do", do), ("5", "again", again)]


@figure(
    "f7-04-five-questions",
    size=(5.29, 1.95),
    alt=(
        "A strip of five panels. Panel 1, what: a battery, a hot pot and a puddle. Panel 2, who: a large and a small "
        "person. Panel 3, how likely and how bad: a balance with two pans. Panel 4, what we do: an open window and a "
        "closed switch with a lid over it. Panel 5, again: a calendar page with an arrow that leads back to the start."
    ))
def five_questions(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x = k * STEP
        card(c, x - W / 2, -0.62, x + W / 2, 0.72)
        c.text((x - W / 2 + 0.11, 0.6), r"\textbf{" + n + "}")
        icon(c, x, 0)
        lines(c, (x, -0.8), words, pos="below", gap=0) if "|" in words else c.text((x, -0.8), r"\strut " + words, pos="below", gap=0)
    e = 4 * STEP
    c.path([(e, -0.24), (e, -0.7), (0, -0.7), (0, -0.62)], color="accent", width=1.3, arrow="->")
