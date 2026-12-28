"""A1, Chapter 16, fig:a1-16-ten-strangers (09-ten-strangers.md). Ten cards, each with an animal of another phylum. The
drawings are sketches and not to one scale. Our own drawing."""

import numpy as np

from _a1_16 import BLUE, BROWN, CODE, GREEN, PLUM, RED, Pen, both, ellipse, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
CW, CH, GAP = 0.98, 1.52, 0.085
CARDS = "ABCDEFGHIJ"


def sponge(c, x, y):
    p = Pen(c, x, y, 0.9)
    p.poly([(-0.42, -0.42), (0.42, -0.42), (0.42, -0.5), (-0.42, -0.5)], fill=tint("ink", 0.7), width=0.6)
    p.blob([(-0.4, -0.42), (-0.4, -0.18), (-0.3, 0.02), (-0.22, 0.16), (-0.12, 0.14), (-0.06, -0.04), (0.05, 0.0), (0.12, 0.3), (0.24, 0.29), (0.3, -0.02), (0.4, -0.2), (0.4, -0.42)],
           fill=tint(GREEN, 0.5), width=0.9)
    for a, b in ((-0.17, 0.15), (0.18, 0.29)):
        p.poly(ellipse(0.06, 0.025, x=a, y=b), fill="ink")
    for a, b in ((-0.3, -0.2), (-0.2, -0.3), (-0.1, -0.18), (0.02, -0.3), (0.1, -0.12), (0.2, -0.25), (0.3, -0.32), (0.22, 0.02), (-0.24, -0.04)):
        p.disc(a, b, 0.013, n=8)


def comb_jelly(c, x, y):
    p = Pen(c, x, y, 1)
    for m in (-1, 1):
        t = np.linspace(0, 1, 26)
        p.line(np.stack([m * (0.17 + 0.2 * t + 0.03 * np.sin(9 * t)), 0.0 - 0.52 * t], axis=1), color=tint(PLUM, 0.0), width=0.9)
        for u in t[5::5]:
            q = m * (0.17 + 0.2 * u + 0.03 * np.sin(9 * u))
            p.line([(q, -0.52 * u), (q + m * 0.06, -0.52 * u - 0.05)], color=tint(PLUM, 0.0), width=0.6)
    p.poly(ellipse(0.25, 0.33, y=0.12), fill=tint(BLUE, 0.85), width=0.9)
    for a in (-0.17, -0.06, 0.06, 0.17):
        for b in np.linspace(-0.08, 0.32, 9):
            bend = a * np.sqrt(max(0.0, 1 - ((b - 0.12) / 0.36) ** 2)) * 1.05
            p.line([(bend - 0.028, b), (bend + 0.028, b)], width=1.0)


def anemone(c, x, y):
    p = Pen(c, x, y, 1)
    p.poly([(-0.42, -0.42), (0.42, -0.42), (0.42, -0.5), (-0.42, -0.5)], fill=tint("ink", 0.7), width=0.6)
    for a in np.linspace(-0.2, 0.2, 9):
        p.line([(a, 0.02), (1.5 * a, 0.2), (1.85 * a + 0.03 * np.sin(20 * a), 0.38 - 0.5 * abs(a))], color=tint(RED, 0.1), width=2.2)
    p.poly([(-0.24, -0.42), (0.24, -0.42), (0.2, -0.3), (0.21, 0.02), (-0.21, 0.02), (-0.2, -0.3)], fill=tint(RED, 0.45), width=0.9)
    p.poly(ellipse(0.21, 0.06, y=0.03), fill=tint(RED, 0.7), width=0.8)
    p.poly(ellipse(0.06, 0.02, y=0.03), fill="ink")


def sea_slug(c, x, y):
    p = Pen(c, x, y, 0.88)
    p.blob([(-0.45, -0.2), (0.4, -0.2), (0.42, -0.12), (0.0, -0.1), (-0.42, -0.13)], fill=tint(BROWN, 0.35), width=0.9)
    p.blob([(-0.42, -0.14), (-0.36, 0.02), (-0.1, 0.12), (0.2, 0.1), (0.4, -0.02), (0.42, -0.13), (0.0, -0.11)], fill=tint(PLUM, 0.6), width=0.9)
    for a in (0.24, 0.33):
        p.line([(a, 0.06), (a + 0.05, 0.24)], width=2.2)
    for d in (-0.13, -0.08, -0.02, 0.04, 0.1):
        p.line([(-0.24, 0.08), (-0.24 + d * 0.8, 0.2), (-0.24 + d * 1.3, 0.3)], color=tint(RED, 0.0), width=1.2)


