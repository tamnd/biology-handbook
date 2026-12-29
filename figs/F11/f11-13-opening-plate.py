"""F11, Chapter 13, fig:opening-plate. Two papers with grey bars on the desk of an editor in the winter of 2011."""

from _f11_13 import CODE, WOOD, WOOD2, box, hx, mid, paper, w  # noqa: F401
from bhb.figlib import figure


@figure("f11-13-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="A desk seen from the front. Two stapled papers lie side by side on it. Each has a line for the title and "
            "rows of text, and in each paper some rows are covered by grey bars. Behind them stands a small calendar "
            "that reads winter 2011. To the right lie a pen and a note with one question: print, or hold back?")
def opening_plate(c):
    c.path([(0.02, 0.22), (5.27, 0.22), (4.95, 2.32), (0.34, 2.32)], closed=True, color="ink", width=1.0, fill=WOOD)
    box(c, 0.02, 0.04, 5.27, 0.22, fill=WOOD2)
    # the calendar, a folded card that stands at the back of the desk
    c.path([(3.86, 2.12), (4.96, 2.12), (4.9, 2.98), (3.92, 2.98)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(3.918, 2.94), (4.902, 2.94), (4.916, 2.72), (3.902, 2.72)], closed=True, color="ink", width=0.7,
           fill=hx("CDD1D8"))
    for k in range(5):
        c.segment((4.07 + 0.17 * k, 2.92), (4.07 + 0.17 * k, 3.04), color="ink", width=1.1)
    mid(c, 4.41, 2.42, "winter 2011")
    paper(c, 0.62, 0.42, 1.38, 1.78, bars=(3, 4, 7), rows=10)
    paper(c, 2.2, 0.42, 1.38, 1.78, bars=(2, 6), rows=10)
    # the note and the pen
    c.path([(3.82, 0.98), (4.86, 0.93), (4.82, 1.62), (3.88, 1.65)], closed=True, color="ink", width=0.9,
           fill=hx("FBF3C8"))
    mid(c, 4.35, 1.3, ("print, or", "hold back?"))
    c.segment((3.98, 0.52), (4.72, 0.7), color="ink", width=4.2)
    c.segment((4.0, 0.525), (4.7, 0.695), color=hx("7C8796"), width=2.6)
    c.path([(3.99, 0.555), (3.86, 0.49), (4.005, 0.49)], closed=True, color="ink", width=0.7, fill="white")
