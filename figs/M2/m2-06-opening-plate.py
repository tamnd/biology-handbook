"""M2, Chapter 6, fig:m2-06-opening-plate. A window in winter, and a ring drawn with a finger in the mist of a breath."""

import numpy as np
from _m2_06 import inch, tint
from bhb.figlib import figure

W, H = 5.1, 3.1
NIGHT, FOG = "#22303F", "#AEBBC6"
PATCH = np.array([3.45, 1.66])


@figure(
    "m2-06-opening-plate",
    size=(5.33, 3.35),
    alt=(
        "A window at night, seen from inside, with a dark blue sky and falling snow behind it. A person seen from behind stands at"
        " the lower left. On the right pane lies a pale round patch of mist from a breath. In the mist a finger has drawn a ring with"
        " an arrow head that runs clockwise, with two dots that go in at the top and two dots that go out on the right."
    ))
def plate(c):
    inch(c)
    rs = np.random.RandomState(6)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=NIGHT, color=None)
    snow = np.stack([rs.uniform(0.1, W - 0.1, 90), rs.uniform(0.1, H - 0.1, 90)], axis=1)
    for p in snow:
        c.circle(p, rs.choice([0.012, 0.018, 0.026]), n=14, fill="#E8EEF3", color="#E8EEF3", width=0.1, layer=2)
    # the mist: soft steps from the night to the pale middle
    t = np.linspace(0, 2 * np.pi, 120)
    for k in np.linspace(0, 1, 22):
        r = 1.18 - 0.42 * k
        edge = r * (1 + 0.035 * np.sin(3 * t + 0.6) + 0.025 * np.sin(5 * t + 2))
        a, b = np.array([int(NIGHT[i:i + 2], 16) for i in (1, 3, 5)]), np.array([int(FOG[i:i + 2], 16) for i in (1, 3, 5)])
        mix = "#" + "".join(f"{int(round(v)):02X}" for v in a + (b - a) * k**1.3)
        c.path(PATCH + np.stack([1.06 * edge * np.cos(t), edge * np.sin(t)], axis=1), closed=True, fill=mix, color=None, layer=3)
    # drawn with a finger
    a = np.radians(np.linspace(75, -245, 90))
    r = 0.42 + 0.012 * np.sin(4 * a)
    ring = PATCH + np.stack([r * np.cos(a), r * np.sin(a)], axis=1)
    c.path(ring, color=NIGHT, width=6.0, layer=4)
    tip, d = ring[-1], ring[-1] - ring[-4]
    d = d / np.hypot(*d)
    n = np.array([-d[1], d[0]])
    c.path([tip - 0.17 * d + 0.13 * n, tip + 0.05 * d, tip - 0.17 * d - 0.13 * n], color=NIGHT, width=5.0, layer=4)
    for p in ((-0.05, 0.66), (0.13, 0.66), (0.62, 0.05), (0.62, -0.13)):
        c.circle(PATCH + p, 0.055, n=24, fill=NIGHT, color=NIGHT, width=0.3, layer=4)
    # the frame
    for x0, y0, x1, y1 in ((-0.1, -0.1, W + 0.1, 0.05), (-0.1, H - 0.05, W + 0.1, H + 0.1), (-0.1, -0.1, 0.05, H + 0.1),
                           (W - 0.05, -0.1, W + 0.1, H + 0.1), (W / 2 - 0.62, 0.05, W / 2 - 0.5, H - 0.05)):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#E9E2D6", color="#8C8374", width=0.6, layer=5)
    # the person, from behind, with a woollen hat
    x, y, s = 1.05, 0.62, 1.9
    body = [(-0.5, -0.42), (-0.46, -0.16), (-0.24, 0.0), (0, 0.04), (0.24, 0.0), (0.46, -0.16), (0.5, -0.42)]
    low = -0.72 / s
    body = [(a, max(b, low)) for a, b in body]
    c.spline([(x + s * a, y + s * b) for a, b in body], closed=False, color="#3A4048", fill="#59616D", width=0.8, layer=6)
    skull = [(-0.1, -0.02), (-0.18, 0.2), (-0.13, 0.4), (0, 0.46), (0.13, 0.4), (0.18, 0.2), (0.1, -0.02)]
    c.spline([(x + s * a, y + s * b) for a, b in skull], closed=True, color="#2F353D", fill="#4A3A30", width=0.8, layer=7)
    hat = [(-0.195, 0.2), (-0.17, 0.4), (0, 0.51), (0.17, 0.4), (0.195, 0.2)]
    c.spline([(x + s * a, y + s * b) for a, b in hat], color="#7C2A18", fill=tint("accent", 0.1), width=0.8, layer=8)
    c.rounded_rect(x - 0.4, y + s * 0.15, x + 0.4, y + s * 0.24, 0.05, fill=tint("accent", 0.3), color="#7C2A18", width=0.8, layer=9)
    c.circle((x, y + s * 0.55), 0.11, n=40, fill=tint("accent", 0.3), color="#7C2A18", width=0.8, layer=9)
