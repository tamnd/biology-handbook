"""F2, Chapter 8, fig:opening-plate. Where the mass of a tree comes from: carbon dioxide from the air and water from
the soil build the wood, whose dry mass is about half carbon."""

import numpy as np

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

TRUNK = "#b9895a"


def tree(c, x, y, scale=1.0):
    """A simple tree standing on (x, y): a brown trunk and a green crown."""
    tw, th = 0.5 * scale, 3.0 * scale
    c.polygon([(x - tw / 2, y), (x + tw / 2, y), (x + 0.35 * tw, y + th), (x - 0.35 * tw, y + th)],
              fill=TRUNK, color="ink", width=1.0)
    cr = 1.9 * scale
    cy = y + th + cr * 0.7
    blob = [(x + cr * 1.05 * np.cos(t), cy + cr * (1.0 + 0.12 * np.sin(3 * t)) * np.sin(t))
            for t in np.linspace(0, 2 * np.pi, 80, endpoint=False)]
    c.spline(blob, color="ink", width=1.1, closed=True, fill=tint("plastid", 0.45))
    return cy, cr


def little_balance(c, x, y):
    """A small tilted balance: a heavy tree box low on the left, a light soil box high on the right."""
    c.polygon([(x - 0.4, y), (x + 0.4, y), (x + 0.07, y + 0.22), (x - 0.07, y + 0.22)], fill=tint("ink", 0.8),
              color="ink", width=0.8)
    top = np.array([x, y + 1.4])
    c.path([(x, y + 0.22), top], color="ink", width=1.6)
    t = np.radians(13)
    d = np.array([np.cos(t), -np.sin(t)])
    left, right = top - 1.2 * d, top + 1.2 * d
    c.path([left, right], color="ink", width=1.8)
    c.rounded_rect(left[0] - 0.42, left[1] - 0.7, left[0] + 0.42, left[1] - 0.7 + 0.6, 0.08, color="ink",
                   width=0.9, fill=tint("plastid", 0.45))
    c.text((left[0], left[1] - 0.4), "tree", pos="center", size="scriptsize")
    c.rounded_rect(right[0] - 0.3, right[1] - 0.45, right[0] + 0.3, right[1] - 0.45 + 0.3, 0.06, color="ink",
                   width=0.9, fill=TRUNK)
    c.text((right[0], right[1] - 0.3), "soil", pos="center", size="scriptsize")


@figure("f2-08-opening-plate", size=(w(1), 3.5),
        alt="A large oak tree on a patch of ground. Thick arrows point into the leafy crown from the air, each"
            " labelled carbon dioxide. A thin arrow points up from the roots, labelled water. A short, faint arrow"
            " from the soil is labelled minerals, only a trace. A bracket over the trunk and crown is labelled the dry"
            " mass of the wood is about half carbon. A small panel at the bottom left shows a potted willow on a"
            " balance, with the tree much heavier than the little soil it grew in.")
def opening_plate(c):
    gx0, gx1, gy = -1.0, 8.5, 0.0
    c.path([(gx0, gy), (gx1, gy)], color="ink", width=1.2)
    tx = 5.3
    cy, cr = tree(c, tx, gy, scale=1.15)
    # carbon dioxide into the crown
    for i, (sx, sy) in enumerate([(1.4, cy + 1.7), (1.1, cy + 0.2), (1.6, cy - 1.3)]):
        c.arrow((sx, sy), (tx - cr * 0.85, cy + (1 - i) * 0.9), color="muted", width=1.1)
    c.label((1.1, cy + 2.1), r"\mathrm{CO_2}", pos="above", color="muted")
    c.text((1.1, cy + 2.6), "from the air", pos="above", color="muted", size="footnotesize")
    # water up from the roots
    c.arrow((tx - 0.9, 0.15), (tx - 0.3, 2.0), color="water", width=1.1)
    c.text((tx - 1.35, 1.2), "water", pos="left", color="water", size="footnotesize")
    # minerals, only a trace
    c.arrow((tx + 1.3, 0.1), (tx + 0.4, 0.9), color="muted", width=0.7, dash="dashed")
    c.text((tx + 1.5, 0.5), "minerals (a trace)", pos="right", color="muted", size="footnotesize")
    # bracket: the dry mass is about half carbon
    bx = tx + cr + 0.6
    c.brace((bx, 0.1), (bx, cy + cr * 0.9), "dry mass: about half carbon", math=False)
    # the willow on a balance, bottom left
    little_balance(c, 0.3, 0.2)
