"""M2, Chapter 15, fig:m2-15-chapter-map. Six stops."""

import numpy as np
from _m2_15 import card, disc, inch, liver, moon
from _m2_map import metabolic_map
from bhb.figlib import figure

W, H = 1.62, 1.3


def organs(c, x, y):
    metabolic_map(c, lit=["glycogen", "ketone"], at=(x - 0.6, y - 0.4), width=1.2, tone="accent")


def axes(c, x, y):
    c.path([(x - 0.55, y + 0.36), (x - 0.55, y - 0.32), (x + 0.58, y - 0.32)], width=1.0)


def meal(c, x, y):
    axes(c, x, y)
    t = np.linspace(0, 1.05, 50)
    c.path(np.stack([x - 0.52 + t, y - 0.22 + 0.55 * (t / 0.24) * np.exp(1 - t / 0.24)], axis=1), color="accent", width=1.6)


def night(c, x, y):
    moon(c, (x - 0.48, y + 0.26))
    liver(c, (x - 0.02, y))
    c.arrow((x + 0.3, y - 0.0), (x + 0.68, y - 0.22), color="accent", width=2.4)


def week(c, x, y):
    axes(c, x, y)
    t = np.linspace(0, 1.05, 40)
    c.path(np.stack([x - 0.52 + t, y + 0.0 + 0.24 * np.exp(-t / 0.15)], axis=1), color="ink", width=1.4)
    c.path(np.stack([x - 0.52 + t, y - 0.29 + 0.62 * (1 - np.exp(-t / 0.35))], axis=1), color="accent", width=1.6)


def effort(c, x, y):
    c.segment((x - 0.58, y - 0.34), (x + 0.6, y - 0.34), width=1.0)
    c.polygon([(x - 0.45, y - 0.34), (x - 0.28, y - 0.34), (x - 0.28, y + 0.36), (x - 0.45, y + 0.36)], fill="accent", color="accent", width=0.8)
    c.polygon([(x - 0.12, y - 0.34), (x + 0.55, y - 0.34), (x + 0.55, y - 0.16), (x - 0.12, y - 0.16)], fill="white", color="ink", width=1.0)


def fates(c, x, y):
    for k in range(5):
        a = np.radians(90 + 72 * k)
        d = np.array([1.3 * np.cos(a), 0.95 * np.sin(a)])
        c.arrow(np.array([x, y]) + 0.14 * d, np.array([x, y]) + 0.42 * d, width=1.1)
    disc(c, (x, y), "", True)


STOPS = [("1", "four organs", organs), ("2", "after a meal", meal), ("3", "the night", night),
         ("4", "a week", week), ("5", "sprint and long run", effort), ("6", "one glucose", fates)]


@figure(
    "m2-15-chapter-map",
    size=(5.3, 3.05),
    alt=(
        "Six numbered boxes in two rows, joined by arrows. 1 four organs, with the small map of metabolism. 2 after a meal, with"
        " a curve that rises and falls. 3 the night, with a moon and a liver that gives. 4 a week, with one line that falls and"
        " one that rises. 5 sprint and long run, with a tall short bar and a low long bar. 6 one glucose, with a disc and arrows"
        " to five places."
    ))
def chapter_map(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.83 * (k % 3), -1.6 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.03, y + 0.1)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.02, y), (x + 1.83 - W / 2 - 0.02, y), color="muted", width=1.2)
    y = -H / 2 - 0.15
    c.path([(3.66, -H / 2 - 0.02), (3.66, y), (0, y), (0, -1.6 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
