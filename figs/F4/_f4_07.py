"""Helpers shared by the figures of F4, Chapter 7, "Variation is the news"."""

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def leaf(c, cx, cy, h=0.5, color="ink"):
    """A small leaf, a pointed blade on a short stalk, standing on (cx, cy)."""
    c.segment((cx, cy), (cx, cy + h * 0.3), color=color, width=0.8)
    c.spline([(cx, cy + h * 0.3), (cx - 0.12, cy + h * 0.7), (cx, cy + h),
              (cx + 0.12, cy + h * 0.7), (cx, cy + h * 0.3)], color=color, width=0.8, closed=True)


def bars(c, x0, ybase, heights, binw, color="ink", fill=None, gap=0.04):
    """A row of histogram bars, left edge at x0, sitting on the line y = ybase. Returns the x centres."""
    centres = []
    for k, h in enumerate(heights):
        left = x0 + k * binw + gap
        right = x0 + (k + 1) * binw - gap
        c.rounded_rect(left, ybase, right, ybase + h, 0.02, color=color, width=0.8, fill=fill)
        centres.append((left + right) / 2)
    return centres


def mound(n, peak):
    """A short list of n bar heights in a single symmetric mound, the tallest `peak` high."""
    import math
    mid = (n - 1) / 2
    return [round(peak * math.exp(-((k - mid) ** 2) / (2 * (n / 5) ** 2)), 2) for k in range(n)]


def axis(c, x0, x1, ybase, color="mutedtext"):
    """A plain horizontal base line for a histogram."""
    c.segment((x0, ybase), (x1, ybase), color=color, width=1.0)
