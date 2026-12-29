"""The body that all chapters of A2 share: true outlines of the parts of the human body from the data set of the shared outlines of this volume (BodyParts3D, CC BY 4.0), drawn on the canvas of the handbook.

A part has a name of two words with a slash between them: the group, which is one file of the data set, and the part. The README of the data set lists them. Write the name as one plain string in the program of the figure. So the record of the figure depends on the files of the groups that it uses and on no other file. Do not write the name of a group in this helper.

One unit of the outlines is one millimetre. The point (0, 0) is the ground below the middle of the body; in the side view it is the ground below the hip joint. The front view shows the right side of the body at the left of the picture. In the side view the face looks to the left.

    b = Body(c, view="front", at=(0, 0), s=1 / 500)      # 500 mm of the body are one unit of the canvas
    b.draw("GROUP/PART", fill=TONE["bone"])              # draw one part; more names draw more parts
    c.label(b.mid("GROUP/PART"), "the word", pos="right")
"""

import functools
import json
import os

import numpy as np

from bhb.figlib import tint

FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "A2", "body-outlines", "extract")

# Calm fills with one meaning each in all chapters. A label or the outline tells the part too, never the colour only.
TONE = {
    "skin": tint("membrane", 0.93),
    "bone": tint("membrane", 0.80),
    "nerve": tint("wall", 0.55),
    "air": tint("water", 0.75),
    "blood": tint("energy", 0.45),        # the heart and the arteries
    "return": tint("dna", 0.50),          # the veins
    "gut": tint("rna", 0.72),
    "gland": tint("signal", 0.70),        # the glands that make hormones
    "filter": tint("protein", 0.62),      # the kidneys and the ways of the urine
    "meat": tint("energy", 0.74),         # skeletal muscle
    "liver": tint("rna", 0.50),
    "plain": tint("ink", 0.90),
}


@functools.lru_cache(maxsize=None)
def group(name):
    """The parts of one file of the data set."""
    with open(os.path.join(FOLDER, name + ".json"), encoding="utf-8") as f:
        return json.load(f)["parts"]


def outlines(name, view="front", side=None):
    """The shapes of a part in millimetres. A shape is a list of rings (arrays of points): the outer edge, then the holes. view is "front", "side" or "cut"; side is "left", "right" or None for both."""
    first, part = name.split("/")
    try:
        sides = group(first)[part][view]
    except KeyError:
        raise KeyError(f"no outline {name} in the view {view}; parts: {', '.join(sorted(group(first)))}") from None
    if side is not None and side not in sides:
        raise KeyError(f"{name} in the view {view} has the sides {', '.join(sides)}")
    return [[np.asarray(r, float).reshape(-1, 2) for r in shape] for k, v in sides.items() if side in (None, k) for shape in v]


class Body:
    """A place on the canvas for the body. The point `about` of the body (in mm) lies at `at` on the canvas, and one mm is `s` units of the canvas."""

    def __init__(self, c, view="front", at=(0.0, 0.0), s=1.0, about=(0.0, 0.0)):
        self.c, self.view, self.s = c, view, float(s)
        self.at, self.about = np.asarray(at, float), np.asarray(about, float)

    def p(self, u, v):
        """The point (u, v) of the body, in mm, on the canvas."""
        return tuple(self.at + self.s * (np.array([u, v], float) - self.about))

    def draw(self, *names, side=None, fill=None, color="ink", width=0.6, opacity=None, layer=None, spline=True):
        """Draw parts one after the other, the first one at the back. fill is a TONE, a tint() or None; color=None draws no line."""
        more = {} if layer is None else {"layer": layer}
        for name in names:
            for shape in outlines(name, self.view, side):
                rings = [self.at + self.s * (r - self.about) for r in shape]
                self.c.shapes(rings, color=color, width=width, fill=fill, opacity=opacity, spline=spline, **more)
        return self

    def box(self, name, side=None):
        """The box (x0, y0, x1, y1) of a part on the canvas."""
        pts = np.concatenate([s[0] for s in outlines(name, self.view, side)])
        return (*self.p(*pts.min(0)), *self.p(*pts.max(0)))

    def mid(self, name, side=None):
        """A point inside a part, at half its height, on the canvas: a place for a label or for the end of a leader. Take side="left" or "right" for a paired part. If another part covers the point, give the point yourself with p()."""
        rings = [s[0] for s in outlines(name, self.view, side)]
        v = (min(r[:, 1].min() for r in rings) + max(r[:, 1].max() for r in rings)) / 2 + 0.01
        spans = []
        for a in rings:
            b = np.roll(a, -1, axis=0)
            hit = (a[:, 1] > v) != (b[:, 1] > v)
            a, b = a[hit], b[hit]
            us = np.sort(a[:, 0] + (v - a[:, 1]) / (b[:, 1] - a[:, 1]) * (b[:, 0] - a[:, 0]))
            spans += [(q - p, (p + q) / 2) for p, q in zip(us[::2], us[1::2])]
        if not spans:                         # the part has a gap at half its height
            x0, y0, x1, y1 = self.box(name, side)
            return (x0 + x1) / 2, (y0 + y1) / 2
        return self.p(max(spans)[1], v)

    def bar(self, u, v, long, label, width=1.6):
        """A scale bar of `long` mm with its left end at the point (u, v) of the body."""
        a, b = self.p(u, v), self.p(u + long, v)
        self.c.segment(a, b, width=width)
        self.c.text(((a[0] + b[0]) / 2, a[1]), label, pos="below")
