"""F6, Chapter 1, fig:f6-01-summary (summary.md). The chapter in one picture."""

from _f6_01 import CELL, compiler, envelope, head, pencil, printed, say, screen, sheet, w, yeast
from bhb.figlib import figure

W, H = w(1), 2.95


@figure("f6-01-summary", size=(W, H), aspect="equal",
        alt="One picture of the chapter. On the left a pencil and a sheet of source code, main.go. An arrow leads to the compiler in the middle. From the compiler one arrow leads up to a screen with a budding yeast cell drawn in signs, "
            "and one leads down to an envelope with a message. From the screen an arrow leads to a question at the far right, is it true, beside a drawn yeast cell. From the envelope an arrow leads back to the sheet.")
def summary(c):
    c.view(0, W, 0, H)
    y = 1.55
    sheet(c, 0.16, y - 0.42, 0.66, 0.84)
    pencil(c, 0.62, y + 0.12, 0.72, 50)
    say(c, 0.46, y + 0.86, r"\texttt{main.go}")
    c.arrow((0.90, y), (1.41, y), width=1.4)
    compiler(c, 1.47, y - 0.42, 1.04, 0.84)
    # up: a program that runs
    c.arrow((2.36, y + 0.48), (2.72, y + 0.72), width=1.4)
    say(c, 2.20, y + 0.76, "it runs")
    g = screen(c, 2.80, 1.82, 1.06, 0.96)
    printed(c, g, CELL, 0.112, width=1.0, top=g[3] - 0.10)
    # down: a letter
    c.arrow((2.36, y - 0.48), (2.72, y - 0.76), width=1.4)
    envelope(c, 2.82, 0.42, 0.84, 0.46, opened=True)
    say(c, 3.24, 0.22, "a message")
    c.path([(2.72, 0.52), (0.70, 0.52)], color="ink", width=1.4)
    c.path([(0.70, 0.52), (0.60, 0.54), (0.52, 0.61), (0.49, 0.72)], color="ink", width=1.4)
    c.arrow((0.49, 0.72), (0.49, y - 0.48), width=1.4)
    say(c, 1.60, 0.34, "read it, repair the text")
    # right: the question that is left
    c.arrow((3.94, 2.30), (4.26, 2.30), width=1.4)
    yeast(c, 4.76, 2.18, 0.72, k=0.9)
    head(c, 4.72, 1.58, "Is it true?")
    say(c, 4.72, 1.38, "your question")
