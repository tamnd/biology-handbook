"""Helpers shared by the figures of E1, Chapter 4, "Where variation comes from". Each figure is drawn in centimetres on
the page: `sheet` fixes the view, so that a length in the program is a length in print."""

from bhb.figlib import tint

CODE = "E1"
CM = 2.54

# Real counts of Luria and Delbrueck (1943), tables 1 and 2 (luria1943 in refs/).
EXP16 = [1, 0, 3, 0, 0, 5, 0, 5, 0, 6, 107, 0, 0, 0, 1, 0, 0, 64, 0, 35]   # 20 separate cultures
EXP10A = [14, 15, 13, 21, 15, 14, 26, 16, 20, 13]                         # 10 samples of one culture

GREY = tint("ink", 0.35)
PALE = tint("ink", 0.85)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the view to a sheet of `width` by `height` centimetres."""
    c.view(0, width, 0, height)


def bar(c, x, y0, y1, width, fill=GREY, edge="ink"):
    """An upright bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.7)


def words(c, x, y, text, pos="center", color="ink"):
    """Words at the size of the captions of a drawing."""
    c.text((x, y), text, pos=pos, size="footnotesize", color=color)


def num(c, x, y, text, pos="center", color="ink"):
    """A number at the size of the captions of a drawing."""
    c.text((x, y), str(text), pos=pos, size="footnotesize", color=color, math=False)


def cell(c, x, y, r=0.1, on=False, off=False):
    """A cell of a family tree: filled in the accent colour when resistant, open when sensitive."""
    if on:
        c.circle((x, y), r, color="accent", width=0.9, fill="accent")
    else:
        c.circle((x, y), r, color="light" if off else "ink", width=0.8, fill="white")


def tree(c, x0, x1, y1, y0, rounds, born=None, shown=None, r=0.1, last=(), dead=False):
    """A family tree of cells that grows downwards from (x0+x1)/2, y1 to the line y0 in `rounds` rounds. `born` is
    (round, place) of a mutant, whose descendants are filled. `last` holds places of the last line that are filled
    with no ancestor filled. `shown` stops the tree after that round. `dead` draws the open cells of the last
    line in a light colour."""
    shown = rounds if shown is None else shown
    step = (y1 - y0) / rounds
    pos = {}
    for k in range(shown + 1):
        m = 2 ** k
        for i in range(m):
            pos[k, i] = (x0 + (x1 - x0) * (i + 0.5) / m, y1 - k * step)

    def on(k, i):
        if k == rounds and i in last:
            return True
        return born is not None and k >= born[0] and i >> (k - born[0]) == born[1]

    for k in range(1, shown + 1):
        for i in range(2 ** k):
            hot = on(k, i) and on(k - 1, i // 2)
            c.segment(pos[k - 1, i // 2], pos[k, i], color="accent" if hot else "muted", width=1.1 if hot else 0.7)
    for (k, i), (x, y) in pos.items():
        cell(c, x, y, r, on=on(k, i), off=dead and k == shown and not on(k, i))
    return pos


def dish(c, x, y, r):
    """A round culture dish with its rim."""
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    c.circle((x, y), r * 0.93, color="light", width=0.6)
