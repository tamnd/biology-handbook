"""F4, Chapter 3, fig:chapter-map. The path of the chapter: from the unseen difference, through chance and how to

use it, to blocking and blind measurement.
"""

from _f4_fair import MAP_HEIGHT, coin, eye, path_of_chapter, say, seedling, w
from bhb.figlib import figure, tint

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, the unseen difference, two"
       " seedlings of slightly different height with a question mark. Two, let chance decide, a coin. Three, how to"
       " randomise, a short list of numbers. Four, grouping into blocks, a grid of four small boxes. Five, blind"
       " measurement, an eye with a bar across it. The first stop shows the differences you cannot name, the next two"
       " bring in chance, and the last two add the tools that work with chance.")

def unlike_seedlings(c, x, y):
    c.segment((x - 1.7, y - 1.6), (x + 1.7, y - 1.6), color="muted", width=0.9)
    seedling(c, x - 0.95, y - 1.6, 2.2, reach=0.85)
    seedling(c, x + 0.95, y - 1.6, 3.1, reach=0.85)
    say(c, x - 0.85, y + 1.5, "?", color="accent")


def one_coin(c, x, y):
    coin(c, x, y, r=1.6, face="H")


def list_of_numbers(c, x, y):
    for k, number in enumerate(("0.72", "0.14", "0.58")):
        say(c, x, y + 1.35 * (1 - k), number)


def four_boxes(c, x, y):
    for dx in (-0.8, 0.8):
        for dy in (-0.8, 0.8):
            c.rounded_rect(x + dx - 0.65, y + dy - 0.65, x + dx + 0.65, y + dy + 0.65, 0.12, width=0.9,
                           fill=tint("accent", 0.6) if dx * dy < 0 else "white")


def barred_eye(c, x, y):
    eye(c, x, y, half=1.8)
    c.segment((x - 1.5, y - 1.5), (x + 1.5, y + 1.5), color="accent", width=1.3)


@figure("f4-03-chapter-map", size=(w(0.9), MAP_HEIGHT), aspect="equal", alt=ALT)
def chapter_map(c):
    path_of_chapter(c, w(0.9), [
        (unlike_seedlings, "The unseen", "difference"),
        (one_coin, "Let chance", "decide"),
        (list_of_numbers, "How to", "randomise"),
        (four_boxes, "Grouping", "into blocks"),
        (barred_eye, "Blind", "measurement"),
    ])
