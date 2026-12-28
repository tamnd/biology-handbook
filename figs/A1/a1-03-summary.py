"""A1, Chapter 3, fig:a1-03-summary (summary.md). The chapter in four pictures."""

from _a1_03 import Part, animal, line, ringed, say, w
from bhb.figlib import figure

W, H = w(1), 3.3


def trees(n):
    """The number of rooted trees with n tips (prop:a1-03-count-rooted-trees)."""
    out = 1
    for k in range(3, n + 1):
        out *= 2 * k - 3
    return out


def small(c, x, top, names):
    """A tree of three tips in which cat and human meet first."""
    xs = [x + 0.42 * k for k in range(3)]
    size = {"worm": (0.32, 0.03), "cat": (0.30, 0.0), "human": (0.36, 0.0)}
    for n, at in zip(names, xs, strict=True):
        animal(c, n, at, top + 0.05 + size[n][1], size[n][0])
    pair = [at for n, at in zip(names, xs, strict=True) if n != "worm"]
    odd = xs[names.index("worm")]
    n1 = (sum(pair) / 2, top - 0.30)
    n2 = ((n1[0] + odd) / 2, top - 0.58)
    kw = dict(color="ink", width=1.5)
    c.path([(pair[0], top), (pair[0], n1[1]), (pair[1], n1[1]), (pair[1], top)], **kw)
    c.path([(odd, top), (odd, n2[1]), (n1[0], n2[1]), n1], **kw)
    c.segment(n2, (n2[0], n2[1] - 0.12), **kw)
    ringed(c, n1, 0.055)


@figure("a1-03-summary", size=(W, H), aspect="equal",
        alt="Four panels. Panel a, equal time: two lines of the same length lead from one ring to a worm and a cat. Panel b, "
            "nodes turn: the same small tree of worm, cat and human twice, with the human once at the end and once in the "
            "middle. Panel c, old and new: a line with an open bar and a filled bar for an old and a new trait. Panel d, many "
            "trees: a list of tips and trees: 2 tips 1, 3 tips 3, 4 tips 15, 10 tips 34,459,425.")
def summary(c):
    c.view(0, W, 0, H)
    pw, ph = (W - 0.14) / 2, (H - 0.12) / 2
    org = [(0.02, H - 0.02 - ph), (0.12 + pw, H - 0.02 - ph), (0.02, 0.02), (0.12 + pw, 0.02)]
    parts = []
    for (x, y), t in zip(org, ("(a) equal time", "(b) nodes turn", "(c) old and new", "(d) many trees"), strict=True):
        c.rounded_rect(x, y, x + pw, y + ph, 0.08, color="muted", width=0.8, fill="white")
        parts.append(Part(c, x, y))
        say(parts[-1], 0.10, ph - 0.15, t, pos="right")
    a, b, d, e = parts
    animal(a, "worm", 0.62, 0.92, 0.60, color="accent")
    animal(a, "cat", 1.95, 0.89, 0.50)
    for x in (0.62, 1.92):
        line(a, (x, 0.83), (1.27, 0.20), width=1.7)
    line(a, (0.20, 0.83), (2.37, 0.83), color="muted", width=0.8)
    ringed(a, (1.27, 0.20))
    small(b, 0.30, 0.90, ("worm", "cat", "human"))
    small(b, 1.46, 0.90, ("worm", "human", "cat"))
    line(d, (0.22, 0.78), (2.35, 0.78), width=1.6)
    for x, fill, edge, t in ((0.75, "white", "ink", "old trait"), (1.80, "accent", "accent", "new trait")):
        d.polygon([(x - 0.045, 0.62), (x + 0.045, 0.62), (x + 0.045, 0.94), (x - 0.045, 0.94)], fill=fill, color=edge, width=1.4)
        say(d, x, 0.45, t)
    say(e, 0.95, 1.17, "tips", pos="left", color="mutedtext")
    say(e, 2.25, 1.17, "trees", pos="left", color="mutedtext")
    e.segment((0.40, 1.07), (2.28, 1.07), color="muted", width=0.8)
    for k, n in enumerate((2, 3, 4, 10)):
        y = 0.92 - 0.24 * k
        say(e, 0.95, y, str(n), pos="left")
        say(e, 2.25, y, f"{trees(n):,}", pos="left", color="accent" if n == 10 else "ink")
