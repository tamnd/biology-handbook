"""Helpers shared by the figures of F11, Chapter 13, "Research that could be misused". Laid out in inches."""

from bhb.figlib import tint  # noqa: F401

CODE = "F11"


def hx(h):
    """A colour RRGGBB in the form that the drawing program takes as a fill."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")       # a claim about facts
VALUE = hx("FBF3E2")       # a value sentence
WOOD = hx("F3ECDF")
WOOD2 = hx("E3D8C6")
GREY = hx("9AA1AB")
NIGHT = hx("3E4654")


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, pos="right", color="ink", step=LINE):
    """Lines of words under each other; the first stands at height y."""
    for k, line in enumerate((lines,) if isinstance(lines, str) else lines):
        c.text((x, y - k * step), line, pos=pos, size=SIZE, color=color)


def mid(c, x, y, lines, color="ink", step=LINE):
    """Lines of words in the middle of the point (x, y)."""
    lines = (lines,) if isinstance(lines, str) else lines
    words(c, x, y + (len(lines) - 1) * step / 2, lines, pos="center", color=color, step=step)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=1.0, dash="solid"):
    """A rectangle with square corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash)


def stone(c, x0, y0, x1, y1, kind="fact", r=0.07):
    """A stone of an argument: a fact is grey, a value sentence has a double outline."""
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.0, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.04
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r - 0.02, color="ink", width=0.7)


def slab(c, x0, y0, x1, y1):
    """The conclusion: a flat slab that lies on the stones."""
    box(c, x0, y0, x1, y1, fill=hx("CDD1D8"), width=1.4)


def bracket(c, x0, x1, y, d=0.08):
    """A flat bracket from x0 to x1 at height y; its ends point up by d."""
    c.path([(x0, y + d), (x0, y), (x1, y), (x1, y + d)], color="ink", width=1.0)


def paper(c, x, y, wide, high, bars=(), rows=9, title=True):
    """A stapled paper with its lower left corner at (x, y). bars: numbers of the rows that a grey bar covers."""
    box(c, x + 0.035, y - 0.035, x + wide + 0.035, y + high - 0.035, fill="white", width=0.7)
    box(c, x, y, x + wide, y + high, fill="white", width=0.9)
    m = 0.1 * wide
    top = y + high - 0.12 * high
    if title:
        c.segment((x + 0.2 * wide, top), (x + 0.8 * wide, top), color="ink", width=2.0)
    step = (top - y - 0.06 * high) / (rows + 0.6)
    for k in range(rows):
        h = top - (k + 1.1) * step
        if k in bars:
            box(c, x + m, h - 0.32 * step, x + wide - m, h + 0.32 * step, fill=GREY, color=GREY, width=0.4)
        else:
            end = 0.62 if k in (4, rows - 1) else 1.0
            c.segment((x + m, h), (x + m + (wide - 2 * m) * end, h), color="muted", width=0.7)
    c.segment((x + 0.05 * wide, y + high - 0.09 * high), (x + 0.13 * wide, y + high - 0.04 * high), color="ink", width=1.3)


def sheets(c, x, y, s=1.0):
    """Two small sheets, middle at (x, y)."""
    for d in (-1, 1):
        a = x + d * 0.15 * s
        box(c, a - 0.11 * s, y - 0.16 * s, a + 0.11 * s, y + 0.16 * s, fill="white", width=0.9)
        for k in range(4):
            c.segment((a - 0.07 * s, y + (0.09 - 0.06 * k) * s), (a + 0.07 * s, y + (0.09 - 0.06 * k) * s),
                      color="muted", width=0.7)


