"""Helpers that all chapters of F2 share: a part of a canvas with its own scale, words on several lines, and the
row of stops of a chapter map."""

from bhb.figlib import Canvas, tint


class Part(Canvas):
    """A part of a canvas with its own origin and scale. The point (x, y) of the part lies at
    (at[0] + s x, at[1] + s k y) of the canvas. A circle stays round, whatever k is: its radius counts in the units of x.
    So a drawing with one unit for the time and another for the energy keeps round atoms."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0, k=1.0):
        super().__init__()
        self.base, self.at, self.s, self.k = c, at, s, k
        self.items = c.items

    def P(self, p):
        import numpy as np
        p = np.asarray(p, dtype=float)
        return self.base.P(np.asarray(self.at) + p * np.array([self.s, self.s * self.k]))

    def circle(self, c, r, **kw):
        x, y = self.at[0] + self.s * c[0], self.at[1] + self.s * self.k * c[1]
        return self.base.circle((x, y), r * self.s, **kw)

    def arc(self, c, r, a0, a1, **kw):
        x, y = self.at[0] + self.s * c[0], self.at[1] + self.s * self.k * c[1]
        return self.base.arc((x, y), r * self.s, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        x, y, s, t = *self.at, self.s, self.s * self.k
        return self.base.rounded_rect(x + s * x0, y + t * y0, x + s * x1, y + t * y1, r * s, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate\\\\\\\\law". A sidecar has the same key, with the two
    backslashes, and its translation may have another number of lines."""
    rows = words.split("\\\\")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def frame(c, wide, high, xlabel=None, ylabel=None):
    """The two axes of a graph from (0, 0), with the words under and above them."""
    c.arrow((0, 0), (wide, 0), width=0.9)
    c.arrow((0, 0), (0, high), width=0.9)
    if ylabel:
        c.text((0, high + 0.03), ylabel, pos="above")
    if xlabel:
        c.text((wide / 2, -0.24), xlabel, pos="below")


def chapter_map(c, stops, width=5.1, r=0.36, last="accent", gap=0.09):
    """The stops of a chapter in one row, in inches: a round picture for each, an arrow to the next one, and the title
    under it. A stop is (title, icon); icon(part, colour) draws in the square from -1 to 1. The last stop is in the
    colour `last`."""
    pitch = width / len(stops)
    for i, (title, icon) in enumerate(stops):
        x = i * pitch
        color = last if i == len(stops) - 1 else "ink"
        c.circle((x, 0), r, color=color, width=1.0)
        icon(Part(c, (x, 0), r * 0.72), color)
        if i:
            c.arrow((x - pitch + r + 0.04, 0), (x - r - 0.04, 0), color="muted", width=0.9)
        lines(c, (x, -r - gap), title, pos="below", gap=0)


def box_map(c, titles, lab, lab_from, bw=0.86, bh=0.86, gap=0.16):
    """The stops of a chapter as numbered boxes in one row, in inches, with the laboratory in a dashed box under the
    box `lab_from` (counted from 1)."""
    for i, title in enumerate(titles):
        x = i * (bw + gap)
        c.rounded_rect(x, 0, x + bw, bh, 0.07, fill=tint("water", 0.75), color="ink", width=0.9)
        c.text((x + bw / 2, bh - 0.13), str(i + 1), color="muted")
        lines(c, (x + bw / 2, (bh - 0.2) / 2), title)
        if i:
            c.arrow((x - gap + 0.02, bh / 2), (x - 0.02, bh / 2), width=0.9)
    xm = (lab_from - 1) * (bw + gap) + bw / 2
    c.arrow((xm, -0.02), (xm, -0.22), width=0.9)
    c.rounded_rect(xm - 0.72, -0.68, xm + 0.72, -0.24, 0.07, fill=tint("plastid", 0.75), color="ink", width=0.9,
                   dash="dashed")
    lines(c, (xm, -0.46), lab)


def stairs(c, steps, foot, pitch=1.06, rise=0.24):
    """A thing across the scales, in inches: one stair for each scale with a note on it, a picture that stands on it and
    a title above, and an arrow with the words `foot` along the bottom. A step is (picture, half, title, note);
    picture(part) draws in inches around (0, 0) and reaches `half` up and down."""
    n = len(steps)
    for i, (picture, half, title, note) in enumerate(steps):
        x, top = i * pitch, i * rise
        c.rounded_rect(x - pitch / 2 + 0.03, top - 0.44, x + pitch / 2 - 0.03, top, 0.05, color="muted", width=0.8,
                       fill=tint("ink", 0.94))
        lines(c, (x, top - 0.22), note)
        picture(Part(c, (x, top + half + 0.05)))
        lines(c, (x, top + 2 * half + 0.1), title, pos="above", gap=1)
    left, right = 0.03 - pitch / 2, (n - 0.5) * pitch - 0.03
    c.arrow((left, -0.62), (right, -0.62), color="accent", width=1.1)
    c.text(((left + right) / 2, -0.64), foot, pos="below", color="accent")


def panels(c, items, foot=None, pitch=1.26, high=1.9, middle=0.05):
    """The panels of a summary in one row, in inches. A panel is (title, picture, note): the title at the top, the
    picture in the middle, the note in the accent colour at the bottom; `foot` is a line under all of them.
    picture(part) draws in inches around (0, 0)."""
    h = high / 2
    for i, (title, picture, note) in enumerate(items):
        x = i * pitch
        c.rounded_rect(x - pitch / 2 + 0.03, -h, x + pitch / 2 - 0.03, h, 0.07, color="muted", width=0.8,
                       fill=tint("ink", 0.96))
        lines(c, (x, h - 0.08), title, pos="below", gap=0)
        picture(Part(c, (x, middle)))
        if note:
            lines(c, (x, 0.27 - h), note, color="accent")
    if foot:
        c.text(((len(items) - 1) * pitch / 2, -h - 0.07), foot, pos="below", color="accent")
