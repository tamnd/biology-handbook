"""F9, Chapter 13, fig:f9-13-chapter-map (index.md). The events of the chapter in time, in two lanes."""

from _f9_13 import SHADE, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.2
UP, LOW, MID = 2.20, 1.10, 1.65
# year, section, words, side of the words, height of the label
DNA = [(1977, 1, "a phage", 0, 2.72), (1996, 2, "Bermuda", -1, 2.98), (1997, 4, "donors in Buffalo", 1, 2.98), (2001, 3, "two drafts", 1, 2.56), (2022, 3, "no gap", 0, 2.72)]
PROTEIN = [(1965, 5, r"the \textit{Atlas}", 0, 0.50), (1971, 5, "a protein bank", 1, 0.80), (1994, 6, "first blind test", 0, 0.50), (2020, 6, "AlphaFold", 0, 0.50)]


def X(year):
    return 0.72 + (year - 1960) * 0.0655


def stop(c, y, year, sec, words, side, v):
    x = X(year)
    c.segment((x, y), (x, v - (0.10 if v > y else -0.10) if side == 0 else v), color="muted", width=0.8)
    if side:
        c.segment((x, v), (x + 0.06 * side, v), color="muted", width=0.8)
    c.circle((x, y), 0.05, fill="accent", color="ink", width=0.8)
    full = 0.24
    at = x if side == 0 else x + 0.20 * side
    if side == 0:
        c.circle((x, v), 0.095, fill="white", color="ink", width=0.9)
        say(c, x, v, str(sec))
        up = v > y
        head(c, x, v + (full if up else -full) * 0.92, str(year))
        say(c, x, v + (full if up else -full) * 1.62, words)
    else:
        c.circle((at, v), 0.095, fill="white", color="ink", width=0.9)
        say(c, at, v, str(sec))
        say(c, at + 0.13 * side, v, r"\textbf{" + str(year) + "}", pos="right" if side > 0 else "left")
        say(c, at + 0.13 * side, v - 0.17, words, pos="right" if side > 0 else "left")


@figure("f9-13-chapter-map", size=(W, H), aspect="equal",
        alt="A time axis from 1960 to 2025 with equal steps of ten years. The upper lane, for DNA, has dots at 1977 for the phage, 1996 for Bermuda, 1997 for the "
        "donors in Buffalo, 2001 for the two drafts and 2022 for a complete genome. The lower lane, for proteins, has dots at 1965 for the Atlas, 1971 for the "
        "Protein Data Bank, 1994 for the first blind test and 2020 for AlphaFold in the test. Small numbers in circles give the section of the chapter.")
def chapter_map(c):
    c.view(0, W, 0, H)
    for y in (UP, LOW):
        c.segment((0.62, y), (W - 0.08, y), color=SHADE, width=7)
    head(c, 0.55, UP, "DNA", pos="left")
    head(c, 0.55, LOW, "proteins", pos="left")
    c.arrow((0.66, MID), (W - 0.04, MID), color="ink", width=1.0)
    for year in range(1960, 2021, 10):
        c.segment((X(year), MID - 0.035), (X(year), MID + 0.035), color="ink", width=1.0)
        say(c, X(year), MID - 0.14, str(year))
    for row in DNA:
        stop(c, UP, *row)
    for row in PROTEIN:
        stop(c, LOW, *row)
