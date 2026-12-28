"""L5, Chapter 4, fig:l5-04-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_04 import DARK, NIGHT, SKY, SOFT, clock, flower, hour_point, lines, pin, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def ring(c, x, y):
    c.circle((x, y), 0.24, color="ink", width=0.8, fill="white", n=48)
    c.polygon(np.vstack([hour_point(x, y, 0.24, np.linspace(18, 30, 24))]), fill=NIGHT, color="ink", width=0.6)
    c.path(hour_point(x, y, 0.15, np.linspace(19, 29, 24)), color="accent", width=1.8)
    c.path(hour_point(x, y, 0.15, np.linspace(6.5, 17.5, 24)), color=DARK, width=1.8)


def dates(c, x, y):
    c.rounded_rect(x - 0.2, y - 0.2, x + 0.2, y + 0.2, 0.03, color="ink", width=0.8, fill="white")
    c.segment((x - 0.2, y + 0.11), (x + 0.2, y + 0.11), color="ink", width=1.6)
    flower(c, x, y - 0.05, 0.13)


def wave(c, x, y):
    u = np.linspace(-0.27, 0.27, 60)
    top = y + 0.02 + 0.10 * np.cos(2 * np.pi * u / 0.27)
    c.polygon([(x - 0.27, y - 0.2), *zip(x + u, top), (x + 0.27, y - 0.2)], fill=tint(SKY, 0.6), color=None)
    c.path(np.stack([x + u, top], axis=1), color="accent", width=1.5)


def hour(c, x, y):
    clock(c, x, y, 0.23, 6, 10)


def place(c, x, y):
    for k in (-0.14, 0.02, 0.18):
        c.segment((x - 0.24, y + k), (x + 0.24, y + k), color="muted", width=0.7)
        c.segment((x + k - 0.02, y - 0.24), (x + k - 0.02, y + 0.24), color="muted", width=0.7)
    pin(c, x, y - 0.14, 0.38)


def cloud(c, x, y):
    c.circle((x, y), 0.23, color="accent", width=1.3, fill=tint("accent", 0.9), n=48)
    for a, b in ((-0.1, 0.05), (0.03, 0.12), (0.08, -0.02), (-0.03, -0.08), (0.13, 0.09), (0.0, 0.02), (-0.13, -0.05)):
        c.point((x + a, y + b), r=1.2)


def scales(c, x, y):
    c.segment((x - 0.25, y + 0.1), (x + 0.25, y + 0.1), color="ink", width=0.9)
    c.segment((x - 0.25, y - 0.1), (x + 0.25, y - 0.1), color="ink", width=0.9)
    for k in range(6):
        u = -0.25 + 0.1 * k
        c.segment((x + u, y + 0.1), (x + u, y + 0.17), color="ink", width=0.8)
        c.segment((x + 0.25 - 0.5 * 0.5**k, y - 0.1), (x + 0.25 - 0.5 * 0.5**k, y - 0.17), color="accent", width=0.9)


def wrong(c, x, y):
    pin(c, x, y - 0.2, 0.42, fill=SOFT)
    c.segment((x - 0.22, y - 0.18), (x + 0.22, y + 0.2), color="accent", width=1.6)


STOPS = [
    (0.65, 2.55, ring, ["Who is out", "when"]),
    (1.95, 2.55, dates, ["A year", "of dates"]),
    (3.25, 2.55, wave, ["The tide"]),
    (4.5, 2.55, hour, ["A time for", "a stranger"]),
    (0.75, 0.85, place, ["Where", "was that?"]),
    (2.0, 0.85, cloud, ["How sure is", "the point?"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-04-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows, each with a small drawing. Under the heading when: 1, who is out when; 2,"
            " a year of dates; 3, the tide; 4, a time for a stranger. Under the heading where: 5, where was that; 6, how"
            " sure is the point; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "when", color="mutedtext")
    c.text((2.65, 1.42), "where", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
