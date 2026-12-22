"""C1, Chapter 10, fig:lab-setup (06-watch-it-yourself.md). The home kit for watching a chloroplast stream: give the
plant light first, lay one young leaf whole in a drop under a cover, and light it from below. Not to scale. Matches
the phone-and-clip-lens kit of the Chapter 2 lab. Our own drawing."""

import numpy as np

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

from _c1_10 import PLASTID, WATER, MEMBRANE

CODE = "C1"

GLASS = tint(WATER, 0.18)      # a pale blue for glass and water


def leaf(c, cx, cy, s, ang=0.0):
    """A small pointed leaf, green, with a midrib."""
    t = np.linspace(0, 2 * np.pi, 60)
    xs = s * np.cos(t)
    ys = 0.42 * s * np.sin(t) * (0.5 + 0.5 * np.cos(t / 2) ** 2)
    ca, sa = np.cos(ang), np.sin(ang)
    pts = np.stack([cx + xs * ca - ys * sa, cy + xs * sa + ys * ca], axis=1)
    c.path(pts, color=PLASTID, width=0.9, fill=tint(PLASTID, 0.55), closed=True, smooth=True)
    c.segment((cx - s * ca, cy - s * sa), (cx + s * ca, cy + s * sa), color=PLASTID, width=0.7)


def windowsill(c, x):
    """A sprig of waterweed in a jar on a sunny sill, out of direct sun."""
    # the window frame and a low sun outside
    c.rounded_rect(x + 0.3, 3.0, x + 9.0, 15.5, 0.3, color="muted", width=1.0)
    c.segment((x + 4.6, 3.0), (x + 4.6, 15.5), color="muted", width=0.8)
    c.segment((x + 0.3, 9.2), (x + 9.0, 9.2), color="muted", width=0.8)
    c.circle((x + 7.2, 13.0), 1.2, color="muted", width=1.0)
    for a in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        c.segment((x + 7.2 + 1.5 * np.cos(a), 13.0 + 1.5 * np.sin(a)),
                  (x + 7.2 + 2.1 * np.cos(a), 13.0 + 2.1 * np.sin(a)), color="muted", width=0.6)
    # the sill
    c.polygon([(x - 0.5, 2.0), (x + 10.0, 2.0), (x + 10.0, 3.0), (x - 0.5, 3.0)],
              fill=tint(MEMBRANE, 0.4), color="ink", width=0.7)
    # the jar with water
    c.rounded_rect(x + 2.4, 3.0, x + 6.6, 8.2, 0.4, color="ink", width=0.9)
    c.polygon([(x + 2.5, 3.1), (x + 6.5, 3.1), (x + 6.5, 7.0), (x + 2.5, 7.0)], fill=GLASS, color=None)
    c.segment((x + 2.5, 7.0), (x + 6.5, 7.0), color=WATER, width=0.7)
    # the waterweed sprig
    stem = np.stack([x + 4.5 + 0.3 * np.sin(np.linspace(0, 3, 24)), np.linspace(3.4, 10.4, 24)], axis=1)
    c.path(stem, color=PLASTID, width=1.1, smooth=True)
    for yy, sgn in [(5.2, -1), (6.4, 1), (7.6, -1), (8.8, 1)]:
        leaf(c, x + 4.5 + sgn * 0.9, yy, 1.1, ang=sgn * 0.5 + np.pi / 2)
    c.text((x + 4.6, 1.2), "give it light first", pos="below", color="ink")
    c.text((x + 7.2, 10.0), "bright, not direct sun", pos="above", color="mutedtext", size="footnotesize")


def one_leaf(c, x):
    """One young leaf, whole, flat in a drop of water under a cover."""
    base = 4.0
    # the slide
    c.polygon([(x, base), (x + 9.5, base), (x + 9.5, base + 1.0), (x, base + 1.0)],
              fill=GLASS, color="ink", width=0.8)
    # the drop of water, a flat dome
    dome = [(x + 2.0, base + 1.0)]
    xs = np.linspace(x + 2.0, x + 7.5, 30)
    dome += [(xx, base + 1.0 + 1.6 * np.sin(np.pi * (xx - (x + 2.0)) / 5.5)) for xx in xs]
    c.path(dome + [(x + 7.5, base + 1.0)], color=WATER, width=0.8, fill=tint(WATER, 0.28), closed=True, smooth=True)
    # the cover slip, a thin bar on top
    c.segment((x + 2.6, base + 2.5), (x + 6.9, base + 2.5), color="muted", width=1.6)
    # the single small leaf, whole, lying flat
    leaf(c, x + 4.75, base + 1.7, 2.1, ang=0.0)
    c.text((x + 4.75, 1.2), "one young leaf, whole", pos="below", color="ink")
    c.text((x + 4.75, base + 3.0), "cover", pos="above", color="mutedtext", size="footnotesize")
    c.text((x + 8.4, base + 1.3), "drop of water", pos="right", color="mutedtext", size="footnotesize")


def phone_lamp(c, x):
    """A phone with a clip lens above the slide, a lamp through white paper below."""
    # the phone, held flat above
    c.rounded_rect(x + 1.5, 13.0, x + 8.5, 15.0, 0.3, fill=tint("ink", 0.85), color="ink", width=0.9)
    c.circle((x + 5.0, 12.4), 0.6, color="ink", width=0.9)       # the clip lens, below the phone
    c.text((x + 8.6, 14.0), "phone and clip lens", pos="right", color="mutedtext", size="footnotesize")
    # the slide on a small stand
    c.polygon([(x + 1.0, 8.0), (x + 9.0, 8.0), (x + 9.0, 8.8), (x + 1.0, 8.8)], fill=GLASS, color="ink", width=0.8)
    leaf(c, x + 5.0, 8.4, 1.4, ang=0.0)
    c.segment((x + 2.0, 8.0), (x + 2.0, 5.5), color="muted", width=0.8)
    c.segment((x + 8.0, 8.0), (x + 8.0, 5.5), color="muted", width=0.8)
    # the white paper and the lamp below, light shining up (the key: light from below)
    c.polygon([(x + 2.2, 4.8), (x + 7.8, 4.8), (x + 7.8, 5.3), (x + 2.2, 5.3)], fill="white", color="muted", width=0.7)
    c.circle((x + 5.0, 2.6), 1.0, color="muted", width=0.9)      # the lamp
    for xx in (x + 3.4, x + 5.0, x + 6.6):
        c.arrow((xx, 4.2), (xx, 7.6), color="accent", width=1.2)
    c.text((x + 5.0, 1.2), "light from below", pos="below", color="accent")
    c.text((x + 8.0, 3.4), "lamp, white paper", pos="right", color="mutedtext", size="footnotesize")


@figure("c1-10-lab-setup", size=(5.0, 3.1), aspect="equal",
        alt="Three scenes of a home kit, not to scale. Left: a sprig of waterweed in a jar of water on a windowsill, "
            "bright but out of direct sun, labelled give it light first. Middle: one young leaf lying whole in a drop "
            "of water on a glass slide under a cover. Right: a phone with a clip lens held above the slide, a lamp "
            "shining up through white paper from below, with rust-red arrows marking that the light comes from below.")
def lab_setup(c):
    windowsill(c, 0.0)
    one_leaf(c, 12.0)
    phone_lamp(c, 23.5)
    not_to_scale(c, (33.5, 16.5), pos="left")
