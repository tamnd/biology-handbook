"""G2, Chapter 15, fig:g2-15-first-shared-cell (section 5). The shared cell was one of many."""

from _g2_15 import head, inch, lead, line, oval, say, w
from bhb.figlib import figure

W, H = w(1), 3.45


@figure("g2-15-first-shared-cell", size=(W, H), aspect="equal",
        alt="A drawing in which time runs upwards. At the bottom many thin grey lines rise and fork, and nearly all of them end. One line is drawn stronger. A ring on it marks the last universal common "
            "ancestor. Above the ring the line forks into two, bacteria on the left, and archaea on the right, and from among the archaea a branch leads to the eukaryotes. Beside the ring grey lines of the "
            "same time run on and end higher up. Thin arrows between lines stand for genes that were handed over.")
def shared(c):
    inch(c, W, H)
    c.arrow((0.16, 0.16), (0.16, 3.28), color="ink", width=1.2)
    say(c, 0.26, 3.20, "today", "right")
    say(c, 0.26, 0.20, "earlier", "right")
    c.path([(0.78, 3.02), (W - 0.02, 3.02)], color="light", width=0.8)
    grey = [
        [(2.60, 0.10), (2.52, 0.40), (2.24, 0.66), (2.10, 0.98)], [(2.36, 0.56), (2.42, 0.80), (2.36, 1.10), (2.42, 1.34)], [(2.60, 0.10), (2.72, 0.36), (3.10, 0.58), (3.24, 0.86)],
        [(3.00, 0.52), (3.02, 0.80), (3.12, 1.06), (3.06, 1.28)], [(1.90, 0.10), (1.80, 0.40), (1.86, 0.70), (1.66, 1.00), (1.58, 1.46)], [(1.85, 0.68), (1.70, 0.80), (1.42, 0.96), (1.36, 1.20)],
        [(1.66, 1.00), (1.80, 1.24), (1.78, 1.62)], [(1.90, 0.10), (2.02, 0.30), (2.06, 0.52)], [(3.55, 0.10), (3.62, 0.40), (3.58, 0.76), (3.74, 1.06), (3.72, 1.48), (3.86, 1.80)],
        [(3.58, 0.76), (3.44, 1.02), (3.46, 1.34)], [(3.62, 0.40), (3.86, 0.62), (4.02, 0.92)], [(4.30, 0.10), (4.26, 0.42), (4.40, 0.74), (4.34, 1.14), (4.52, 1.52)], [(4.40, 0.74), (4.62, 1.00), (4.66, 1.30)],
        [(1.20, 0.10), (1.24, 0.40), (1.08, 0.70), (1.12, 1.00)], [(1.24, 0.40), (1.40, 0.60)],
    ]
    for q in grey:
        line(c, *q, color="muted", width=0.9)
        c.path([(q[-1][0] - 0.035, q[-1][1] + 0.01), (q[-1][0] + 0.035, q[-1][1] + 0.01)], color="muted", width=0.9)
    r = (2.74, 1.30)
    line(c, (2.60, 0.10), (2.62, 0.50), (2.72, 0.90), r, color="ink", width=2.6)
    # bacteria
    line(c, r, (2.60, 1.56), (2.20, 1.80), (1.84, 2.14), (1.70, 3.02), color="series2", width=2.4)
    for q in ([(2.06, 1.92), (2.14, 2.30), (2.10, 3.02)], [(1.80, 2.22), (1.40, 2.50), (1.30, 3.02)], [(1.40, 2.50), (1.02, 2.72), (0.92, 3.02)]):
        line(c, *q, color="series2", width=1.7)
    # archaea and, from among them, the eukaryotes
    line(c, r, (2.86, 1.54), (3.12, 1.76), (3.36, 2.08), (3.46, 3.02), color="series4", width=2.4)
    for q in ([(3.10, 1.74), (2.98, 2.20), (3.02, 3.02)], [(3.40, 2.24), (3.74, 2.46), (3.84, 3.02)]):
        line(c, *q, color="series4", width=1.7)
    line(c, (3.40, 2.24), (3.74, 2.46), (4.24, 2.56), (4.56, 2.76), (4.62, 3.02), color="series1", width=2.4)
    line(c, (4.24, 2.56), (4.94, 2.66), (5.06, 3.02), color="series1", width=1.7)
    # genes that were handed over
    for a, b in (((2.13, 0.86), (2.35, 0.94)), ((3.71, 1.25), (3.48, 1.18)), ((3.08, 0.96), (2.80, 1.02)), ((1.79, 1.44), (1.60, 1.36)), ((2.14, 2.62), (2.97, 2.52)), ((4.36, 0.98), (4.04, 0.86))):
        c.arrow(a, b, color="ink", width=0.8)
    c.path(oval(*r, 0.115, 0.115, 40), closed=True, fill="white", color="ink", width=2.0)
    c.circle(r, 0.045, n=20, fill="ink", color=None)
    for x, words in ((1.50, "bacteria"), (3.42, "archaea"), (4.72, "eukaryotes")):
        head(c, x, 3.18, words)
    lead(c, (2.87, 1.32), (3.98, 1.94))
    head(c, 4.02, 2.02, "last universal", "right")
    head(c, 4.02, 1.83, "common ancestor", "right")
