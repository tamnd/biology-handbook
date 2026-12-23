"""F3, Chapter 2, fig:chapter-map. The path of the chapter: from the plainest drawing, a line, to the full shape of
a molecule in space. Each stop adds one thing that a drawing can show. Not to scale.
"""

from _f3_02 import w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (0.0, ["The shorthand", "of chemists"]),
    (2.2, ["Reading", "the line"]),
    (4.4, ["Double bonds", "and rings"]),
    (6.6, ["The other", "atoms"]),
    (8.8, ["The third", "dimension"]),
    (11.0, ["From the line", "to the model"]),
]


@figure("f3-02-chapter-map", size=(w(0.95), 1.9), aspect="auto",
        alt="A path with six stops, left to right, joined by an arrow. The shorthand of chemists. Reading the line."
            " Double bonds and rings. The other atoms. The third dimension. From the line to the model. A label under"
            " the arrow reads: each stop adds one thing a drawing can show, from the plain frame to the full shape.")
def chapter_map(c):
    c.path([(-0.4, 0), (11.5, 0)], color="muted", width=1.2, arrow="->")
    for x, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        for k, line in enumerate(title):
            c.text((x, -0.30 - 0.40 * k), line, pos="below", size="footnotesize")
    c.text((5.5, 0.95), "each stop adds one thing a drawing can show", pos="above", size="footnotesize",
           color="mutedtext")
