"""F9, Chapter 9, the summary: what was claimed, what was wrong with it, what was done, and who answered."""

from _f9_09 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [
    ("the claim", ("one factor passes down poverty,", "illness and bad conduct"), "ink"),
    ("the evidence", ("labels, hearsay, a wrong father,", "a study held back from print"), "ink"),
    ("the harm", ("over 60,000 people sterilised in America,", "about 400,000 in Germany"), "accent"),
    ("the answers", ("Firmin 1885, Heron 1913, Boas 1916,", "Penrose from 1931, and the people harmed"), "ink"),
]


@figure("f9-09-summary", size=(w(1), 3.1), aspect="equal",
        alt="Four rows, from top to bottom. The claim: one factor passes down poverty, illness and bad conduct. The "
            "evidence: labels, hearsay, a wrong father, a study held back from print. The harm: over 60,000 people "
            "sterilised in America, about 400,000 in Germany. The answers: Firmin 1885, Heron 1913, Boas 1916, Penrose "
            "from 1931, and the people harmed.")
def summary(c):
    ht, gap = 1.25, 0.25
    for i, (head, lines, color) in enumerate(ROWS):
        y0 = -i * (ht + gap)
        c.region([(0, y0), (2.7, y0), (2.7, y0 + ht), (0, y0 + ht)], color="accent", k=0.86)
        c.polygon([(0, y0), (10.6, y0), (10.6, y0 + ht), (0, y0 + ht)], color="accent" if color == "accent" else "muted",
                  width=1.2 if color == "accent" else 0.9)
        c.text((1.35, y0 + ht / 2), "\\strut " + head, pos="center", size="footnotesize", math=False)
        words(c, 3.0, y0 + ht / 2, lines, pos="right")
