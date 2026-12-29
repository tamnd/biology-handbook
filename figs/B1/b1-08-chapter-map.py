"""B1, Chapter 8, fig:b1-08-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_08 import GREY, PALE, SHADE, cell, head, say, sheet, spore, w
from bhb.figlib import figure

W, H = w(1), 3.55
BH = 0.74
COLS = [(0.02, 1.62), (1.86, 3.56), (3.80, W - 0.02)]


def tenths(c, x, y):
    c.segment((x - 0.5, y - 0.17), (x + 0.5, y - 0.17), color="ink", width=0.9)
    for k, h in enumerate((0.36, 0.25, 0.14, 0.04)):
        c.polygon([(x - 0.42 + 0.23 * k, y - 0.17), (x - 0.28 + 0.23 * k, y - 0.17), (x - 0.28 + 0.23 * k, y - 0.17 + h), (x - 0.42 + 0.23 * k, y - 0.17 + h)], fill="accent", color="ink", width=0.7)


def pot(c, x, y):
    c.rounded_rect(x - 0.27, y - 0.19, x + 0.27, y + 0.06, 0.05, fill=GREY, color="ink", width=0.9)
    c.segment((x - 0.31, y + 0.06), (x + 0.31, y + 0.06), color="ink", width=1.6)
    for s in (1, -1):
        c.segment((x + 0.27 * s, y - 0.02), (x + 0.38 * s, y - 0.02), color="ink", width=2.0)
    for d in (-0.13, 0.0, 0.13):
        c.spline([(x + d, y + 0.09), (x + d + 0.03, y + 0.13), (x + d - 0.03, y + 0.18), (x + d, y + 0.22)], color="accent", width=1.4)


def filt(c, x, y):
    sheet(c, x - 0.55, x + 0.55, y - 0.07, 0.09, 0.035, 0.18, fill=PALE)
    cell(c, x - 0.30, y + 0.01, 0.28, 0.12)
    cell(c, x + 0.10, y + 0.02, 0.28, 0.12, 8)
    cell(c, x + 0.42, y + 0.07, 0.24, 0.11, 60)


def lamp(c, x, y):
    c.rounded_rect(x - 0.45, y + 0.11, x + 0.45, y + 0.20, 0.04, fill=SHADE, color="ink", width=0.9)
    for d in (-0.32, -0.16, 0.0, 0.16, 0.32):
        c.arrow((x + d, y + 0.07), (x + d, y - 0.18), color="accent", width=1.2)


def soapy(c, x, y):
    c.rounded_rect(x - 0.34, y - 0.19, x - 0.02, y + 0.09, 0.05, fill=SHADE, color="ink", width=0.9)
    c.polygon([(x - 0.23, y + 0.09), (x - 0.13, y + 0.09), (x - 0.13, y + 0.16), (x - 0.23, y + 0.16)], fill=PALE, color="ink", width=0.8)
    c.path([(x - 0.24, y + 0.18), (x - 0.02, y + 0.18), (x - 0.02, y + 0.13)], color="ink", width=1.6)
    for u, v, r in ((0.16, -0.10, 0.08), (0.30, 0.03, 0.055), (0.19, 0.12, 0.04), (0.38, -0.12, 0.045)):
        c.circle((x + u, y + v), r, fill="white", color="accent", width=1.1)


def bottle(c, x, y):
    c.polygon([(x - 0.13, y - 0.20), (x + 0.13, y - 0.20), (x + 0.13, y + 0.06), (x + 0.07, y + 0.14), (x + 0.07, y + 0.22), (x - 0.07, y + 0.22), (x - 0.07, y + 0.14), (x - 0.13, y + 0.06)], fill="white", color="ink", width=1.1)
    c.polygon([(x - 0.12, y - 0.19), (x + 0.12, y - 0.19), (x + 0.12, y + 0.02), (x - 0.12, y + 0.02)], fill=SHADE, color=None)
    c.segment((x - 0.09, y + 0.23), (x + 0.09, y + 0.23), color="ink", width=2.6)
    spore(c, x + 0.02, y - 0.09, 0.055, 20, width=1.0)


@figure("b1-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three columns. Count: 1 by tenths, with bars that get shorter. Act: 2 heat, with a steaming pot; 3 filters, with rods above a sheet with holes; 4 light, with a lamp and rays; 5 soap and chlorine, with a soap bottle and bubbles. Decide: 6 what is enough, with a bottle of milk. Arrows lead from column to column.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Count", [("1  by tenths", tenths)]),
              ("Act", [("2  heat", pot), ("3  filters", filt), ("4  light", lamp), ("5  soap, chlorine", soapy)]),
              ("Decide", [("6  what is enough", bottle)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.405 - 0.81 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.10)
            say(c, (x0 + x1) / 2, y - 0.25, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
