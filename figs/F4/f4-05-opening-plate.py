"""F4, Chapter 5, fig:opening-plate. Two ways to count the birds in a garden. The left panel, the easy count, takes

the loud birds at the feeder and misses the shy birds in the hedge, so it comes out too low. The right panel, the
fair count, splits the garden into equal squares, draws a few at random, and counts every bird in each drawn square.
"""

from _f4_05 import bird, cell_box, die, figure_person, grid, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels side by side, each showing a person with a notebook counting birds in a garden. The left panel is"
       " headed the easy count. The person stands at a bird feeder where a loud flock of large birds feeds in the"
       " open, and the notebook reads eight. A thick hedge to one side holds three small shy birds that the person"
       " has not seen, drawn faint. The right panel is headed the fair count. The same garden is divided into a grid"
       " of equal squares, and a few squares are shaded by the draw of random numbers. The person walks to each"
       " shaded square in turn and counts every bird in it, loud or shy, so the shy birds in the hedge are counted"
       " too, and the notebook reads a larger and truer number. A pair of dice beside the grid stands for the random"
       " draw of the squares.")


@figure("f4-05-opening-plate", size=(w(1.0), 3.1), panels=2, cols=2, aspect="equal", alt=ALT)
def opening_plate(left, right):
    # left: the easy count at the feeder
    figure_person(left, 1.4, 1.0, s=1.3)
    left.rounded_rect(0.7, 3.2, 2.3, 3.9, 0.08, color="mutedtext", width=0.9)
    left.text((1.5, 3.55), "8", pos="center", size="footnotesize")
    left.segment((6.3, 1.0), (6.3, 4.2), color="mutedtext", width=1.0)      # the feeder pole
    left.rounded_rect(5.4, 4.2, 7.2, 4.9, 0.1, color="ink", width=1.0)      # the feeder tray
    for (bx, by) in [(5.6, 5.2), (6.4, 5.5), (7.0, 5.1)]:
        bird(left, bx, by, s=0.6)
    left.text((6.3, 6.1), "loud birds, counted", pos="center", size="scriptsize", color="mutedtext")
    left.rounded_rect(8.2, 1.0, 9.7, 3.2, 0.2, color="muted", width=0.9)    # the hedge
    for (bx, by) in [(8.7, 1.6), (9.2, 2.2), (8.8, 2.7)]:
        bird(left, bx, by, s=0.45, color="muted")
    left.text((8.95, 0.5), "shy birds, missed", pos="center", size="scriptsize", color="muted")
    left.caption = "the easy count"

    # right: the fair count on a random grid
    GX0, GY0, GX1, GY1 = 0.6, 1.4, 7.4, 6.2
    NCOL, NROW = 4, 3
    for (col, row) in [(1, 2), (3, 1), (0, 0)]:
        cell_box(right, GX0, GY0, GX1, GY1, NCOL, NROW, col, row)
    grid(right, GX0, GY0, GX1, GY1, NCOL, NROW)
    for (bx, by) in [(2.9, 5.3), (6.3, 3.0), (1.4, 2.0), (1.9, 2.4)]:
        bird(right, bx, by, s=0.5)
    right.text((4.0, 6.7), "every bird in each drawn square", pos="center", size="scriptsize", color="mutedtext")
    die(right, 8.8, 5.2, s=0.6)
    die(right, 8.8, 3.6, s=0.6)
    right.text((8.8, 2.3), "squares", pos="center", size="scriptsize", color="mutedtext")
    right.text((8.8, 1.9), "drawn at random", pos="center", size="scriptsize", color="mutedtext")
    right.caption = "the fair count"
