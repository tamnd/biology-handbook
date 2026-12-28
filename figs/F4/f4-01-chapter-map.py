"""F4, Chapter 1, fig:chapter-map. The path of the chapter: from the hidden comparison, through the fair test and

the tangle of two causes, to the sharp question and the line around what an experiment can settle.
"""

from _f4_fair import MAP_HEIGHT, path_of_chapter, ruler, seedling, spoon, tray, w
from bhb.figlib import figure

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, the hidden comparison, two"
       " seedlings side by side. Two, change one thing, a single spoon above one of two equal trays. Three, when"
       " causes tangle, two arrows meeting at one point. Four, from woolly to sharp, a ruler measuring a plant. Five,"
       " what an experiment cannot settle, a crossed-out flask. The first two stops build the fair test, the next two"
       " show how a question goes wrong, and the last draws the line around what an experiment can do.")

def two_seedlings(c, x, y):
    c.segment((x - 1.7, y - 1.6), (x + 1.7, y - 1.6), color="muted", width=0.9)
    for dx in (-0.95, 0.95):
        seedling(c, x + dx, y - 1.6, 3.0, reach=0.85)


def one_spoon(c, x, y):
    for dx in (-1.05, 1.05):
        tray(c, x + dx, y - 1.6, [1.3, 1.3], half=0.85, deep=0.8)
    spoon(c, x - 1.1, y + 1.25, s=0.65)


def two_arrows(c, x, y):
    for dx in (-1.5, 1.5):
        c.segment((x + dx, y + 1.5), (x + 0.22 * dx / 1.5, y - 0.95), width=1.1, arrow="->")
    c.point((x, y - 1.3), r=2.4, color="accent")


def ruler_and_plant(c, x, y):
    seedling(c, x + 0.85, y - 1.5, 3.2, reach=0.85)
    ruler(c, x - 1.5, y - 1.5, y + 1.7, wide=0.9)


def crossed_flask(c, x, y):
    c.path([(x - 0.5, y + 1.8), (x - 0.5, y + 0.5), (x - 1.5, y - 1.5), (x + 1.5, y - 1.5), (x + 0.5, y + 0.5),
            (x + 0.5, y + 1.8)], width=1.0)
    c.segment((x - 0.8, y + 1.8), (x + 0.8, y + 1.8), width=1.0)
    c.segment((x - 1.12, y - 0.8), (x + 1.12, y - 0.8), color="muted", width=0.8)
    c.segment((x - 1.6, y - 1.7), (x + 1.6, y + 1.7), color="accent", width=1.3)


@figure("f4-01-chapter-map", size=(w(0.9), MAP_HEIGHT), aspect="equal", alt=ALT)
def chapter_map(c):
    path_of_chapter(c, w(0.9), [
        (two_seedlings, "The hidden", "comparison"),
        (one_spoon, "Change", "one thing"),
        (two_arrows, "When causes", "tangle"),
        (ruler_and_plant, "From woolly", "to sharp"),
        (crossed_flask, "What it cannot", "settle"),
    ])
