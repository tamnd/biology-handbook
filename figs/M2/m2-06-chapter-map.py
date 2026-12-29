"""M2, Chapter 6, fig:m2-06-chapter-map. The place on the map of the volume, and six stops."""

import numpy as np
from _m2_06 import card, disc, inch, metabolic_map, pie, turn
from bhb.figlib import figure

W, H, X0 = 1.06, 1.42, 2.62


def breath(c, x, y):
    for dx, dy, a in ((-0.2, -0.17, 20), (0.2, 0.02, -35), (-0.12, 0.27, 75)):
        p, d = np.array([x + dx, y + dy]), 0.13 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        for s in (-1, 1):
            c.circle(p + s * d, 0.075, n=32, fill="white", color="ink", width=1.0)
        disc(c, p, "accent", 0.07)


def arm(c, x, y):
    c.circle((x, y - 0.18), 0.17, n=48, fill="white", color="protein", width=1.0)
    for a, w in ((140, 0.8), (90, 0.8), (40, 2.2)):
        t = np.radians(a)
        p = np.array([x, y - 0.03])
        c.path([p, p + 0.34 * np.array([np.cos(t), np.sin(t)])], color="protein", width=w, dash="solid" if w > 1 else "densely dashed")
    disc(c, (x + 0.3, y + 0.23), "accent", 0.05)


def ring(c, x, y):
    turn(c, x, y, 0.31, 60, -255, width=1.4)
    for k in range(8):
        t = np.radians(90 - 45 * k)
        c.circle((x + 0.31 * np.cos(t), y + 0.31 * np.sin(t)), 0.035, n=20, fill="ink", color="ink", width=0.3, layer=5)


def whose(c, x, y):
    c.segment((x, y - 0.33), (x, y + 0.33), width=1.0, layer=2)
    for k, s in enumerate((0, 0.5, 0.5, 0)):
        pie(c, (x, y + 0.33 - 0.22 * k), s, r=0.085)


def curves(c, x, y):
    c.path([(x - 0.36, y + 0.34), (x - 0.36, y - 0.3), (x + 0.4, y - 0.3)], width=1.0)
    c.spline([(x - 0.36, y - 0.3), (x - 0.1, y + 0.0), (x + 0.12, y + 0.05), (x + 0.36, y + 0.07)], width=1.2)
    c.spline([(x - 0.36, y - 0.3), (x - 0.08, y + 0.1), (x + 0.12, y + 0.26), (x + 0.36, y + 0.31)], color="accent", width=1.6)


def out_and_in(c, x, y):
    turn(c, x, y, 0.22, 60, -250, width=1.4)
    for a in (20, -60):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.path([np.array([x, y]) + 0.27 * d, np.array([x, y]) + 0.45 * d], width=1.0, arrow="->", dash="densely dashed")
    c.path([(x - 0.45, y + 0.3), (x - 0.2, y + 0.17)], width=1.8, arrow="->", color="accent")


STOPS = [("1", "a breath", breath), ("2", "an arm", arm), ("3", "eight steps", ring), ("4", "whose carbon?", whose),
         ("5", "how found", curves), ("6", "out and back", out_and_in)]


@figure(
    "m2-06-chapter-map",
    size=(5.33, 3.1),
    alt=(
        "On the left the small map of metabolism in grey, with the way from pyruvate to acetyl-CoA and the ring under it in colour."
        " On the right six numbered boxes in two rows. 1 a breath: three carbon dioxide molecules, each a full disc between two open ones. 2 an arm: a ball with an arm in three"
        " places. 3 eight steps: a ring with eight dots. 4 whose carbon: four discs in a column, the two middle ones half full. 5"
        " how found: two rising curves. 6 out and back: a ring with two dashed arrows out and one thick arrow in."
    ))
def chapter_map(c):
    inch(c)
    metabolic_map(c, lit=6, at=(0.0, -0.72), width=2.02, tone="accent")
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = X0 + (W + 0.05) * (k % 3), 0.77 - (H + 0.1) * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.11, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x, y + 0.05)
        c.text((x, y - H / 2 + 0.14), words)