def fan_worm(c, x, y):
    p = Pen(c, x, y, 1)
    for a in np.linspace(-62, 62, 11):
        t = np.radians(90 + a)
        q = np.linspace(0, 1, 8)
        p.line(np.stack([0.02 * np.sign(a) + 0.42 * q * np.cos(t), 0.06 + 0.4 * q * np.sin(t)], axis=1), color=tint(RED, 0.0), width=0.8)
        for u in (0.45, 0.65, 0.85):
            r = np.array((0.42 * u * np.cos(t), 0.06 + 0.4 * u * np.sin(t)))
            n = np.array((-np.sin(t), np.cos(t))) * 0.03
            p.line([r - n, r + n], color=tint(RED, 0.0), width=0.5)
    p.poly([(-0.12, -0.55), (0.12, -0.55), (0.12, -0.06), (-0.12, -0.06)], fill=tint(BROWN, 0.75), width=0.9)
    p.poly([(-0.065, -0.55), (0.065, -0.55), (0.065, 0.04), (0.04, 0.08), (-0.04, 0.08), (-0.065, 0.04)], fill=tint(RED, 0.5), width=0.7)
    for b in np.arange(-0.5, 0.05, 0.065):
        p.line([(-0.065, b), (0.065, b)], width=0.5)
        for m in (-1, 1):
            p.line([(m * 0.065, b + 0.03), (m * 0.1, b + 0.045)], width=0.5)


def roundworm(c, x, y):
    t = np.linspace(-1, 1, 50)
    mid = np.stack([0.2 * np.sin(np.pi * t), 0.42 * t], axis=1)
    d = np.gradient(mid, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None]
    wide = 0.036 * np.clip((1 - np.abs(t)) / 0.45, 0, 1) ** 0.6
    p = Pen(c, x, y, 1)
    p.poly(np.concatenate([mid + n * wide[:, None], (mid - n * wide[:, None])[::-1]]), fill=tint(PLUM, 0.7), width=0.9)
    p.line(mid[4:-6], width=0.5)


def water_bear(c, x, y):
    p = Pen(c, x, y, 1)
    for a, m in ((0.24, 0.05), (0.05, 0.02), (-0.14, -0.02), (-0.32, -0.08)):
        p.poly([(a - 0.06, -0.08), (a + 0.06, -0.08), (a + m + 0.035, -0.28), (a + m - 0.035, -0.28)], fill=tint(BLUE, 0.55), width=0.8)
        for k in (-0.03, 0.0, 0.03):
            p.line([(a + m + k, -0.28), (a + m + 1.6 * k + 0.01, -0.35)], width=0.7)
    p.blob([(0.44, 0.0), (0.38, 0.12), (0.2, 0.2), (-0.1, 0.22), (-0.34, 0.12), (-0.42, -0.04), (-0.3, -0.14), (0.0, -0.14), (0.3, -0.12), (0.42, -0.08)],
           fill=tint(BLUE, 0.65), width=0.9)
    for q in (0.22, 0.04, -0.16):
        p.line([(q, 0.17), (q - 0.02, -0.1)], width=0.5)
    p.disc(0.33, 0.05, 0.02)


def barnacle(c, x, y):
    p = Pen(c, x, y, 1)
    p.poly([(-0.44, -0.42), (0.44, -0.42), (0.44, -0.5), (-0.44, -0.5)], fill=tint("ink", 0.7), width=0.6)
    for k, a in enumerate((-60, -36, -12, 12, 36, 60)):
        t = np.radians(90 - a)
        q = np.array([(0.0, 0.0), (0.2 * np.cos(t), 0.22 * np.sin(t)), (0.36 * np.cos(t) + 0.05, 0.4 * np.sin(t) + 0.02), (0.36 * np.cos(t) + 0.13, 0.4 * np.sin(t) - 0.02)])
        p.line(q + (0, 0.0), width=0.9)
        for u in (q[1], (q[1] + q[2]) / 2, q[2]):
            p.line([u, u + (0.045, -0.03)], width=0.5)
            p.disc(u[0], u[1], 0.012, n=8)
    p.poly([(-0.4, -0.42), (-0.14, 0.02), (0.14, 0.02), (0.4, -0.42)], fill=tint(BROWN, 0.8), width=0.9)
    for a, b in ((-0.18, -0.06), (0.0, 0.0), (0.18, 0.06)):
        p.line([(a, -0.42), (b, 0.02)], width=0.8)
    p.poly(ellipse(0.14, 0.035, y=0.02), fill="ink")


