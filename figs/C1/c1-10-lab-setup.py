"""C1, Chapter 10, fig:lab-setup (06-watch-it-yourself.md). The home kit for watching a chloroplast stream: give the
plant light first, lay one young leaf whole in a drop under a cover, and light it from below. Not to scale. Matches
the phone-and-clip-lens kit of the Chapter 2 lab. Our own drawing."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_10 import PLASTID, WATER, lead


CODE = "C1"

GLASS = tint(WATER, 0.18)      # a pale blue for glass and water


def leaf(c, at, long, angle):
    """A small pointed leaf of waterweed with its midrib."""
    t = np.linspace(0, 1, 30)
    w = 0.17 * long * np.sin(np.pi * t ** 0.8) ** 0.8
    pts = np.vstack([np.stack([t * long, w], axis=1), np.stack([t * long, -w], axis=1)[::-1]])
    c.polygon(shape.place(pts, at, angle), fill=tint(PLASTID, 0.5), color=PLASTID, width=0.8)
    c.polyline(shape.place(np.array([(0, 0), (0.9 * long, 0)]), at, angle), color=PLASTID, width=0.6)


@figure("c1-10-lab-setup", size=(5.2, 2.6), aspect="equal",
        alt="Three scenes of a home kit, not to scale. Left: a sprig of waterweed in a jar of water on a windowsill, "
            "bright but out of direct sun, labelled give it light first. Middle: one young leaf lying whole in a drop "
            "of water on a glass slide under a cover. Right: a phone with a clip lens held above the slide, a lamp "
            "shining up through white paper from below, with rust-red arrows marking that the light comes from below.")
def lab_setup(c):
    inches(c, 5.2, 2.6)
    # Left: a sprig in a jar on a sunny windowsill.
    c.rounded_rect(0.12, 0.62, 1.42, 2.1, 0.03, color="muted", width=1.2)
    c.segment((0.77, 0.62), (0.77, 2.1), color="muted", width=0.8)
    c.segment((0.12, 1.5), (1.42, 1.5), color="muted", width=0.8)
    c.circle((1.12, 1.84), 0.11, fill=tint("energy", 0.4), color="energy", width=0.8)
    for a in range(0, 360, 45):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.segment(tuple(np.array([1.12, 1.84]) + 0.14 * d), tuple(np.array([1.12, 1.84]) + 0.19 * d), color="energy", width=0.8)
    c.polygon([(0.02, 0.5), (1.52, 0.5), (1.52, 0.62), (0.02, 0.62)], fill=tint("wall", 0.5), color="ink", width=0.8)
    c.polygon([(0.42, 0.62), (0.98, 0.62), (0.98, 1.4), (0.42, 1.4)], fill="white", color=None)
    c.polygon([(0.43, 0.64), (0.97, 0.64), (0.97, 1.28), (0.43, 1.28)], fill=tint(WATER, 0.82), color=None)
    c.segment((0.43, 1.28), (0.97, 1.28), color=WATER, width=0.8)
    stem = shape.spline(np.array([(0.68, 0.68), (0.71, 0.9), (0.68, 1.12), (0.71, 1.34), (0.69, 1.44)]))
    c.polyline(stem, color=PLASTID, width=1.6)
    for y in (0.78, 0.93, 1.08, 1.23, 1.36):
        x = float(np.interp(y, stem[:, 1], stem[:, 0]))
        for a in (28, 152, -12, 192):
            leaf(c, (x, y), 0.18, a)
    c.path([(0.42, 1.42), (0.42, 0.63), (0.98, 0.63), (0.98, 1.42)], color="ink", width=1.2)
    lines(c, (0.77, 0.42), r"first some hours\\in the light", pos="below", gap=0)
    # Middle: the leaf on its slide, from above.
    c.polygon([(1.86, 0.95), (3.3, 0.95), (3.3, 1.45), (1.86, 1.45)], fill=tint(WATER, 0.93), color="ink", width=1.0)
    c.polygon(shape.place(shape.blob(0.2, 0.18, rough=0.04, rs=shape.rng("drop")), (2.58, 1.2)), fill=tint(WATER, 0.7), color=WATER, width=0.9)
    c.polygon([(2.36, 0.98), (2.8, 0.98), (2.8, 1.42), (2.36, 1.42)], color="ink", width=1.0)
    leaf(c, (2.42, 1.2), 0.32, 0)
    lead(c, (2.2, 1.82), (2.54, 1.22))
    lines(c, (2.2, 1.82), r"one small leaf,\\whole", pos="above", color=PLASTID, gap=1)
    lead(c, (3.02, 1.66), (2.8, 1.38))
    c.text((3.05, 1.66), "cover", pos="above", gap=1)
    lead(c, (2.9, 0.72), (2.7, 1.07))
    c.text((2.95, 0.72), "drop of water", pos="below", color=WATER, gap=1)
    c.text((2.05, 0.93), "slide", pos="below", gap=1)
    # Right: phone, clip lens, slide, paper and lamp, from the side.
    x = 3.95
    c.rounded_rect(x - 0.36, 1.98, x + 0.36, 2.07, 0.03, fill=tint("ink", 0.6), color="ink", width=1.0)
    c.polygon([(x - 0.07, 1.8), (x + 0.07, 1.8), (x + 0.1, 1.98), (x - 0.1, 1.98)], fill=tint(WATER, 0.8), color="ink", width=1.0)
    c.polygon([(x - 0.4, 1.5), (x + 0.4, 1.5), (x + 0.4, 1.55), (x - 0.4, 1.55)], fill=tint(WATER, 0.8), color="ink", width=0.8)
    c.segment((x - 0.09, 1.585), (x + 0.09, 1.585), color=PLASTID, width=2.2)
    c.segment((x - 0.4, 1.12), (x + 0.4, 1.12), color="ink", width=1.6)
    c.circle((x, 0.62), 0.13, fill=tint("energy", 0.5), color="energy", width=1.0)
    c.polygon([(x - 0.07, 0.36), (x + 0.07, 0.36), (x + 0.06, 0.5), (x - 0.06, 0.5)], fill=tint("ink", 0.6), color="ink", width=0.8)
    for u in (-0.16, 0, 0.16):
        c.arrow((x + u, 0.8), (x + 1.2 * u, 1.07), color="energy", width=1.0)
        c.arrow((x + 1.2 * u, 1.17), (x + 0.9 * u, 1.46), color="energy", width=1.0)
    for y, words, q in ((2.02, "phone", 0.38), (1.8, "clip lens", 0.1), (1.52, "slide", 0.42), (1.12, "white paper", 0.42), (0.62, "lamp", 0.15)):
        c.segment((x + q, y if words != "clip lens" else 1.86), (4.4, y), color="muted", width=0.5)
        c.text((4.42, y), words, pos="right", gap=0)
