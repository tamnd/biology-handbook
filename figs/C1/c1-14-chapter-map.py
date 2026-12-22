"""C1, Chapter 14, fig:chapter-map. The path of the chapter. Our own schematic drawing, not to scale.

Two sources of mixing, the pairing with its swap and the independent line-up, meet before the chapter turns to error.
"""

from _c1_14 import CODE, FATHER, MOTHER, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A path. Two of each leads to two divisions after one copy, which is set beside mitosis. From there two"
       " parallel stops, the pairing with crossing over and the independent lining-up, join at why every egg and"
       " sperm differs. The path ends at when halving goes wrong. The lab hangs below the two parallel stops.")

BW, BH = 3.7, 1.55


def box(c, cx, cy, lines, kind, color="ink"):
    c.rounded_rect(cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2, 0.22, color=color, width=1.2)
    icon(c, cx, cy + 0.42, kind)
    if len(lines) == 1:
        c.text((cx, cy - 0.28), lines[0], pos="center", color=color)
    else:
        c.text((cx, cy - 0.02), lines[0], pos="center", color=color)
        c.text((cx, cy - 0.42), lines[1], pos="center", color=color)


def icon(c, cx, cy, kind):
    if kind == "pairs":                       # two of each: two short pairs of rods
        for dx in (-0.4, 0.3):
            c.segment((cx + dx, cy - 0.22), (cx + dx, cy + 0.22), color=MOTHER, width=2.0)
            c.segment((cx + dx + 0.18, cy - 0.22), (cx + dx + 0.18, cy + 0.22), color=FATHER, width=2.0)
    elif kind == "divide":                    # two divisions: one cell to four dots
        for dx in (-0.45, -0.15, 0.15, 0.45):
            c.circle((cx + dx, cy), 0.1, color="ink", width=1.0)
    elif kind == "mitosis":                   # mitosis: one cell to two
        for dx in (-0.25, 0.25):
            c.circle((cx + dx, cy), 0.14, color="muted", width=1.0)
    elif kind == "cross":                     # crossing over: an X
        c.segment((cx - 0.22, cy - 0.22), (cx + 0.22, cy + 0.22), color=MOTHER, width=2.0)
        c.segment((cx - 0.22, cy + 0.22), (cx + 0.22, cy - 0.22), color=FATHER, width=2.0)
    elif kind == "split":                     # independent assortment: two arrows apart
        c.arrow((cx, cy), (cx - 0.4, cy + 0.2), color="ink")
        c.arrow((cx, cy), (cx + 0.4, cy + 0.2), color="ink")
    elif kind == "variety":                   # why gametes differ: a spread of marks
        for i, col in enumerate((MOTHER, FATHER, MOTHER, FATHER)):
            c.segment((cx - 0.45 + 0.3 * i, cy - 0.2), (cx - 0.45 + 0.3 * i, cy + 0.2), color=col, width=2.0)
    elif kind == "wrong":                     # error: a small cross-out
        c.circle((cx, cy), 0.2, color="muted", width=1.0)
        c.segment((cx - 0.18, cy + 0.18), (cx + 0.18, cy - 0.18), color="accent", width=1.6)
    elif kind == "coin":                      # lab: a coin
        c.circle((cx, cy), 0.2, color="ink", width=1.2)


@figure("c1-14-chapter-map", size=(w(0.9), 2.9), alt=ALT)
def chapter_map(c):
    box(c, 2.2, 6.0, ["Two of each"], "pairs")
    box(c, 6.7, 6.0, ["Two divisions", "after one copy"], "divide")
    box(c, 6.7, 9.5, ["Mitosis (Ch 13)"], "mitosis", color="muted")
    box(c, 11.2, 8.4, ["Pairing and", "crossing over"], "cross")
    box(c, 11.2, 3.6, ["Every pair", "on its own"], "split")
    box(c, 15.6, 6.0, ["Why every egg and", "sperm differ"], "variety")
    box(c, 15.6, 1.4, ["When halving", "goes wrong"], "wrong")
    box(c, 11.2, 0.0, ["Lab (Sec 7)"], "coin", color="muted")

    c.arrow((4.05, 6.0), (4.85, 6.0))
    c.helper((6.7, 6.78), (6.7, 8.72))
    c.text((7.4, 7.75), "vs", pos="right", color="muted")
    c.arrow((8.55, 6.4), (9.35, 7.9))
    c.arrow((8.55, 5.6), (9.35, 4.1))
    c.arrow((13.05, 7.9), (13.85, 6.4))
    c.arrow((13.05, 4.1), (13.85, 5.6))
    c.arrow((15.6, 5.22), (15.6, 2.18))
    c.arrow((11.2, 2.82), (11.2, 0.78), color="muted")
