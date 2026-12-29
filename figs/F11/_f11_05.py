"""Helpers shared by the figures of F11, Chapter 5, "Genes and privacy". The drawings are laid out in inches."""

from bhb.figlib import tint

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next


def hx(h: str) -> str:
    """A colour from its six hex digits, in the words of xcolor."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


STONE = hx("E4E6EA")       # a fact
VALUE = hx("FBF3E2")       # a value sentence
DARK = tint("ink", 0.25)   # a dark bar of a genome
LIGHT = tint("ink", 0.88)  # a light bar of a genome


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
    box(c, x0, y0, x1, y1, fill=hx("CDD1D8"), width=1.4)


# ------------------------------------------------------------------------------------------ small drawings
def bars(c, x, y, pattern, dx=0.1, h=0.17):
    """A genome as a row of dark and light bars: pattern is a string of 1 (dark) and 0 (light)."""
    for k, bit in enumerate(pattern):
        box(c, x + k * dx, y - h / 2, x + (k + 0.72) * dx, y + h / 2, fill=DARK if bit == "1" else LIGHT, width=0.5)


def door(c, x, y, wide=0.5, high=0.95, state="shut"):
    """A door with its foot in the middle at (x, y): shut, chain (a gap held by a chain) or open."""
    a, b, t = x - wide / 2, x + wide / 2, y + high
    box(c, a - 0.06, y, b + 0.06, t + 0.06, fill=tint("series5", 0.88), width=1.0)
    box(c, a, y, b, t, fill="white" if state == "shut" else tint("ink", 0.35), width=1.0)
    edge = {"shut": b, "chain": a + 0.8 * wide, "open": a + 0.3 * wide}[state]
    drop = {"shut": 0.0, "chain": 0.05, "open": 0.13}[state]
    leaf = tint("series5", 0.7)
    c.path([(a, y), (edge, y - drop), (edge, t - drop), (a, t)], closed=True, color="ink", width=1.0, fill=leaf)
    if state == "open":
        c.circle((edge - 0.035, y + 0.4 * high), 0.02, color="ink", width=0.6, fill="white")
        return
    c.circle((edge - 0.07, y + 0.42 * high), 0.03, color="ink", width=0.7, fill="white")
    if state == "chain":
        for k in range(5):
            c.circle((edge - 0.05 + 0.05 * k, y + 0.68 * high - 0.012 * (2 - abs(2 - k))), 0.027, color="ink", width=1.0,
                     fill="white")


def letter(c, x, y, wide=0.34, high=0.22):
    """A closed letter with its middle at (x, y)."""
    a, b, d, t = x - wide / 2, x + wide / 2, y - high / 2, y + high / 2
    box(c, a, d, b, t, fill="white")
    c.path([(a, t), (x, y - 0.1 * high), (b, t)], color="ink", width=1.0)


def padlock(c, x, y, s=0.3):
    """A closed padlock with its foot at (x, y)."""
    r = 0.3 * s
    c.spline([(x - r, y + 0.65 * s), (x - r, y + 1.0 * s), (x, y + 1.25 * s), (x + r, y + 1.0 * s), (x + r, y + 0.65 * s)],
             color="ink", width=2.0)
    box(c, x - 0.5 * s, y, x + 0.5 * s, y + 0.7 * s, fill=tint("series5", 0.7))
    c.circle((x, y + 0.38 * s), 0.09 * s, color="ink", width=0.6, fill="ink")
