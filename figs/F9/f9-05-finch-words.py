"""F9, Chapter 5, fig:f9-05-finch-words. Darwin's words about the finches by date (Sulloway 1982)."""

from _f9_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

U = 0.56                                   # units of the drawing for one year
NOTES = [(1835.75, 5, "five weeks on the islands"), (1836.5, 4, "a note on mockingbirds"), (1837.03, 3, "Gould's talk"),
         (1839.4, 2, "the beaks form a series"), (1845.6, 1, "the sentence"), (1859.9, 1, "the Origin")]


def at(year):
    return 0.45 + U * (year - 1835)


@figure("f9-05-finch-words", size=(w(1), 2.2), aspect="equal",
        alt="A time line from 1835 to 1860 with equal steps of five years. A mark in 1835 stands for five weeks on the"
            " islands. Dots follow: 1836 a note on mockingbirds, 1837 Gould's talk, 1839 the beaks form a series, 1845"
            " the sentence, 1859 the Origin. A bracket from 1835 to 1845 reads ten years.")
def finch_words(c):
    c.view(0, 15.87, -4.4, 2.2)
    c.segment((at(1835), 0), (at(1861), 0), color="muted", width=1.2)
    for year in range(1835, 1861, 5):
        c.segment((at(year), -0.12), (at(year), 0.12), color="muted", width=1.0)
        c.text((at(year), 0.48), str(year), pos="center", size="footnotesize", color="mutedtext")
    c.brace((at(1835.75), 1.0), (at(1845.6), 1.0))
    c.text(((at(1835.75) + at(1845.6)) / 2, 1.75), "\\strut ten years", pos="center", size="footnotesize",
           color="ink")
    for date, level, text in NOTES:
        x, y = at(date), -0.78 * level
        red = text == "the sentence"
        last = text == "the Origin"
        c.segment((x, 0), (x, y + (0.42 if last else 0)), color="light" if not red else "accent", width=0.8)
        if not last:
            c.segment((x, y), (x + 0.2, y), color="light" if not red else "accent", width=0.8)
        if level == 5:
            c.polygon([(x - 0.07, -0.26), (x + 0.07, -0.26), (x + 0.07, 0.26), (x - 0.07, 0.26)], fill="ink",
                      color="ink", width=0.6)
        else:
            c.point((x, 0), color="accent" if red else "ink", r=3.0)
        label = f"\\strut {int(date)}: {text}"
        if last:
            c.text((15.8, y), label, pos="left", size="footnotesize", color="ink")
        else:
            c.text((x + 0.25, y), label, pos="right", size="footnotesize", color="accent" if red else "ink")
