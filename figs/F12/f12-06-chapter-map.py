"""F12, Chapter 6, fig:f12-06-chapter-map (index.md). Six small pictures on one path, one for each teaching section."""

from _f12_06 import BROWN, LEAF, SOIL, THREAD, TOPSOIL, curve, heap, leaf, mushroom, oval, rect, say, steam, teabag, threads, tint, tree, w, worm
from bhb.figlib import figure

W, H = w(1), 2.72
X = (0.92, 2.65, 4.38)
R1, R2 = 2.12, 0.72
DY = -0.60


@figure("f12-06-chapter-map", size=(W, H), aspect="equal",
        alt="Six small pictures on a path, with numbers: 1 a leaf with holes, 2 a worm, 3 a mushroom with threads, 4 a tea bag on a string, 5 a steaming heap, 6 a worm beside a small tree.")
def draw(c):
    c.view(0, W, 0, H)
    way = curve([(4.80, 2.00), (5.12, 1.85), (5.02, 1.42), (4.0, 1.36), (1.5, 1.40), (0.30, 1.30), (0.22, 0.90), (X[0], R2)], 60)
    c.spline([tuple(v) for v in way], color=tint(BROWN, 0.45), width=5.0)
    c.path([(X[0], R1), (X[2], R1)], color=tint(BROWN, 0.45), width=5.0)
    c.path([(X[0], R2), (X[2], R2)], color=tint(BROWN, 0.45), width=5.0)
    spots = [(X[0], R1), (X[1], R1), (X[2], R1), (X[0], R2), (X[1], R2), (X[2], R2)]
    for x, y in spots:
        c.polygon(oval(x, y, 0.62, 0.46), fill="white", color="ink", width=1.0)
    names = ["a leaf", "a worm", "a mushroom", "a tea bag", "a warm heap", "a newcomer"]
    for k, ((x, y), n) in enumerate(zip(spots, names, strict=True)):
        c.polygon(oval(x - 0.55, y + 0.36, 0.13), fill="ink", color=None)
        c.text((x - 0.55, y + 0.36), r"\textbf{" + str(k + 1) + "}", color="white")
        say(c, x, y + DY, n)
    x, y = spots[0]
    leaf(c, (x - 0.36, y - 0.10), 14, 0.80, fill=BROWN, state="holed", ground="white")
    x, y = spots[1]
    worm(c, ((x - 0.42, y + 0.02), (x - 0.22, y + 0.16), (x, y), (x + 0.22, y - 0.14), (x + 0.42, y + 0.02)), wide=0.12)
    x, y = spots[2]
    c.polygon([p for p in oval(x, y, 0.60, 0.44) if p[1] < y - 0.06], fill=TOPSOIL, color=None)
    for a, k in ((250, 1), (290, 2), (215, 3), (325, 4)):
        threads(c, (x, y - 0.08), a, 0.17, k, depth=2, color=THREAD, width=1.0, floor=y - 0.40, ceil=y - 0.06, x0=x - 0.42, x1=x + 0.42)
    mushroom(c, x, y - 0.08, 0.46)
    x, y = spots[3]
    teabag(c, x, y - 0.12, 0.34, fill=LEAF, string=0.14)
    x, y = spots[4]
    top = heap(c, x, y - 0.27, 0.84, 0.36, key=4)
    steam(c, x, top + 0.03, 0.24)
    x, y = spots[5]
    rect(c, x - 0.52, y - 0.19, x + 0.52, y - 0.14, SOIL)
    tree(c, x + 0.22, y - 0.14, 0.52, 0.17, wide=0.03, fill=LEAF)
    worm(c, ((x - 0.42, y - 0.08), (x - 0.30, y), (x - 0.18, y - 0.09), (x - 0.02, y - 0.06)), wide=0.07)
