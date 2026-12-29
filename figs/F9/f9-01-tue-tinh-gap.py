"""F9, Chapter 1, fig:f9-01-tue-tinh-gap. The life of Tuệ Tĩnh by tradition, and the dates of the books (Mayanagi 2018)."""

from _f9_01 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

BORN, LEFT, PRINT = 1330, 1385, 1717
assert PRINT - LEFT == 332


def at(year):
    return 0.7 + (year - 1300) * 0.0288


@figure("f9-01-tue-tinh-gap", size=(w(1), 2.15), aspect="equal",
        alt="A time line from 1300 to 1800. A dashed bar from 1330 to 1385 is the life by tradition. Four dots follow at"
            " 1522, 1596, 1717 and 1761, with the names of the books. A bracket from 1385 to 1717 is labelled 332 years.")
def gap(c):
    c.view(0, 15.87, 0, 6.45)
    y = 2.75
    c.segment((at(1300), y), (at(1800) + 0.3, y), color="ink", width=1.1)
    for t in range(1300, 1801, 100):
        c.segment((at(t), y - 0.12), (at(t), y + 0.12), color="ink", width=1.0)
        c.text((at(t), y - 0.45), str(t), pos="center", size="footnotesize")
    c.polygon([(at(BORN), y + 0.25), (at(LEFT), y + 0.25), (at(LEFT), y + 0.75), (at(BORN), y + 0.75)], fill="white",
              color="ink", width=1.1, dash="dashed")
    words(c, 1.72, y + 1.45, ["life by tradition", "1330 to 1385"], 0.52, color="ink")
    for t, lines, up in ((1522, ["1522", "a Chinese", "source"], False), (1596, ["1596", "Li Shizhen's", "book"], False),
                         (1717, ["1717", "print under", "his name"], False), (1761, ["1761", "reprint"], True)):
        col = "accent" if t == PRINT else "ink"
        c.circle((at(t), y), 0.13, color=col, fill=col, width=0.8)
        if up:
            c.segment((at(t), y + 0.2), (at(t), y + 0.95), color="muted", width=0.8)
            words(c, at(t) + 0.15, y + 1.5, lines, 0.5)
        else:
            words(c, at(t), y - 1.65, lines, 0.5)
    yb = y + 2.55
    c.arrow((at(LEFT), yb), (at(PRINT), yb), color="accent", width=1.2, both=True)
    c.segment((at(LEFT), y + 0.8), (at(LEFT), yb + 0.15), color="accent", width=0.7, dash="dashed")
    c.segment((at(PRINT), y + 0.2), (at(PRINT), yb + 0.15), color="accent", width=0.7, dash="dashed")
    c.text(((at(LEFT) + at(PRINT)) / 2, yb + 0.4), "\\strut 332 years", pos="center", size="footnotesize", color="accent")
