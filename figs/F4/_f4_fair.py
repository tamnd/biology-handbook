"""Drawings shared by the figures of F4, Chapters 1 to 3: seedlings in pots and trays, a spoon of plant food, a ruler,

a coin, a cup, a person and the path of a chapter. One unit of the canvas is a tenth of an inch of the print, so a
drawing and the gap to its label keep their size in both languages.
"""

import math

from bhb.figlib import tint

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
MARGIN = 0.12              # inches, the two margins of a canvas together
LINE = 1.6                 # units from one line of words to the next
FOOD = "accent"            # the plant food and the group that gets it: the one accent of these figures
WORDS = "small,text height=1.4ex,text depth=0.3ex"      # 9 pt, and every label stands on the same base line


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under it so the labels keep their size."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def frame(c, width, height):
    """Fix the window of a canvas of width by height inches with aspect="equal". Gives its size in units."""
    x, y = 10 * (width - MARGIN), 10 * (height - MARGIN)
    c.view(0, x, 0, y)
    return x, y


def panel_frame(c, width, height):
    """The same for one of two panels side by side in a figure of width by height inches with captions."""
    return frame(c, (width - 0.2) / 2, height - 0.24)


def say(c, x, y, *lines, pos="center", color="ink"):
    """Lines of words, the first at the height y and each next one below it."""
    for k, line in enumerate(lines):
        c.text((x, y - LINE * k), line, pos=pos, color=color, size=WORDS, gap=0 if pos != "center" else 2.2)


def box(c, x0, y0, x1, y1, color="ink", width=1.0, fill=None, r=0.6):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill)


def fork(c, x, y, left, right, y1):
    """One pool at (x, y) split into two groups: a stem, a bar and two arrows down to the height y1."""
    bar = y - 1.4
    c.segment((x, y), (x, bar), width=1.0)
    for end in (left, right):
        c.path([(x, bar), (end, bar), (end, y1)], width=1.0, arrow="->")


# ------------------------------------------------------------------ plants
def leaf(c, x, y, dx, dy, wide=0.24):
    """A pointed leaf from its stalk at (x, y) to its tip at (x + dx, y + dy)."""
    ts = [k / 8 for k in range(9)]
    half = [wide * math.sin(math.pi * t ** 0.8) for t in ts]
    side = [(x + dx * t - dy * h, y + dy * t + dx * h) for t, h in zip(ts, half)]
    back = [(x + dx * t + dy * h, y + dy * t - dx * h) for t, h in zip(ts, half)]
    c.path(side + back[-2:0:-1], width=0.7, closed=True, fill=tint("ink", 0.88))


def seedling(c, x, y, h=3.0, reach=1.05):
    """A seedling of the height h that stands at (x, y): a stem with one or two pairs of leaves, each no longer than
    `reach`."""
    s = min(1.0, 0.24 * h + 0.2, reach / 1.05)
    c.segment((x, y), (x, y + 0.92 * h), width=0.9)
    if h > 3.4:
        for side in (-1, 1):
            leaf(c, x, y + 0.42 * h, side * 1.05 * s, 0.35 * s)
    for side in (-1, 1):
        leaf(c, x, y + 0.88 * h, side * 0.95 * s, 0.12 * min(h, 4.0))


def tray(c, x, y, heights, half=3.0, deep=1.9):
    """A tray that stands at the height y with a seedling for each height."""
    step = 2 * half / (len(heights) + 0.35)
    for k, h in enumerate(heights):
        seedling(c, x + (k - (len(heights) - 1) / 2) * step, y + deep, h, reach=0.47 * step)
    c.path([(x - half, y + deep), (x + half, y + deep), (x + 0.9 * half, y), (x - 0.9 * half, y)], width=1.0,
           closed=True, fill="white")


def pot(c, x, y, h=2.7, half=1.4, deep=2.1, tag="", color="ink"):
    """A pot with one seedling. A tag is a label on the pot."""
    seedling(c, x, y + deep, h)
    c.path([(x - half, y + deep), (x + half, y + deep), (x + 0.76 * half, y), (x - 0.76 * half, y)], width=1.0,
           closed=True, fill="white")
    if tag:
        say(c, x, y + deep / 2, tag, color=color)


