"""Helpers shared by the figures of F4, Chapter 7, "Variation is the news"."""

import math

from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def stop_path(c, stops):
    """The path of a chapter map, with the geometry that all the maps of F4 share: five stops, each with an icon in a
    ring, a number between the ring and the path, and a two-line title close under the path.

    `stops` holds (icon, number, [title lines]); an icon is a function (c, x, y) that keeps within 0.27 of its centre,
    in a ring of radius 0.32.
    """
    u = 0.32 / 0.528          # the shared geometry has stops 2 apart and rings of radius 0.528
    c.path([(0.2 * u, 0), (9.8 * u, 0)], color="muted", width=1.2, arrow="->")
    for k, (icon, num, title) in enumerate(stops):
        x, y = (1 + 2 * k) * u, 1.12 * u
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, y), 0.32, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, y)
        c.text((x, 0.1 * u), num, pos="above", size="footnotesize", color="mutedtext")
        for j, line in enumerate(title):
            c.text((x, (-0.12 - 0.34 * j) * u), line, pos="below", size="footnotesize")


def leaf(c, cx, cy, length, color="ink"):
    """A small leaf lying on its side, a pointed blade on a short stalk, `length` long and centred on (cx, cy)."""
    a = cx - length / 2
    stalk = 0.05
    b = a + stalk
    half = 0.052
    blade = length - stalk
    up = [(b + blade * t, cy + half * 4 * t * (1 - t) * (1.25 - 0.5 * t)) for t in (k / 12 for k in range(13))]
    down = [(x, 2 * cy - y) for x, y in reversed(up)]
    c.segment((a, cy), (b, cy), color=color, width=0.8)
    c.path(up + down, color=color, width=0.7, closed=True, fill=tint("ink", 0.88))


def mouse(c, cx, cy, s=1.0, color="ink"):
    """A small mouse, facing right, about 0.2 in long at s = 1."""
    pts = [(-0.08, -0.04), (-0.075, 0.02), (-0.02, 0.05), (0.04, 0.03), (0.09, -0.02), (0.08, -0.04)]
    c.path([(cx + s * x, cy + s * y) for x, y in pts], color=color, width=0.8, closed=True, fill=tint("ink", 0.8))
    c.circle((cx + s * 0.035, cy + s * 0.05), s * 0.022, color=color, width=0.7, fill=tint("ink", 0.8))
    c.path([(cx - s * 0.08, cy - s * 0.03), (cx - s * 0.12, cy - s * 0.01), (cx - s * 0.15, cy - s * 0.035)],
           color=color, width=0.7)


def elephant(c, cx, cy, s=1.0, color="ink"):
    """A small elephant, facing right, about 0.44 in long at s = 1."""
    pts = [(-0.19, -0.16), (-0.19, 0.05), (-0.14, 0.12), (0.02, 0.13), (0.07, 0.11), (0.12, 0.14), (0.18, 0.09),
           (0.2, 0.0), (0.2, -0.12), (0.16, -0.12), (0.155, -0.02), (0.08, -0.03), (0.08, -0.16), (0.02, -0.16),
           (0.02, -0.07), (-0.11, -0.07), (-0.11, -0.16)]
    c.path([(cx + s * x, cy + s * y) for x, y in pts], color=color, width=0.8, closed=True, fill=tint("ink", 0.8))
    c.circle((cx + s * 0.075, cy + s * 0.05), s * 0.045, color=color, width=0.7, fill=tint("ink", 0.8))


def bars(c, x0, ybase, heights, binw, color="ink", fill=None, gap=0.01):
    """A row of histogram bars, left edge at x0, sitting on the line y = ybase."""
    for k, h in enumerate(heights):
        if h <= 0:
            continue
        left = x0 + k * binw + gap
        right = x0 + (k + 1) * binw - gap
        c.rounded_rect(left, ybase, right, ybase + h, 0.005, color=color, width=0.8, fill=fill)


def mound(n, peak, sigma=None):
    """A short list of n bar heights in a single symmetric mound, the tallest near `peak`; `sigma`, the spread of
    the mound, is counted in bars."""
    mid = (n - 1) / 2
    sigma = sigma or n / 5
    return [peak * math.exp(-((k - mid) ** 2) / (2 * sigma ** 2)) for k in range(n)]


def spread(heights):
    """The standard deviation of a histogram, counted in bars."""
    total = sum(heights)
    mean = sum(k * h for k, h in enumerate(heights)) / total
    return math.sqrt(sum(h * (k - mean) ** 2 for k, h in enumerate(heights)) / total)


def axis(c, x0, x1, ybase, color="mutedtext"):
    """A plain horizontal base line for a histogram."""
    c.segment((x0, ybase), (x1, ybase), color=color, width=1.0)
