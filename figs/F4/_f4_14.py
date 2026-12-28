"""Helpers shared by the figures of F4, Chapter 14, "Lines"."""

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# The running example: air temperature in degrees Celsius and chirps of a snowy tree cricket in 15 seconds.
TEMP = [14, 16, 18, 20, 22]
CHIRP = [26, 31, 33, 37, 43]
XBAR, YBAR = 18.0, 34.0
SLOPE, INTERCEPT = 2.0, -2.0           # the least-squares line: chirp = -2 + 2 * temp


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def line(x: float) -> float:
    """The fitted chirp rate the least-squares line gives at temperature x."""
    return INTERCEPT + SLOPE * x


def scatter(c, xs, ys, color="ink", r=1.8, hollow=False):
    """Draw one point for each pair, in data coordinates."""
    for x, y in zip(xs, ys):
        c.point((x, y), color=color, r=r, hollow=hollow)