# ------------------------------------------------------------------ tools
def spoon(c, x, y, food=True, s=1.0):
    """A spoon full of plant food, or an empty spoon with a stroke across it for the group that gets none."""
    n = 24
    bowl = [(x + s * (-0.75 + 0.85 * math.cos(2 * math.pi * k / n)), y + s * 0.55 * math.sin(2 * math.pi * k / n))
            for k in range(n)]
    c.segment((x + 0.1 * s, y), (x + 2.1 * s, y + 0.45 * s), width=1.1)
    c.path(bowl, width=0.9, closed=True, fill=FOOD if food else "white")
    if not food:
        c.segment((x - 1.75 * s, y + 1.05 * s), (x + 0.25 * s, y - 1.05 * s), width=1.1)


def ruler(c, x, y0, y1, wide=1.1):
    """An upright ruler from y0 to y1 with a mark at each unit."""
    c.path([(x, y0), (x + wide, y0), (x + wide, y1), (x, y1)], width=0.8, closed=True, fill="white")
    for k in range(1, math.ceil(y1 - y0)):
        c.segment((x, y0 + k), (x + (0.6 if k % 5 == 0 else 0.35) * wide, y0 + k), width=0.6)


def coin(c, x, y, r=1.9, face=""):
    c.circle((x, y), r, width=1.1, fill="white")
    c.circle((x, y), 0.8 * r, color="muted", width=0.6)
    if face:
        say(c, x, y, face)


def sun(c, x, y, r=1.1):
    c.circle((x, y), r, width=0.9, fill="white")
    for k in range(8):
        dx, dy = math.cos(math.pi * k / 4), math.sin(math.pi * k / 4)
        c.segment((x + 1.35 * r * dx, y + 1.35 * r * dy), (x + 1.95 * r * dx, y + 1.95 * r * dy), width=0.8)


def clock(c, x, y, r=1.7):
    c.circle((x, y), r, width=0.9, fill="white")
    c.path([(x, y + 0.65 * r), (x, y), (x + 0.5 * r, y)], width=0.9)


def cup(c, x, y, half=1.6, high=2.8):
    """A cup that stands at the height y."""
    c.path([(x - half, y + high), (x + half, y + high), (x + 0.72 * half, y), (x - 0.72 * half, y)], width=1.0,
           closed=True, fill="white")


def person(c, x, y, h=4.0):
    """A standing person of the height h."""
    r = 0.15 * h
    neck, hip = y + h - 2 * r, y + 0.4 * h
    c.segment((x, neck), (x, hip), width=1.0)
    for side in (-1, 1):
        c.segment((x, neck - 0.08 * h), (x + side * 0.2 * h, y + 0.45 * h), width=0.9)
        c.segment((x, hip), (x + side * 0.15 * h, y), width=0.9)
    c.circle((x, y + h - r), r, width=1.0, fill="white")


def pill(c, x, y, half=1.7, r=0.75, full=True):
    """A two-part pill: full of the active thing, or empty."""
    c.rounded_rect(x - half, y - r, x + half, y + r, r, width=0.9, fill=tint("accent", 0.45) if full else "white")
    c.segment((x, y - r), (x, y + r), width=0.9)


def dish(c, x, y, r=2.1):
    """A dish covered with growth but for the clear zone round a small disc of a cure that works."""
    c.circle((x, y), r, width=0.9, fill=tint("ink", 0.72))
    c.circle((x, y), 0.5 * r, color=None, fill="white")
    c.circle((x, y), 0.14 * r, color="accent", width=0.8, fill="accent")


def eye(c, x, y, half=1.7):
    """An open eye."""
    n = 16
    lid = [(x + half * (2 * k / n - 1), y + 0.52 * half * math.sin(math.pi * k / n)) for k in range(n + 1)]
    c.path(lid + [(px, 2 * y - py) for px, py in lid[-2:0:-1]], width=1.0, closed=True, fill="white")
    c.circle((x, y), 0.36 * half, width=0.9, fill="white")
    c.circle((x, y), 0.14 * half, width=0.8, fill="ink")


# ------------------------------------------------------------------ the path of a chapter
MAP_HEIGHT = 1.35          # inches


def path_of_chapter(c, width, stops):
    """Five stops on a path: an icon in a circle, a number, a dot on the path and a title in two lines, with the
    measures of the other chapter maps of F4. An icon draws inside 2.4 units of its centre."""
    wide, _ = frame(c, width, MAP_HEIGHT)
    path = 4.15
    c.segment((0, path), (wide, path), color="muted", width=1.2, arrow="->")
    for k, (icon, *title) in enumerate(stops):
        x = 4.3 + 9.4 * k
        c.circle((x, path + 5.4), 2.55, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, path + 5.4)
        say(c, x, path + 1.4, str(k + 1), color="muted")
        c.point((x, path), r=2.2)
        say(c, x, path - 1.55, *title)
