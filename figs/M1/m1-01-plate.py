"""M1, Chapter 1, fig:m1-01-plate. A hair, red blood cells and chewed bread, and one protein of each at one scale."""

from _m1_01 import A, balls, bar, head, line, np, oval, protein, rings, say, sh, sugars, tint, w, Inch
from bhb.figlib import figure

W, H = w(1), 3.3
X = (0.85, 2.60, 4.38)
S = 0.0085


def hair(c, x, y):
    """A hair beside its root."""
    c.spline([(x - 0.62, y - 0.30), (x - 0.72, y - 0.18), (x - 0.62, y - 0.04), (x - 0.50, y - 0.14), (x - 0.50, y - 0.26)], fill=tint("ink", 0.45), color="ink", width=0.8, closed=True)
    line(c, (x - 0.55, y - 0.12), (x - 0.20, y + 0.20), (x + 0.20, y - 0.10), (x + 0.68, y + 0.24), width=3.0, color=tint("ink", 0.25))


def cells(c, x, y):
    for u, v, r in ((x - 0.24, y - 0.03, 0.25), (x + 0.30, y + 0.06, 0.25)):
        c.polygon(oval(u, v, r), fill=tint("energy", 0.42), color="energy", width=0.9)
        c.polygon(oval(u + 0.01, v - 0.01, r * 0.52), fill=tint("energy", 0.62), color=None)


def bread(c, x, y):
    """A slice of bread with a bite taken out at the upper right corner."""
    top = sh.spline([(x - 0.40, y - 0.02), (x - 0.50, y + 0.10), (x - 0.46, y + 0.24), (x - 0.28, y + 0.31), (x, y + 0.32), (x + 0.17, y + 0.32)], 8)
    t = np.radians(np.linspace(188, 262, 24))
    bite = np.column_stack([x + 0.44 + 0.27 * np.cos(t), y + 0.355 + 0.27 * np.sin(t)])
    crust = np.vstack([bite[-1:], [(x + 0.402, y - 0.32), (x - 0.40, y - 0.32), (x - 0.40, y - 0.02)], top])
    c.polygon(np.vstack([crust, bite]), fill=tint("rna", 0.72), color=None)
    c.path(np.vstack([top[-1:], bite]), color=tint("rna", 0.45), width=0.9)
    c.path(crust, color=tint("rna", 0.2), width=2.2)
    for u, v in ((-0.25, 0.12), (-0.08, 0.02), (-0.22, -0.12), (0.10, -0.10), (0.26, -0.18), (-0.04, 0.2), (-0.02, -0.2)):
        c.polygon(oval(x + u, y + v, 0.025, 0.018, n=12), fill=tint("rna", 0.35), color=None)


@figure("m1-01-plate", size=(W, H), aspect="equal",
        alt="Three columns. At the top of each stands a thing from the breakfast table: a hair beside its root, two round red blood cells, and a slice of bread with a bite "
            "taken out. Below each is one protein from it, and the three proteins share one scale. The hair has a long thin rod of two chains wound round each other. The "
            "blood has haemoglobin, a compact lump of four chains. The bread has amylase, a larger lump with a chain of six sugar rings in a cleft on its front. A bar "
            "marks five nanometres.")
def plate(c):
    c.view(0, W * S, 0, H * S)
    p = Inch(c, S)
    for x, thing, name, draw in zip(X, ("hair", "blood", "chewed bread"), ("keratin", "haemoglobin", "amylase"), (hair, cells, bread), strict=True):
        draw(p, x, 2.80)
        head(p, x, 2.32, thing)
        say(p, x, 0.16, name)
    for x in (1.72, 3.49):
        p.path([(x, 0.10), (x, 3.22)], color="light", width=0.6)
    y = 1.26
    balls(p, X[0], y, angle=90, name="keratin", near=0.90, far=0.62)
    protein(p, "haemoglobin", X[1], y, k=0.55, level=2)
    balls(p, X[2], y)
    sugars(p, rings()[:, :2] * A / S + [X[2], y], r=0.036, width=1.2)
    bar(p, X[1], 0.56, 0.005, "5~nm")
