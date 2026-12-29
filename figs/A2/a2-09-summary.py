"""A2, Chapter 9, fig:a2-09-summary (summary.md). The chapter in four panels."""

import math

from _a2_09 import PLASMA, disc, edge_on, heap, lead, line, say, tube, vessel, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55


def group(c, x, y, a, b):
    """A red cell with round marks (A) and square marks (B) on its rim."""
    disc(c, x, y, 0.22, tilt=1.0)
    kinds = ["a"] * 6 if a and not b else ["b"] * 6 if b and not a else ["a", "b"] * 3 if a else []
    for k, m in enumerate(kinds):
        t = math.radians(60 * k + 30)
        p, q = (x + 0.22 * math.cos(t), y + 0.22 * math.sin(t)), (x + 0.29 * math.cos(t), y + 0.29 * math.sin(t))
        c.segment(p, q, color="ink", width=0.9)
        if m == "a":
            c.circle(q, 0.045, fill="white", color="ink", width=0.9)
        else:
            c.polygon([(q[0] - 0.045, q[1] - 0.045), (q[0] + 0.045, q[1] - 0.045), (q[0] + 0.045, q[1] + 0.045), (q[0] - 0.045, q[1] + 0.045)], fill="ink", color="ink", width=0.5)


@figure("a2-09-summary", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four panels. The tube: three layers, plasma, pale line and red cells. The red cell: a disc seen from its face with the words 120 days and 2 million each second. "
            "The cut: a vessel whose gap is closed by a heap of platelets and by threads. Whose blood: four discs with the group names O, A, B and AB, where A carries round "
            "marks, B square marks, AB both and O none.")
def summary(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, 2.50, 0, 1.45)
    tube(a, 0.75, 0.10, 0.36, [(0.52, tint("energy", 0.10)), (0.04, "white"), (0.56, PLASMA)], over=0.14)
    a.segment((0.57, 0.62), (0.93, 0.62), color="ink", width=0.5)
    a.segment((0.57, 0.66), (0.93, 0.66), color="ink", width=0.5)
    for y, ty, words in ((0.95, 1.05, "plasma"), (0.64, 0.69, "pale line"), (0.32, 0.33, "red cells")):
        lead(a, (0.86, y), (1.28, ty))
        say(a, 1.31, ty, words, pos="right")
    a.caption = "The tube sorts itself."
    disc(b, 0.62, 0.72, 0.42, tilt=0.95)
    say(b, 1.22, 0.92, "120 days", pos="right")
    say(b, 1.22, 0.66, "2 million new ones", pos="right")
    say(b, 1.22, 0.47, "each second", pos="right")
    b.caption = "The red cell carries oxygen."
    vessel(d, 0.05, 2.45, 0.20, 0.72, (1.06, 1.44), thick=0.15)
    heap(d, [(1.09 + 0.075 * i + 0.03 * (j % 2), 0.60 + 0.078 * j) for j in range(5) for i in range(5) if not (i == 4 and j % 2)], 0.047, arms=6)
    for p in (((0.96, 0.90), (1.14, 1.00), (1.36, 0.98), (1.54, 0.90)), ((1.00, 0.95), (1.20, 1.03), (1.42, 1.02), (1.50, 0.92)), ((1.02, 0.66), (1.10, 0.54), (1.30, 0.52), (1.46, 0.64))):
        line(d, *p, width=1.0)
    for k, (x, y) in enumerate(((0.30, 0.50), (0.66, 0.36), (1.25, 0.34), (1.80, 0.38), (2.18, 0.52))):
        (disc if k % 2 == 0 else edge_on)(d, x, y, 0.11, angle=20 * k)
    say(d, 0.62, 1.20, "platelets")
    lead(d, (0.80, 1.09), (1.16, 0.82))
    say(d, 1.88, 1.20, "threads")
    lead(d, (1.72, 1.09), (1.48, 0.96))
    d.caption = "Plug and net close the cut."
    for x, y, name, m, n in ((0.42, 1.08, "O", 0, 0), (1.62, 1.08, "A", 1, 0), (0.42, 0.38, "B", 0, 1), (1.62, 0.38, "AB", 1, 1)):
        group(e, x, y, m, n)
        e.text((x + 0.45, y), r"\strut\textbf{" + name + "}", pos="right")
    e.caption = "Marks tell the group."
