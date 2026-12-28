"""F3, Chapter 2, fig:f3-02-chapter-map. The six stops of the chapter on one arrow."""

from _f3_kit import CODE, inch, lines, model  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-chapter-map",
    size=(5.02, 1.2),
    alt="A straight arrow pointing right with six stops marked on it, each a dot with a short title below."
    " The stops, left to right: the shorthand of chemists; reading the line; double bonds and rings; the"
    " other atoms; the third dimension; from the line to the model. A line above the arrow reads: each"
    " stop adds one thing a drawing can show.")
def draw_chapter_map(c):
    inch(c)
    titles = (
        "the|shorthand|of chemists",
        "reading|the line",
        "double|bonds|and rings",
        "the other|atoms",
        "the third|dimension",
        "from the|line to|the model",
    )
    c.arrow((0, 0), (5.0, 0), color="muted", width=1.6)
    for i, words in enumerate(titles):
        x = 0.4 + 0.82 * i
        c.point((x, 0), color="accent" if i == 5 else "ink", r=3.2)
        lines(c, (x, -0.1), words, pos="below", gap=0)
    c.text((2.45, 0.18), "each stop adds one thing a drawing can show", pos="center", color="muted")
