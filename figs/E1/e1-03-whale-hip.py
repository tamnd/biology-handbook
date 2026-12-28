"""E1, Chapter 3, fig:e1-03-whale-hip. The small hind parts of whales: the hip bone of a whale of today inside the body wall,
and the short but whole hind leg of Basilosaurus (gingerich1990). Drawings, not to scale."""

from _e1_03 import bone, chain, pebble, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5


def leg_bone(c, p, q, a, b, a2=None):
    bone(c, p, q, a, b, "accent", end2=a2, fill=tint("accent", 0.55))


@figure("e1-03-whale-hip", size=(W, H), aspect="equal",
        alt="Two drawings of whales with a round window that enlarges the hind part. Top: a whale of today with a flipper, a "
            "tail fluke and no hind leg outside. Inside the body wall, below the backbone, lies one small curved hip bone, "
            "and the window shows that it touches nothing of the backbone. Bottom: Basilosaurus, with a long body like an "
            "eel and a tiny hind leg that stands out. Its window shows a hip bone, a thigh bone, a knee cap, two shin "
            "bones and a foot with toes.")
def whale_hip(c):
    c.view(0, W, 0, H)
    body = dict(color="ink", width=1.1, closed=True, fill=tint("muted", 0.90))
    # a whale of today
    c.spline([(0.12, 2.52), (0.18, 2.78), (0.55, 2.98), (1.10, 3.02), (1.75, 2.94), (2.35, 2.78), (2.80, 2.70), (3.06, 2.78),
              (3.17, 2.94), (3.02, 3.02), (2.84, 3.13), (3.02, 3.14), (3.26, 3.08), (3.50, 3.13), (3.68, 3.10), (3.48, 3.00),
              (3.32, 2.92), (3.20, 2.68), (2.92, 2.52), (2.35, 2.34),
              (1.70, 2.20), (1.05, 2.16), (0.50, 2.24), (0.20, 2.38)], **body)
    c.circle((0.52, 2.55), 0.025, color="ink", width=0.5, fill="ink")
    c.spline([(0.92, 2.30), (1.10, 2.10), (1.34, 1.94), (1.42, 1.98), (1.32, 2.16), (1.14, 2.34)], **body)
    c.path([(0.75, 2.76), (1.30, 2.74), (1.90, 2.68), (2.50, 2.60), (2.88, 2.62), (3.14, 2.76), (3.23, 2.92)], color="muted", width=2.2)
    bone(c, (1.98, 2.45), (2.20, 2.47), 0.026, 0.014, "accent", fill="accent")
    # Basilosaurus
    c.spline([(0.12, 0.72), (0.16, 0.82), (0.45, 0.98), (0.80, 1.00), (1.30, 1.02), (1.90, 0.98), (2.50, 0.90), (2.90, 0.88), (3.10, 0.96),
              (3.19, 1.10), (3.04, 1.17), (2.88, 1.26), (3.04, 1.27), (3.26, 1.22), (3.48, 1.27), (3.64, 1.25), (3.46, 1.16),
              (3.32, 1.08), (3.20, 0.86), (2.96, 0.72), (2.50, 0.66), (1.90, 0.62),
              (1.30, 0.58), (0.80, 0.58), (0.45, 0.62), (0.20, 0.66)], **body)
    c.circle((0.42, 0.85), 0.022, color="ink", width=0.5, fill="ink")
    c.spline([(0.88, 0.64), (0.98, 0.48), (1.14, 0.38), (1.20, 0.43), (1.10, 0.58), (1.02, 0.68)], **body)
    c.path([(0.70, 0.84), (1.30, 0.84), (1.90, 0.82), (2.50, 0.78), (2.90, 0.80), (3.14, 0.92), (3.24, 1.08)], color="muted", width=2.0)
    leg_bone(c, (2.40, 0.70), (2.35, 0.60), 0.018, 0.012)
    leg_bone(c, (2.35, 0.59), (2.42, 0.51), 0.014, 0.010)
    leg_bone(c, (2.42, 0.50), (2.37, 0.42), 0.014, 0.010)
    # the windows
    for (x, y), p in (((4.55, 2.62), (2.09, 2.46)), ((4.55, 0.86), (2.39, 0.58))):
        c.circle(p, 0.19, color="muted", width=0.8)
        c.segment((p[0] + 0.12, p[1] - 0.148), (x - 0.30, y - 0.63), color="muted", width=0.6)
        c.circle((x, y), 0.70, color="muted", width=1.0, fill="white")
    x, y = 4.55, 2.62
    c.spline([(x - 0.46, y + 0.02), (x - 0.42, y + 0.10), (x - 0.15, y + 0.09), (x + 0.12, y + 0.14), (x + 0.44, y + 0.24),
              (x + 0.50, y + 0.17), (x + 0.20, y + 0.03), (x + 0.02, y - 0.03), (x - 0.02, y - 0.10), (x - 0.10, y - 0.04),
              (x - 0.30, y - 0.02)], color="accent", width=0.9, closed=True, fill=tint("accent", 0.55))
    c.text((x, y - 0.32), "hip bone", pos="center")
    x, y = 4.55, 0.86
    c.spline([(x + 0.42, y + 0.44), (x + 0.36, y + 0.50), (x + 0.10, y + 0.40), (x - 0.16, y + 0.46), (x - 0.20, y + 0.39),
              (x + 0.06, y + 0.29), (x + 0.22, y + 0.33)], color="accent", width=0.9, closed=True, fill=tint("accent", 0.55))
    leg_bone(c, (x + 0.04, y + 0.27), (x - 0.20, y + 0.02), 0.050, 0.030, 0.050)
    pebble(c, x - 0.28, y + 0.01, 0.030, color="accent", fill=tint("accent", 0.55))
    leg_bone(c, (x - 0.19, y - 0.03), (x - 0.02, y - 0.26), 0.040, 0.022, 0.030)
    leg_bone(c, (x - 0.12, y - 0.01), (x + 0.04, y - 0.23), 0.018, 0.012, 0.016)
    pebble(c, x - 0.00, y - 0.31, 0.050, 0.028, color="accent", turn=-20, fill=tint("accent", 0.55))
    for k, a in enumerate((-12, -25, -38)):
        p = (x + 0.04 - 0.05 * k, y - 0.37 + 0.015 * k)
        chain(c, p, a, [0.09, 0.06], 0.014, "accent", gap=0.008)
    c.text((0.12, 3.36), r"\textbf{a whale of today}", pos="right")
    c.text((0.12, 1.28), r"\textit{Basilosaurus}", pos="right")
    c.text((2.10, 0.20), "a small hind leg", pos="center")
    c.text((2.10, 1.98), "no hind leg outside", pos="center")
