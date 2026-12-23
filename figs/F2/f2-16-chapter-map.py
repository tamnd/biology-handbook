"""F2, Chapter 16, fig:chapter-map. The path of the chapter: from the move of electrons to the metals of life."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    ("Two half-stories", "one loses, one gains"),
    ("The oxidation number", "a count of electrons"),
    ("Oxidising and\nreducing agents", "who gives, who takes"),
    ("Half-reactions", "split and add"),
    ("The pull on electrons", "potential and the series"),
    ("The metals of life", "iron, haem and breath"),
]


@figure("f2-16-chapter-map", size=(w(0.95), 3.0), aspect="auto",
        alt="A path with six stops, left to right on a rising line. Two half-stories, one substance loses electrons"
            " and one gains. The oxidation number, a count of electrons on an atom. Oxidising and reducing agents, who"
            " gives and who takes. Half-reactions, split the reaction and add the halves. The pull on electrons, cell"
            " potential and the electrochemical series. The metals of life, the iron of haem and of breathing. The"
            " last stop is drawn a little larger.")
def chapter_map(c):
    xs = [0.9, 2.7, 4.5, 6.3, 8.1, 9.6]
    ys = [0.8, 1.1, 1.4, 1.7, 2.0, 2.4]
    for i in range(len(xs) - 1):
        c.path([(xs[i] + 0.2, ys[i] + 0.15), (xs[i + 1] - 0.2, ys[i + 1] + 0.15)], color="muted", width=0.8)
    for i, (x, y) in enumerate(zip(xs, ys)):
        r = 0.2 if i < len(xs) - 1 else 0.28
        col = "accent" if i == len(xs) - 1 else "ink"
        c.circle((x, y + 0.15), r, color=col, width=1.1, fill="light")
        c.text((x, y + 0.15), str(i + 1), pos="center", size="footnotesize", color=col)
        title = STOPS[i][0].replace("\n", " ")
        c.text((x, y - 0.22), title, pos="below", size="footnotesize", color="ink")
