"""G2, Chapter 4, fig:g2-04-chapter-map. The seven sections in four rows."""

from _g2_04 import CODE, DNA, HOT, PAPER, RNA, SHADE, beads, box, card, helix, inch, lines, say, spot  # noqa: F401
from bhb.figlib import BACK, figure

W, H, STEP = 1.75, 0.73, 0.95


def sheet(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.2, x + 0.42, y + 0.2, 0.02, fill=PAPER, color="muted", width=0.8)
    for dx, dy in ((-0.3, 0.08), (-0.2, -0.1), (0.3, 0.1), (0.32, -0.08), (0.0, 0.12)):
        spot(c, x + dx, y + dy, 0.045, 0.034)
    spot(c, x + 0.13, y - 0.05, 0.05, 0.038, color=HOT, k=0)
    c.circle((x - 0.07, y - 0.07), 0.05, color=HOT, width=0.8, dash="dashed")


def chain(c, x, y):
    beads(c, [(x - 0.56 + 0.16 * k, y) for k in range(8)], hot=(5,))


def order(c, x, y):
    c.segment((x - 0.55, y + 0.14), (x + 0.55, y + 0.14), color=DNA, width=3)
    c.segment((x - 0.55, y - 0.14), (x + 0.55, y - 0.14), color=SHADE, width=3)
    for a, b in ((-0.4, -0.45), (-0.1, 0.05), (0.15, 0.2), (0.42, 0.45)):
        c.segment((x + a, y + 0.14), (x + b, y - 0.14), color=HOT, width=1.1)


def limits(c, x, y):
    box(c, x - 0.6, x - 0.22, y, 0.17, fill=DNA, color=DNA)
    c.arrow((x - 0.18, y), (x + 0.0, y), color="muted", width=1.1)
    beads(c, [(x + 0.1 + 0.12 * k, y) for k in range(5)], r=0.05)


def rna(c, x, y):
    box(c, x - 0.6, x - 0.22, y, 0.17, fill=DNA, color=DNA)
    c.arrow((x - 0.18, y), (x + 0.0, y), color="muted", width=1.1)
    c.spline([(x + 0.06, y - 0.08), (x + 0.16, y + 0.12), (x + 0.28, y - 0.1), (x + 0.4, y + 0.12), (x + 0.52, y - 0.08)], color=RNA, width=2.4)


def scales(c, x, y):
    helix(c, x - 0.42, y, 0.4, gap=0.06, turns=1.5)
    beads(c, [(x - 0.08 + 0.1 * k, y) for k in range(3)], r=0.045)
    c.circle((x + 0.42, y), 0.17, fill="#E9B9B0", color="#9B3A2E", width=0.9)


def wrong(c, x, y):
    helix(c, x, y, 0.9, gap=0.08)
    for s in (1, -1):
        c.segment((x - 0.2, y - 0.19 * s), (x + 0.2, y + 0.19 * s), color=HOT, width=2.2)


ROWS = [
    ("One|change", [("1", "a moved spot", sheet), ("2", "one amino acid", chain)]),
    ("Many|changes", [("3", "the same order", order)]),
    ("The limits", [("4", "what a gene fixes", limits), ("5", "genes for RNA", rna)]),
    ("Look again", [("6", "across scales", scales), ("7", "wrong ideas", wrong)]),
]


@figure(
    "g2-04-chapter-map",
    size=(5.29, 3.6),
    alt=(
        "Seven numbered boxes in four rows, joined by arrows. One change: 1 a moved spot, 2 one amino acid. Many changes: 3 the "
        "same order. The limits: 4 what a gene fixes, 5 genes for RNA. Look again: 6 across scales, 7 wrong ideas. Each box has a "
        "small drawing."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * STEP
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.95 + i * 2.15
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.06, y + 0.1)
            say(c, x, y - H / 2 + 0.13, words)
        if len(stops) == 2:
            c.arrow((1.95 + W / 2 + 0.05, y), (4.1 - W / 2 - 0.05, y), color="muted", width=1.2)
        if k < 3:
            x0 = 1.95 if len(stops) == 1 else 4.1
            y0, y1 = y - H / 2 - 0.02, y - STEP + H / 2 + 0.02
            if x0 == 1.95:
                c.arrow((x0, y0), (x0, y1), color="muted", width=1.2)
            elif k == 0:
                c.path([(x0, y0), (x0, y - STEP), (1.95 + W / 2 + 0.05, y - STEP)], color="muted", width=1.2, arrow="->")
            else:
                m = (y0 + y1) / 2
                c.path([(x0, y0), (x0, m), (1.95, m), (1.95, y1)], color="muted", width=1.2, arrow="->")
