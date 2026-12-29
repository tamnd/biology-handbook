"""F9, Chapter 9: harm above the line, answers below it, 1880 to 2030, in equal steps [@firmin1885; @lombardo-laws;
@heron1913; @boas1916; @buckvbell1927; @erblaw1933; @skinner1942; @watanabe2026; @kaelber-northcarolina; @bundestag2006].
"""

from _f9_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

# (year, words, row counted from the line, side of the stem)
HARM = [(1883, "Galton\u2019s word", 5, "right"), (1907, "law of Indiana", 4, "right"), (1927, "Buck v. Bell", 3, "right"),
        (1933, "German law", 2, "right"), (1948, "Japan", 1, "right"), (1974, "last year in N. Carolina", 2, "right")]
ANSWER = [(1885, "Firmin", 1, "right"), (1913, "Heron", 5, "right"), (1916, "Boas", 4, "right"),
          (1931, "Britain says no", 3, "right"), (1942, "Skinner", 1, "right"), (1998, "Germany annuls", 2, "left"),
          (2003, "apology", 4, "left"), (2024, "Japan", 5, "left")]
ROW = 0.62


def at(year):
    return (year - 1880) / 14.5


@figure("f9-09-timeline", size=(w(1), 3.5), aspect="equal",
        alt="A time line from 1880 to 2030 with a tick every 25 years from 1900. Above the line stand the "
            "word and the laws: 1883 Galton's word, 1907 law of Indiana, 1927 Buck v. Bell, 1933 German law, 1948 law "
            "of Japan, 1974 last year in North Carolina. Below the line stand the answers: 1885 Firmin, 1913 Heron, "
            "1916 Boas, 1931 Britain says no to a bill, 1942 Skinner, 1998 Germany annuls the rulings, 2003 the "
            "apology of North Carolina, 2024 the Supreme Court of Japan.")
def timeline(c):
    c.segment((0, 0), (at(2032), 0), color="ink", width=1.1, arrow="->")
    for y in (1900, 1925, 1950, 1975, 2000, 2025):
        c.segment((at(y), -0.07), (at(y), 0.07), color="ink", width=1.0)
    for rows, color, sign in ((HARM, "accent", 1), (ANSWER, "ink", -1)):
        for year, text, row, side in rows:
            x, y = at(year), sign * (row * ROW + 0.05)
            c.point((x, 0), color=color, r=2.0)
            c.segment((x, 0), (x, y + sign * 0.18), color=color, width=0.8)
            c.text((x + (0.06 if side == "right" else -0.06), y), "\\strut " + str(year) + " " + text, pos=side,
                   size="footnotesize", color=color, math=False)
    c.text((at(2008), 0.67), "\\strut harm", pos="right", size="footnotesize", color="accent", math=False)
    c.text((at(2006), -0.67), "\\strut answers", pos="right", size="footnotesize", color="ink", math=False)
