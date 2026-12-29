"""F6, Chapter 1, fig:f6-01-two-texts (05-from-source-to-machine.md). A text, a translator and the work, in a cell and in a program."""

from _f6_01 import compiler, head, helix, ribosome, say, screen, sheet, w, yeast
from bhb.figlib import figure

W, H = w(1), 3.30


@figure("f6-01-two-texts", size=(W, H), aspect="equal",
        alt="Two rows with three pictures each. The upper row is the yeast cell: a double helix of DNA, a ribosome with a growing chain, and a budding cell with a ring of septins at the neck. The lower row is the program: a sheet of "
            "source code, a box with the word compiler, and a screen that says Hello, cell. The columns have the headings a text, a translator, and the work.")
def two_texts(c):
    c.view(0, W, 0, H)
    X = (1.52, 3.02, 4.58)
    top, low = 2.32, 0.74
    for x, words in zip(X, ("a text", "a translator", "the work")):
        head(c, x, H - 0.14, words)
    c.segment((0.06, 1.46), (W - 0.06, 1.46), color="light", width=0.8)
    say(c, 0.06, top, "the cell", pos="right")
    say(c, 0.06, low, "the program", pos="right")
    helix(c, X[0], top, 0.98, 0.15, 0, 2.1)
    say(c, X[0], 1.62, "DNA")
    ribosome(c, X[1] - 0.05, top - 0.08, 0.66)
    say(c, X[1], 1.62, "ribosome")
    yeast(c, X[2], top - 0.18, 0.64, k=0.9)
    say(c, X[2], 1.62, "a bud with its ring")
    for y in (top, low):
        c.arrow((2.02, y), (2.42, y), width=1.4)
        c.arrow((3.61, y), (3.94, y), width=1.4)
    sheet(c, X[0] - 0.31, low - 0.36, 0.62, 0.78)
    say(c, X[0], 0.14, "source code")
    compiler(c, X[1] - 0.52, low - 0.38, 1.04, 0.80)
    g = screen(c, X[2] - 0.58, low - 0.30, 1.16, 0.74)
    say(c, X[2], (g[1] + g[3]) / 2, r"\texttt{Hello,~cell}")
