"""F9, Chapter 8, fig:f9-08-first-word. Counts per minute per mg of protein with radioactive phenylalanine and different
RNAs, from table 6 of nirenberg1961."""

from _f9_08 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [("No RNA", 44), ("Only U", 39800), ("Only A", 50), ("Only C", 38), ("Only I", 57), ("A and U mixed", 53),
        ("Stopped at once", 17)]
LEFT, SCALE = 3.4, 9.6 / 40000


@figure("f9-08-first-word", size=(w(1), 2.3), aspect="equal",
        alt="A bar chart with seven level bars: no RNA 44, U only 39,800, A only 50, C only 38, I only 57, A and U mixed 53,"
            " stopped at once 17. Only the red bar for U only can be seen as a bar.")
def first_word(c):
    c.view(0, 15.87, 0, 6.9)
    for v in (0, 10000, 20000, 30000, 40000):
        x = LEFT + SCALE * v
        c.segment((x, 1.3), (x, 6.55), color="light" if v else "ink", width=0.7 if v else 1.1)
        c.text((x, 0.98), f"{v:,}", pos="center", size="footnotesize", color="ink")
    words(c, LEFT + 4.8, 0.35, ["Counts per minute for each mg of protein"], color="ink")
    for k, (name, v) in enumerate(ROWS):
        y = 6.15 - 0.72 * k
        c.text((LEFT - 0.2, y), "\\strut " + name, pos="left", size="footnotesize", color="ink")
        rect(c, LEFT, y - 0.22, LEFT + SCALE * v, y + 0.22, fill="accent" if v > 1000 else "ink",
             color="ink" if v > 1000 else "ink", width=0.6)
        c.text((LEFT + SCALE * v + 0.15, y), f"{v:,}", pos="right", size="footnotesize", color="ink")
