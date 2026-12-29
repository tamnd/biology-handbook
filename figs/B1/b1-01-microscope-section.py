"""B1, Chapter 1, fig:b1-01-microscope-section (section 1). One of van Leeuwenhoek's microscopes cut from top to bottom, and the lens with traced rays.
Lens of the Utrecht microscope UM-1 (cocquyt2021): a near sphere 1.3 mm across, holes of 0.55 mm (specimen side) and 0.70 mm (eye side).
The rays are traced through a sphere of glass with the index 1.52 by the law of refraction. Lengths in millimetres."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, PALE, SHADE, bar, lead, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
R, N = 0.65, 1.52
F = N * R / (2 * (N - 1))          # from the middle of the ball to the focus
assert abs(F - 0.95) < 0.005


def trace(angle, xs=-F):
    """The path of a ray that leaves (xs, 0) at the angle and goes through the ball: the start, the two places on the glass, and the direction after it."""
    p = np.array([xs, 0.0])
    d = np.array([math.cos(angle), math.sin(angle)])
    out = [p]
    for a, b in ((1.0, N), (N, 1.0)):
        s = np.dot(p, d)
        disc = math.sqrt(s * s - (np.dot(p, p) - R * R))
        t = -s - disc if a == 1.0 else -s + disc
        q = p + t * d
        n = q / R if a == 1.0 else -q / R             # against the ray
        k = a / b
        ci = -np.dot(n, d)
        d = k * d + (k * ci - math.sqrt(1 - k * k * (1 - ci * ci))) * n
        d = d / np.hypot(*d)
        out.append(q)
        p = q
    return out, d


@figure("b1-01-microscope-section", size=(W, H), aspect="equal", panels=2, ratios=(1, 1.12), share=False,
        alt="Two drawings. Drawing a: the microscope from the side, cut open. Two thin upright brass plates hold a tiny glass ball in a hole near the top. A pin stands "
            "close in front of the ball on the left and carries a speck. A bent arm and a long screw below hold the pin. An eye is close behind the hole on the right. "
            "Arrows of daylight come from the left. Drawing b: the glass ball enlarged, 1.3 millimetres across, between the brass plates with the holes. Five lines spread from "
            "one point of the speck, bend at the front and at the back of the ball, and leave to the right almost side by side.")
def section(a, b):
    # (a) the whole instrument
    a.view(-21, 21, -30, 24)
    y0 = 13.0
    a.polygon(np.vstack([oval(16.2, y0, 7.6, 8.6)]), fill="white", color="ink", width=1.0)
    a.polygon(oval(9.9, y0, 1.3, 3.1), fill=GREY, color="ink", width=0.6)                    # the pupil and the lens of the eye
    a.polygon([(20.99, y0 - 12), (24, y0 - 12), (24, y0 + 12), (20.99, y0 + 12)], fill="white", color=None)
    for x in (0.0, 1.15):                                                                     # two plates with one hole
        a.polygon([(x - 0.55, -24), (x + 0.55, -24), (x + 0.55, y0 - 0.6), (x - 0.55, y0 - 0.6)], fill=PALE, color="ink", width=0.7)
        a.polygon([(x - 0.55, y0 + 0.6), (x + 0.55, y0 + 0.6), (x + 0.55, 22), (x - 0.55, 22)], fill=PALE, color="ink", width=0.7)
    a.circle((0.58, y0), 0.85, fill="accent", color="ink", width=0.5)
    # the arm, the long screw, the block and the pin
    a.polygon([(-6.6, -20.8), (-0.55, -20.8), (-0.55, -19.2), (-6.6, -19.2)], fill=GREY, color="ink", width=0.7)
    a.polygon([(-5.6, -29), (-4.4, -29), (-4.4, -1.5), (-5.6, -1.5)], fill=PALE, color="ink", width=0.7)
    for k in range(13):
        a.path([(-5.7, -18.4 + 1.2 * k), (-4.3, -17.8 + 1.2 * k)], color="ink", width=0.5)
    a.polygon(oval(-5.0, -28.6, 1.9, 1.0), fill=GREY, color="ink", width=0.7)
    a.polygon([(-7.4, -2.5), (-2.4, -2.5), (-2.4, 3.0), (-7.4, 3.0)], fill=GREY, color="ink", width=0.7)
    a.path([(-3.6, 3.0), (-3.6, y0 - 2.2), (-1.5, y0)], color="ink", width=1.4)
    a.polygon(oval(-1.35, y0, 0.45), fill="ink", color=None)
    for d in (-3.4, 0.0, 3.4):
        a.arrow((-17.5, y0 + d * 1.6), (-8.5, y0 + d), color="ink", width=1.0)
    say(a, -13.0, y0 + 9.3, "daylight")
    say(a, 11.5, y0 - 13.3, "eye")
    say(a, 7.6, -11.5, "brass plates", pos="right")
    lead(a, (7.4, -11.5), (1.9, -11.5))
    say(a, 7.6, -24.6, "screw", pos="right")
    lead(a, (7.4, -24.6), (2.6, -26.4), (-4.2, -26.4))
    say(a, -8.4, 5.6, "pin", pos="left")
    lead(a, (-8.2, 5.6), (-3.8, 6.6))
    a.path([(-18.5, -26.6), (-8.5, -26.6)], color="ink", width=1.8)
    say(a, -13.5, -26.2, "1 cm", pos="above")
    a.caption = "the whole, cut open"

    # (b) the lens and the rays
    b.view(-1.62, 1.86, -1.62, 1.62)
    ha, hb = 0.275, 0.35
    for m in (1, -1):
        # each plate is bowed round the ball and leaves a hole
        def cup(x_out, side, hole):
            r_in, r_out = R + 0.02, R + 0.17
            t0 = math.asin(hole / r_in)
            t1 = math.radians(72)
            t = np.linspace(t0, t1, 24)
            inner = np.stack([side * r_in * np.cos(t), m * r_in * np.sin(t)], axis=1)
            outer = np.stack([side * r_out * np.cos(t), m * r_out * np.sin(t)], axis=1)
            flat = [(side * 0.02, m * 0.86), (side * 0.02, m * 1.62), (side * 0.22, m * 1.62), (side * 0.22, m * 0.93)]
            return np.vstack([outer[:1], inner, flat, outer[::-1][:-1]])
        b.polygon(cup(0, -1, ha), fill=PALE, color="ink", width=0.8)
        b.polygon(cup(0, 1, hb), fill=PALE, color="ink", width=0.8)
    b.circle((0, 0), R, fill=FAINT, color="ink", width=1.0)
    for g in (-15, -7.5, 0, 7.5, 15):
        pts, d = trace(math.radians(g))
        far = pts[-1] + d * (1.80 - pts[-1][0]) / d[0]
        b.path(pts, color="accent", width=1.0)
        b.arrow(tuple(pts[-1]), tuple(far), color="accent", width=1.0)
    b.path([(-1.62, -0.42), (-F - 0.03, -0.01)], color="ink", width=2.2)
    b.circle((-F, 0), 0.045, fill="ink", color=None)
    say(b, -1.10, 0.36, "speck")
    say(b, 1.36, 0.62, "to the eye")
    say(b, 0.70, -1.02, "glass ball", pos="right")
    lead(b, (0.72, -1.0), (0.30, -0.42))
    b.path([(-1.55, -1.40), (-1.05, -1.40)], color="ink", width=1.8)
    say(b, -1.30, -1.36, "0.5 mm", pos="above")
    b.caption = "the lens, enlarged"