def sea_cucumber(c, x, y):
    p = Pen(c, x, y, 0.93)
    for a in np.linspace(-70, 70, 7):
        t = np.radians(a)
        p.line([(0.3, 0), (0.3 + 0.1 * np.cos(t), 0.12 * np.sin(t)), (0.3 + 0.17 * np.cos(t), 0.2 * np.sin(t))], color=tint(RED, 0.0), width=1.2)
    p.blob([(0.32, 0.0), (0.24, 0.12), (-0.05, 0.17), (-0.36, 0.13), (-0.46, 0.0), (-0.36, -0.13), (-0.05, -0.17), (0.24, -0.12)], fill=tint(BROWN, 0.55), width=0.9)
    for a in np.linspace(-0.36, 0.2, 9):
        for b in (0.03, -0.03):
            p.disc(a, b, 0.016, n=8)
        p.line([(a, -0.14 if abs(a + 0.08) < 0.24 else -0.12), (a, -0.2)], width=1.1)
        p.disc(a, -0.205, 0.018, n=8)


def sea_squirt(c, x, y):
    p = Pen(c, x, y, 1)
    p.poly([(-0.42, -0.42), (0.42, -0.42), (0.42, -0.5), (-0.42, -0.5)], fill=tint("ink", 0.7), width=0.6)
    p.blob([(-0.2, -0.43), (-0.28, -0.2), (-0.24, 0.1), (-0.17, 0.34), (-0.02, 0.36), (0.02, 0.14), (0.12, 0.12), (0.22, 0.22), (0.34, 0.14), (0.26, -0.1), (0.22, -0.43)],
           fill=tint(PLUM, 0.7), width=0.9)
    p.poly(ellipse(0.07, 0.025, x=-0.095, y=0.355), fill="ink")
    p.poly(at_angle(ellipse(0.06, 0.022), 0.285, 0.185, -40), fill="ink")


def at_angle(pts, x, y, a):
    t = np.radians(a)
    return [(x + p * np.cos(t) - q * np.sin(t), y + p * np.sin(t) + q * np.cos(t)) for p, q in pts]


DRAW = (sponge, comb_jelly, anemone, sea_slug, fan_worm, roundworm, water_bear, barnacle, sea_cucumber, sea_squirt)
assert len(DRAW) == len(CARDS) == 10


@figure("a1-16-ten-strangers", size=(W, H), aspect="equal",
        alt="Ten cards in two rows of five, with the letters A to J, each with a drawing. A: a lumpy crust with low cones and"
            " holes. B: a clear oval body with rows of short combs and two long threads. C: a short column with a ring of arms"
            " around one opening. D: a soft long body with a flat foot, two feelers and a tuft on the back. E: a tube with a"
            " crown of feathers and a ringed body in it. F: a thin smooth worm bent like an S. G: a stout small body with four"
            " short legs on the side that you see and claws. H: a cone of plates with thin jointed legs that reach out at the"
            " top. I: a sausage with rows of small tube feet and a ring of tentacles. J: a bag with two openings at the top.")
def ten_strangers(c):
    c.view(0, W, 0, H)
    for k, (letter, draw) in enumerate(zip(CARDS, DRAW)):
        x, y = 0.02 + (CW + GAP) * (k % 5), H - 0.03 - CH - (CH + 0.12) * (k // 5)
        c.rounded_rect(x, y, x + CW, y + CH, 0.06, color="ink", width=0.8, fill="white")
        c.text((x + 0.13, y + CH - 0.14), f"\\strut\\textbf{{{letter}}}", color="accent")
        draw(c, x + CW / 2, y + 0.68)