def street_map(c, x0, y0, x1, y1, folds=True, thick=1.0):
    """A street map: a grid of streets, a river and one bridge. Not a real town."""
    ww, hh = x1 - x0, y1 - y0
    box(c, x0, y0, x1, y1, fill=hx("F6F1E4"), width=1.0)

    def p(u, v):
        return (x0 + u * ww, y0 + v * hh)
    for v in (0.16, 0.8):
        c.segment(p(0, v), p(1, v), color="white", width=5.2 * thick)
        c.segment(p(0, v), p(1, v), color="muted", width=0.6)
    for u, low, top in ((0.14, 0.33, 0.49), (0.34, 0.28, 0.45), (0.86, 0.4, 0.58)):   # these end at the river
        c.segment(p(u, 0), p(u, low), color="muted", width=0.6)
        c.segment(p(u, top), p(u, 1), color="muted", width=0.6)
    c.segment(p(0, 0.6), p(0.56, 0.6), color="muted", width=0.6)
    c.segment(p(0.34, 0.97), p(0.86, 0.72), color="muted", width=0.6)
    river = [p(0, 0.44), p(0.2, 0.4), p(0.42, 0.36), p(0.62, 0.42), p(0.8, 0.5), p(1, 0.48)]
    c.spline(river, color=hx("8FB3D0"), width=8.0 * thick)
    c.segment(p(0.56, 0), p(0.56, 1), color="muted", width=0.6)
    box(c, *p(0.56 - 0.03, 0.27), *p(0.56 + 0.03, 0.53), fill="white", width=0.4 + 0.6 * thick)      # the bridge
    for k in range(1, 6):
        c.segment(p(0.53, 0.27 + 0.0433 * k), p(0.59, 0.27 + 0.0433 * k), color="muted", width=0.5)
    box(c, x0, y0, x1, y1, width=1.0)
    if folds:
        for u in (1 / 3, 2 / 3):
            c.segment(p(u, 0), p(u, 1), color="muted", width=0.5, dash="dashed")


def gate(c, x, y, s=1.0, closed=False):
    """A gate that stands on height y: two posts, a beam, and a leaf that is open; closed fills it with a door."""
    a, h = 0.2 * s, 0.56 * s
    if closed:
        box(c, x - a, y, x + a, y + h, fill=WOOD2, width=1.0)
        for d in (-0.33, 0.33):
            c.segment((x + d * a, y), (x + d * a, y + h), color="muted", width=0.6)
        c.circle((x + 0.66 * a, y + 0.45 * h), 0.02 * s, color="ink", width=0.7, fill="ink")
    else:
        c.path([(x - a, y + 0.02 * s), (x - 0.15 * a, y - 0.05 * s), (x - 0.15 * a, y + 0.76 * h), (x - a, y + 0.86 * h)],
               closed=True, color="ink", width=0.8, fill=WOOD)
        c.segment((x - a, y + 0.44 * h), (x - 0.15 * a, y + 0.35 * h), color="muted", width=0.6)
    for d in (-1, 1):
        box(c, x + d * a - 0.035 * s, y, x + d * a + 0.035 * s, y + h, fill=WOOD2, width=0.9)
    box(c, x - a - 0.07 * s, y + h, x + a + 0.07 * s, y + h + 0.07 * s, fill=WOOD2, width=0.9)


def bridge(c, x, y, s=1.0, value_left=False):
    """A small bridge of an argument: a slab on two stones, middle at x, foot at y."""
    for d in (-1, 1):
        kind = "value" if (d == -1) == value_left else "fact"
        stone(c, x + (0.17 * d - 0.12) * s, y, x + (0.17 * d + 0.12) * s, y + 0.22 * s, kind, 0.04)
    slab(c, x - 0.33 * s, y + 0.22 * s, x + 0.33 * s, y + 0.32 * s)


def hand(c, x, y, s=1.0, face=1, fill="white"):
    """An open hand that holds its palm up; the arm comes from below. face = 1: the thumb is on the left."""
    f = face * s
    pts = [(-0.07, -0.22), (-0.075, -0.06), (-0.17, 0.06), (-0.15, 0.1), (-0.07, 0.04), (-0.075, 0.2), (-0.03, 0.21),
           (-0.02, 0.06), (-0.012, 0.25), (0.03, 0.25), (0.03, 0.06), (0.045, 0.21), (0.085, 0.2), (0.07, 0.03),
           (0.1, 0.13), (0.135, 0.12), (0.115, -0.05), (0.07, -0.13), (0.07, -0.22)]
    c.path([(x + a * f, y + b * s) for a, b in pts], closed=True, color="ink", width=0.9, fill=fill)
