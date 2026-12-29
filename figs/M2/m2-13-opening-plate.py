"""M2, Chapter 13, fig:m2-13-opening-plate. A bird, a dog and a goldfish, and the packet in which each throws nitrogen out."""

import numpy as np
from _m2_13 import ammonium, bird, dog, goldfish, inch, urea, uric
from bhb.figlib import figure, tint

GROUND = -0.02


@figure(
    "m2-13-opening-plate",
    size=(5.3, 3.1),
    alt=(
        "A bird on a stone with a white splash, above two joined rings with four full discs, uric acid. A dog that lifts"
        " a leg at a post, above urea with two full discs. A goldfish in a bowl, above the ammonium ion with one full"
        " disc."
    ))
def plate(c):
    inch(c)
    # the bird on its stone
    x = 0.0
    stone = [(-0.72, 0.0), (-0.70, 0.22), (-0.50, 0.40), (-0.14, 0.45), (0.22, 0.44), (0.52, 0.36), (0.70, 0.18), (0.73, 0.0)]
    c.path([(x + a, GROUND + b) for a, b in stone], closed=True, fill="#C9CDD3", color="muted", width=1.0)
    for p, q in (((-0.42, 0.17), (-0.2, 0.22)), ((0.3, 0.13), (0.5, 0.17)), ((-0.02, 0.09), (0.12, 0.08))):
        c.segment((x + p[0], p[1]), (x + q[0], q[1]), color="muted", width=0.7)
    splash = [(-0.54, 0.365), (-0.47, 0.43), (-0.40, 0.42), (-0.30, 0.445), (-0.22, 0.42), (-0.24, 0.35), (-0.30, 0.29), (-0.31, 0.16), (-0.35, 0.15),
              (-0.37, 0.28), (-0.42, 0.30), (-0.45, 0.21), (-0.49, 0.21), (-0.49, 0.32)]
    c.spline([(x + a, b) for a, b in splash], closed=True, fill="white", color="#59616D", width=0.9, layer=5)
    bird(c, (x + 0.14, 0.43), 0.9)
    # the dog at its post
    x = 1.85
    c.path([(x - 0.86, 0), (x - 0.86, 0.98), (x - 0.78, 1.05), (x - 0.70, 0.98), (x - 0.70, 0)], closed=True, fill="#B79B78", color="#6E4D2B", width=1.0)
    dog(c, (x + 0.12, 0.0), 0.86, lifts=True)
    t = np.linspace(0, 1, 16)
    c.path(np.stack([x - 0.33 - 0.35 * t, 0.36 - 0.16 * t**2 + 0.02 * t], axis=1), color="#D8B84A", width=1.6, layer=3)
    c.path([(x - 0.69, 0.0), (x - 0.63, 0.035), (x - 0.45, 0.04), (x - 0.38, 0.0)], closed=True, fill="#E8D58E", color="#D8B84A", width=0.8, layer=5)
    c.segment((-0.9, 0.0), (2.78, 0.0), color="muted", width=1.4)
    # the goldfish in its bowl
    x, y, r = 3.62, 0.58, 0.62
    a = np.radians(np.linspace(118, 422, 70))
    ring = np.stack([x + r * np.cos(a), y + 0.02 + r * np.sin(a) * 0.95], axis=1)
    b = np.radians(np.linspace(152, 388, 60))
    fill = np.stack([x + (r - 0.03) * np.cos(b), y + 0.02 + (r - 0.03) * np.sin(b) * 0.95], axis=1)
    c.path(fill, closed=True, fill=tint("water", 0.78), color=tint("water", 0.3), width=0.9, layer=2)
    c.path(ring, color="ink", width=1.4, layer=5)
    c.segment((x - 0.36, y + 0.565), (x + 0.36, y + 0.565), color="ink", width=1.4, layer=5)
    goldfish(c, (x + 0.05, y - 0.02), 0.66)
    c.segment((2.95, 0.0), (4.3, 0.0), color="muted", width=1.4)
    # the packets
    uric(c, -0.12, -0.72)
    urea(c, 1.85, -0.72)
    ammonium(c, 3.62, -0.72)
    for x, w in ((0.05, "uric acid"), (1.85, "urea"), (3.62, "ammonium")):
        c.text((x, -1.3), w)
