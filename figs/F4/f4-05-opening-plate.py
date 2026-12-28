"""F4, Chapter 5, fig:opening-plate. Two ways to count the birds in a garden. The left panel, the easy count, takes

the loud birds at the feeder and misses the shy birds in the hedge, so it comes out too low. The right panel, the
fair count, splits the garden into equal squares, draws a few at random, and counts every bird in each drawn square.
"""

import math

from _f4_05 import bird, cell_box, die, figure_person, grid, w
from bhb.figlib import figure

Q = 1.15                   # the side of a square of the garden, which is 4 squares wide and 3 squares high
Y0 = 1.45                  # the lower edge of the garden
# the birds, in squares from the lower left corner of the garden; each one sits inside one square
LOUD = [(1.26, 0.72), (1.74, 0.72), (2.3, 0.3), (2.66, 0.66), (1.32, 1.34), (1.68, 1.7), (0.5, 1.5), (2.45, 1.45)]
SHY = [(3.38, 1.32), (3.62, 1.68), (3.5, 2.45)]
DRAWN = [(0, 2), (1, 0), (2, 1), (3, 2)]          # they hold 0, 2, 1 and 1 birds: 4 in 4 squares, so 12 in 12


def garden(c, x0, shy):
    """The feeder with the loud birds and the hedge with the shy ones."""
    c.segment((x0 + 1.5 * Q, Y0 + 0.08 * Q), (x0 + 1.5 * Q, Y0 + 0.48 * Q), color="mutedtext", width=1.0)
    c.rounded_rect(x0 + 1.1 * Q, Y0 + 0.48 * Q, x0 + 1.9 * Q, Y0 + 0.58 * Q, 0.03, color="mutedtext", width=0.9)
    ts = [2 * math.pi * k / 160 for k in range(160)]             # the leafy edge of the hedge, a wavy round box
    wave = [1 + 0.035 * math.cos(18 * t) for t in ts]
    round_box = [(math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)), math.copysign(abs(math.sin(t)) ** 0.5, math.sin(t)))
                 for t in ts]
    c.path([(x0 + (3.5 + 0.43 * k * x) * Q, Y0 + (2.0 + 0.92 * k * y) * Q)
            for (x, y), k in zip(round_box, wave, strict=True)], color="muted", width=0.9, closed=True)
    for x, y in LOUD:
        bird(c, x0 + x * Q, Y0 + y * Q, s=0.27)
    for x, y in SHY:
        bird(c, x0 + x * Q, Y0 + y * Q, s=0.19, color=shy)


def notebook(c, x, y, number):
    c.rounded_rect(x - 0.2, y - 0.2, x + 0.2, y + 0.2, 0.04, color="mutedtext", width=0.9)
    c.text((x, y), number)

ALT = ("Two halves side by side, each showing the same garden with a bird feeder, a hedge on the right"
       " side and a person with a notebook. The left half is headed the easy count, birds that are easy to see. Eight"
       " loud birds feed in the open round the feeder, and the notebook reads eight. Three small shy birds sit in the"
       " hedge, drawn faint, and a note reads eight loud birds counted, three shy birds missed. The right half is"
       " headed the fair count, squares drawn at random. The garden is divided into a grid of twelve equal squares,"
       " and four of them are shaded. The shaded squares hold three loud birds and one shy bird of the hedge, and one"
       " shaded square is empty. The notebook reads twelve, and a note reads four birds in four of the twelve"
       " squares, so about twelve in the garden. A pair of dice beside the grid stands for the random draw of the"
       " squares.")


@figure("f4-05-opening-plate", size=(w(1.0), 3.3), aspect="equal", alt=ALT)
def opening_plate(c):
    headings = (("the easy count", "birds that are easy to see"), ("the fair count", "squares drawn at random"))
    notes = (("8 loud birds, counted", "3 shy birds, missed"),
             ("4 birds in 4 of the 12 squares,", "so about 12 in the garden"))
    for x0, (head, sub), (line1, line2) in zip((0.05, 5.05), headings, notes, strict=True):
        c.text((x0 + 2 * Q, 5.6), "\\strut " + head)
        c.text((x0 + 2 * Q, 5.27), "\\strut " + sub, color="mutedtext")
        c.text((x0 + 2 * Q, 1.0), "\\strut " + line1)
        c.text((x0 + 2 * Q, 0.67), "\\strut " + line2)

    # left: the easy count at the feeder; the birds in the hedge are not seen
    x0 = 0.05
    c.rounded_rect(x0, Y0, x0 + 4 * Q, Y0 + 3 * Q, 0.05, color="muted", width=0.9)
    garden(c, x0, shy="muted")
    figure_person(c, x0 + 0.27 * Q, Y0 + 0.1, s=0.72)
    notebook(c, x0 + 0.72 * Q, Y0 + 0.42, "8")
    c.text((x0 + 3.5 * Q, Y0 + 0.85 * Q), "hedge", color="mutedtext")

    # right: the fair count on a random grid; the count of the drawn squares is scaled up from 4 squares to 12
    x0 = 5.05
    for col, row in DRAWN:
        cell_box(c, x0, Y0, x0 + 4 * Q, Y0 + 3 * Q, 4, 3, col, row)
    grid(c, x0, Y0, x0 + 4 * Q, Y0 + 3 * Q, 4, 3)
    garden(c, x0, shy="ink")
    for y in (4.55, 3.85):
        die(c, 10.13, y, s=0.26, r=1.0)
    figure_person(c, 9.95, Y0 + 0.1, s=0.72)
    notebook(c, 10.38, Y0 + 0.42, "12")
