"""B1, Chapter 12, fig:b1-12-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _b1_12 import head, phage, ring_rna, round_diatom, say, slipper, square_cell, w, web, yeast
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.60), (1.86, 3.50), (3.76, W - 0.02)]


def archaea(c, x, y):
    square_cell(c, x - 0.14, y, 0.42, 12)
    c.circle((x + 0.34, y - 0.02), 0.13, fill=tint("signal", 0.55), color="ink", width=0.8)


def fungi(c, x, y):
    yeast(c, x - 0.40, y, 0.34, bud=0.55, angle=25, width=0.8)
    web(c, [[(x + 0.02, y - 0.14), (x + 0.25, y - 0.10), (x + 0.42, y + 0.02), (x + 0.68, y + 0.02)], [(x + 0.28, y - 0.085), (x + 0.42, y + 0.14), (x + 0.62, y + 0.20)]], 0.085,
        ((0, 0.20), (0, 0.72), (1, 0.6)), width=0.7)


def hunters(c, x, y):
    slipper(c, x, y, 1.25, angle=-6, vacuoles=[((-0.18, -0.045), 0.026, tint("membrane", 0.4))], width=0.7)


def algae(c, x, y):
    round_diatom(c, x - 0.34, y, 0.20)
    for k in range(3):
        u = x + 0.06 + 0.215 * k
        c.polygon([(u, y - 0.16), (u + 0.20, y - 0.16), (u + 0.20, y + 0.16), (u, y + 0.16)], fill="white", color="ink", width=0.8)
        c.polygon([(u + 0.04, y - 0.10), (u + 0.16, y - 0.11), (u + 0.15, y + 0.11), (u + 0.04, y + 0.10)], fill=tint("membrane", 0.25), color=None)
        c.segment((u + 0.10, y - 0.16), (u + 0.10, y + 0.16), color="ink", width=0.5)


def viruses(c, x, y):
    phage(c, x, y - 0.15, 0.00175, width=0.6)


def smaller(c, x, y):
    ring_rna(c, x, y, 1.0, 0.075, angle=8, width=1.0)


@figure("b1-12-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. No nucleus: 1 archaea. A nucleus: 2 yeasts and moulds, 3 hunters, 4 algae. No cell: 5 viruses, "
            "6 smaller still. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("No nucleus", [("1  archaea", archaea)]),
              ("A nucleus", [("2  yeasts, moulds", fungi), ("3  hunters", hunters), ("4  algae", algae)]),
              ("No cell", [("5  viruses", viruses), ("6  smaller still", smaller)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
