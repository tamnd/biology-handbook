"""F6, Chapter 1, fig:f6-01-source-to-machine (05-from-source-to-machine.md). The two ways out of the compiler."""

from _f6_01 import compiler, envelope, program, say, screen, sheet, w
from bhb.figlib import figure

W, H = w(1), 2.60


@figure("f6-01-source-to-machine", size=(W, H), aspect="equal",
        alt="A path in steps from left to right. A sheet with the name main.go, marked for people, leads to a box with the word compiler. From the compiler one arrow leads right to a dark block with the name hellocell, marked for the "
            "machine, and from there an arrow with the word run leads to a screen that says Hello, cell. A second arrow leads down from the compiler to an envelope, marked a message and no program.")
def source_to_machine(c):
    c.view(0, W, 0, H)
    y = 1.88
    sheet(c, 0.10, y - 0.42, 0.66, 0.84)
    say(c, 0.43, y + 0.56, r"\texttt{main.go}")
    say(c, 0.43, y - 0.58, "for people")
    c.arrow((0.82, y), (1.18, y), width=1.4)
    compiler(c, 1.24, y - 0.42, 1.04, 0.84)
    c.arrow((2.34, y), (2.68, y), width=1.4)
    program(c, 2.74, y - 0.34, 0.68, 0.68)
    say(c, 3.08, y + 0.56, r"\texttt{hellocell}")
    say(c, 3.08, y - 0.58, "for the machine")
    c.arrow((3.50, y), (4.02, y), width=1.4)
    say(c, 3.75, y + 0.14, "run")
    g = screen(c, 4.10, y - 0.38, 1.14, 0.80)
    say(c, (g[0] + g[2]) / 2, (g[1] + g[3]) / 2, r"\texttt{Hello,~cell}")
    c.arrow((1.76, y - 0.48), (1.76, 0.74), width=1.4)
    envelope(c, 1.40, 0.08, 0.72, 0.38, opened=True)
    say(c, 2.27, 0.27, "a message and no program", pos="right")
