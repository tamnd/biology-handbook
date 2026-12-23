"""G1, Chapter 16, fig:chapter-map. The six stops of the chapter: two for the claim, two for the genetics that
defeats it, and two for the history. Not to scale.
"""

from _g1_16 import CODE, person, w  # noqa: F401
from bhb.figlib import figure, tint


def claim_icon(c, x, y):
    for dx in (-0.3, 0.0, 0.3):
        person(c, x + dx, y - 0.05, s=0.12, fill="white")
    c.arrow((x - 0.15, y + 0.5), (x - 0.15, y + 0.2), color="muted", width=0.8)
    c.arrow((x + 0.15, y - 0.4), (x + 0.15, y - 0.1), color="muted", width=0.8)


def tokens_icon(c, x, y):
    for dy in (0.28, 0.0, -0.28):
        c.rounded_rect(x - 0.52, y + dy - 0.06, x - 0.3, y + dy + 0.06, 0.03, color="ink", width=0.9)
        c.arrow((x - 0.28, y + dy), (x + 0.2, y), color="muted", width=0.7)
    c.polygon([(x + 0.25, y - 0.22), (x + 0.45, y - 0.22), (x + 0.45, y + 0.3), (x + 0.25, y + 0.3)],
              color="ink", width=0.9, fill=tint("ink", 0.5))


def hidden_icon(c, x, y):
    for i in range(3):
        for j in range(3):
            px, py = x - 0.3 + i * 0.3, y - 0.3 + j * 0.3
            if (i, j) == (1, 1):
                c.point((px, py), color="ink", r=2.0)
                c.circle((px, py), 0.12, color="ink", width=0.8)
            elif (i, j) in {(0, 2), (2, 0), (2, 2), (0, 0)}:
                c.point((px, py), color=tint("accent", 0.15), r=1.7)
            else:
                c.point((px, py), color=tint("ink", 0.55), r=1.2)


def slow_icon(c, x, y):
    pts = [(x - 0.45 + 0.9 * i / 20, y + 0.35 / (1 + 6 * (i / 20))) for i in range(21)]
    c.spline(pts, color="ink", width=1.2)
    c.segment((x - 0.5, y - 0.1), (x + 0.5, y - 0.1), color="muted", width=0.6)


def gavel_icon(c, x, y):
    c.polygon([(x - 0.35, y + 0.05), (x + 0.05, y + 0.05), (x + 0.05, y + 0.28), (x - 0.35, y + 0.28)],
              color="ink", width=0.9, fill=tint("ink", 0.5))
    c.segment((x - 0.15, y + 0.17), (x + 0.4, y - 0.3), color="ink", width=1.5)
    c.segment((x - 0.4, y - 0.35), (x + 0.3, y - 0.35), color="ink", width=1.2)


def wheat_icon(c, x, y):
    c.segment((x - 0.2, y - 0.4), (x - 0.05, y + 0.1), color="muted", width=1.0)
    c.segment((x - 0.05, y + 0.1), (x - 0.12, y + 0.4), color="muted", width=1.0)
    c.segment((x + 0.2, y - 0.4), (x + 0.2, y + 0.4), color="muted", width=1.0, dash="dashed")
    c.segment((x - 0.35, y - 0.4), (x + 0.4, y - 0.4), color="muted", width=0.8)


STOPS = [
    (1.0, claim_icon, ["What eugenics", "claimed"]),
    (3.0, tokens_icon, ["Traits are", "not tokens"]),
    (5.0, hidden_icon, ["Most copies", "are hidden"]),
    (7.0, slow_icon, ["Selection", "is slow"]),
    (9.0, gavel_icon, ["Sterilisation in", "the United States"]),
    (11.0, wheat_icon, ["Germany,", "and Lysenko"]),
]


@figure("g1-16-chapter-map", size=(w(0.9), 2.6), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. What eugenics claimed: two arrows, one up"
            " and one down, over a crowd. Traits are not tokens: many small genes and a block feeding one trait. Most"
            " copies are hidden: a grid with one dot ringed and several shaded. Selection is slow: a line that falls"
            " very gently. Sterilisation in the United States: a gavel. Germany, and Lysenko: a broken field of wheat."
            " The first two stops are the claim, the next two the genetics, the last two the history.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
    c.brace((2.0, 1.7), (4.0, 1.7), "the claim", math=False)
    c.brace((6.0, 1.7), (8.0, 1.7), "the genetics", math=False)
    c.brace((10.0, 1.7), (12.0, 1.7), "the history", math=False)
