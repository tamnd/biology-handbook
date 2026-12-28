"""L5, Chapter 1, fig:l5-01-three-places (04-the-bag-and-the-clothes.md). Three places and the clothes for them."""

import numpy as np

import _l5_01 as d
from _l5_01 import BLUE, BROWN, CODE, GREEN, RED, boxed, w  # noqa: F401
from bhb.figlib import figure, tint

PW, PH = 1.72, 2.35


def ground(p, high, fill):
    p.view(0, PW, 0, PH)
    p.polygon([(0, 0), (PW, 0), (PW, PH), (0, PH)], fill=tint(BLUE, 0.9), color=None)
    p.polygon([(0, 0), (PW, 0), (PW, high), (0, high)], fill=fill, color=None)


@figure("l5-01-three-places", size=(w(1), 2.75), panels=3, aspect="equal",
        alt="Three drawn scenes side by side. Panel a, a tropical city: a person with a wide hat, a light shirt with long sleeves, long"
            " trousers and closed shoes stands on the pavement beside a street tree. Panel b, a rice field: a person with a cone hat,"
            " long sleeves, long trousers and high boots stands on a wide dry path beside rows of rice. Panel c, a temperate garden: a"
            " person with a cap, a jacket and trousers tucked into the socks stands beside a hedge and a small tree without leaves.")
def places(p1, p2, p3):
    # (a) a pavement with a kerb and house fronts
    ground(p1, 0.5, tint("ink", 0.82))
    for a, b, h, col in ((0.0, 0.62, 1.75, tint(BROWN, 0.75)), (0.62, 1.2, 2.05, tint(RED, 0.75)), (1.2, PW, 1.62, tint(BROWN, 0.86))):
        boxed(p1, a, 0.5, b, h, fill=col, width=0.6)
        for q in np.arange(0.95, h - 0.2, 0.34):
            for k in range(2):
                m = a + (b - a) * (0.3 + 0.4 * k)
                boxed(p1, m - 0.07, q, m + 0.07, q + 0.2, fill=tint(BLUE, 0.7), width=0.5)
    boxed(p1, 0, 0, PW, 0.16, fill=tint("ink", 0.55), color=None)
    p1.segment((0, 0.16), (PW, 0.16), color="ink", width=0.9)
    for q in (0.4, 0.95, 1.5):
        p1.segment((q, 0.16), (q - 0.08, 0.5), color="white", width=0.8)
    d.tree(p1, 1.22, 0.32, 1.38)
    d.person(p1, 0.42, 0.24, 1.38, hat="wide", top="white", legs=tint(BROWN, 0.7))
    p1.caption = "tropical city"
    # (b) a wide path between fields
    ground(p2, 1.15, tint(GREEN, 0.6))
    for j, y in enumerate(np.linspace(1.08, 0.12, 8)):
        s = 0.12 + 0.02 * j
        for x in np.arange(0.92 + 0.06 * (j % 2) + 0.012 * j, PW - 0.05, 0.13 + 0.012 * j):
            for e in (-0.05, 0.0, 0.05):
                p2.segment((x, y), (x + e, y + s), color=tint(GREEN, 0.0), width=1.0)
    p2.polygon([(0, 0), (0.98, 0), (0.66, 1.15), (0.34, 1.15), (0, 0.7)], fill=tint(BROWN, 0.72), color="ink", width=0.7)
    p2.segment((0, 1.15), (PW, 1.15), color="ink", width=0.7)
    d.tree(p2, 1.4, 1.15, 0.52)
    d.tree(p2, 1.12, 1.15, 0.4)
    d.person(p2, 0.46, 0.18, 1.38, hat="cone", top=tint("signal", 0.72), legs=tint(BLUE, 0.35), feet="boots")
    p2.caption = "rice field"
    # (c) a lawn, a hedge and a bare tree
    ground(p3, 0.62, tint(GREEN, 0.75))
    t = np.linspace(0, 1, 46)
    top = 1.16 + 0.03 * np.cos(38 * t)
    p3.polygon(np.concatenate([np.stack([PW * t, top], axis=1), [(PW, 0.62), (0, 0.62)]]), fill=tint(GREEN, 0.35), color="ink", width=0.8)
    rng = np.random.default_rng(5)
    for a, b in rng.uniform((0.05, 0.68), (PW - 0.08, 1.1), (60, 2)):
        p3.segment((a, b), (a + 0.05, b + 0.03), color=tint(GREEN, 0.75), width=0.8)
    d.tree(p3, 1.24, 0.36, 1.5, bare=True)
    d.person(p3, 0.5, 0.2, 1.38, hat="cap", top=tint(BLUE, 0.25), legs=tint("ink", 0.55), feet="socks", jacket=True)
    p3.caption = "temperate garden"
