"""Helpers shared by the figures of F11, Chapter 12, "A ban on disease as a weapon". Laid out in inches."""

from bhb.figlib import tint  # noqa: F401


def hx(h: str) -> str:
    """A fixed colour, given in hexadecimal digits."""
    return "{rgb,255:red,%d;green,%d;blue,%d}" % tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")           # a fact
VALUE = hx("FBF3E2")           # a value sentence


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
    """A stone of an argument: a fact is grey, a value sentence has a double outline, a missing one is dashed."""
    if kind == "missing":
        c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.2, dash="dashed", fill="white")
        return
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.0, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.045
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r - 0.02, color="ink", width=0.8)


def slab(c, x0, y0, x1, y1):
    """The conclusion: a flat slab that lies on the stones."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.4, fill=hx("CDD1D8"))


def bent(c, pts, color="muted", width=0.9, arrow=""):
    """A thin line through some points, with an arrow head when asked."""
    c.path(pts, color=color, width=width, **({"arrow": arrow} if arrow else {}))


def table(c, x, y, wide=1.3):
    """A table seen from the front, its top at y."""
    box(c, x - wide / 2, y - 0.09, x + wide / 2, y, fill=hx("E3D8C6"))
    for d in (-1, 1):
        a = x + d * (wide / 2 - 0.12)
        box(c, a - 0.035, y - 0.42, a + 0.035, y - 0.09, fill=hx("E3D8C6"))


def book(c, x, y, s=1.0):
    """An open book that lies at y, with lines of writing and a pen beside it."""
    for d in (-1, 1):
        c.path([(x, y + 0.03 * s), (x + d * 0.36 * s, y + 0.09 * s), (x + d * 0.36 * s, y + 0.33 * s),
                (x, y + 0.27 * s)], closed=True, color="ink", width=1.0, fill="white")
        for k in range(3):
            c.segment((x + d * 0.07 * s, y + (0.1 + 0.055 * k) * s), (x + d * 0.29 * s, y + (0.135 + 0.055 * k) * s),
                      color="muted", width=0.7)


def pen(c, x, y, s=1.0):
    c.segment((x, y + 0.03 * s), (x + 0.14 * s, y + 0.2 * s), color="ink", width=2.0)


def vessel(c, x, y, s=1.0):
    """A plain closed vessel on three legs, its feet at y. A sign for any vessel, not a plan of one."""
    for d in (-0.2, 0.0, 0.2):
        c.segment((x + d * s, y), (x + d * s, y + 0.16 * s), color="ink", width=1.2)
    c.rounded_rect(x - 0.3 * s, y + 0.14 * s, x + 0.3 * s, y + 0.86 * s, 0.13 * s, color="ink", width=1.2,
                   fill=hx("E4E6EA"))


def tree(c, x, y, s=1.0, bare=False, planted=False):
    """A small tree on the ground line y. A bare one is a grey stem; a planted one has a square foot."""
    if bare:
        c.segment((x, y), (x, y + 0.17 * s), color="muted", width=1.1)
        for d in (-1, 1):
            c.segment((x, y + 0.09 * s), (x + d * 0.05 * s, y + 0.15 * s), color="muted", width=0.8)
        return
    c.segment((x, y), (x, y + 0.1 * s), color="ink", width=0.9)
    c.circle((x, y + 0.13 * s), 0.062 * s, n=30, color="ink", width=0.6, fill=tint("series3", 0.35))
    if planted:
        box(c, x - 0.045 * s, y - 0.025 * s, x + 0.045 * s, y + 0.02 * s, fill="ink", width=0.4)


def eye(c, x, y, s=1.0, shut=False):
    """An eye: somebody may look. Shut and dashed: nobody has a right to."""
    top = [(x - 0.2 * s, y), (x - 0.1 * s, y + 0.085 * s), (x, y + 0.11 * s), (x + 0.1 * s, y + 0.085 * s), (x + 0.2 * s, y)]
    low = [(a, 2 * y - b) for a, b in top]
    if shut:
        c.spline(low, color="ink", width=1.2)
        for d in (-0.12, 0.0, 0.12):
            c.segment((x + d * s, y - (0.115 - abs(d) * 0.35) * s), (x + 1.3 * d * s, y - (0.19 - abs(d) * 0.35) * s),
                      color="ink", width=1.0)
        return
    c.spline(top, color="ink", width=1.2)
    c.spline(low, color="ink", width=1.2)
    c.circle((x, y), 0.062 * s, color="ink", width=1.0, fill="ink")


def cross(c, x, y, r=0.05):
    c.segment((x - r, y), (x + r, y), color="ink", width=1.6)
    c.segment((x, y - r), (x, y + r), color="ink", width=1.6)
