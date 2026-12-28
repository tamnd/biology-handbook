"""F4, Chapter 2, fig:chapter-map. The path of the chapter: from what would have happened anyway, through the three

kinds of control, to Lind's trial of 1747.
"""

from _f4_fair import MAP_HEIGHT, cup, dish, path_of_chapter, pill, sun, tray, w
from bhb.figlib import figure

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, what would have happened"
       " anyway, two lines rising from one start with a gap marked between their ends. Two, the untreated control,"
       " two trays side by side under one sun. Three, the blank and the sham, two identical pills with one marked"
       " empty. Four, the known positive, a dish with a clear zone where a known cure works. Five, Lind and the"
       " scurvy trial, six cups in a row with the fruit cup framed. The first stop builds the control, the next three"
       " add its three kinds, and the last reads them in a real trial.")

def two_lines(c, x, y):
    c.segment((x - 1.8, y - 1.3), (x + 1.1, y + 0.2), color="muted", width=1.2)
    c.segment((x - 1.8, y - 1.3), (x + 1.1, y + 1.6), width=1.2)
    c.segment((x + 1.7, y + 0.2), (x + 1.7, y + 1.6), color="accent", width=1.0, arrow="<->")


def two_trays(c, x, y):
    for dx in (-1.05, 1.05):
        tray(c, x + dx, y - 1.6, [1.3, 1.3], half=0.85, deep=0.8)
    sun(c, x, y + 1.3, r=0.48)


def two_pills(c, x, y):
    pill(c, x, y + 0.9, half=1.5, r=0.6)
    pill(c, x, y - 0.9, half=1.5, r=0.6, full=False)


def clear_zone(c, x, y):
    dish(c, x, y, r=1.9)


def six_cups(c, x, y):
    for k in range(6):
        cup(c, x + 0.7 * (k - 2.5), y - 0.5, half=0.26, high=0.8)
    c.circle((x + 1.75, y + 0.55), 0.2, width=0.7, fill="accent")
    c.path([(x + 1.4, y - 0.8), (x + 2.1, y - 0.8), (x + 2.1, y + 1.0), (x + 1.4, y + 1.0)], color="accent",
           width=0.9, closed=True)


@figure("f4-02-chapter-map", size=(w(0.9), MAP_HEIGHT), aspect="equal", alt=ALT)
def chapter_map(c):
    path_of_chapter(c, w(0.9), [
        (two_lines, "What happens", "anyway"),
        (two_trays, "The untreated", "control"),
        (two_pills, "The blank", "and the sham"),
        (clear_zone, "The known", "positive"),
        (six_cups, "Lind and", "the trial"),
    ])
