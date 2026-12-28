"""C1, Chapter 3, fig:summary-two-plans. The chapter in one picture: four shared things, two plans, three domains. Not to scale."""

import numpy as np

from _c1_kit import Part, inches
from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"


def icon_membrane(c, at):
    c.circle(at, 0.7, color=k.MEMBRANE, width=1.1)
    c.circle(at, 0.52, color=k.MEMBRANE, width=0.6)
    c.text((at[0], at[1] - 0.9), "membrane", pos="below")


def icon_dna(c, at):
    s = np.linspace(0, 1, 40)
    x = at[0] + (s - 0.5) * 1.4
    y = at[1] + 0.35 * np.sin(2 * np.pi * 2.5 * s)
    c.path(np.stack([x, y], axis=1), color=k.DNA, width=1.1)
    c.text((at[0], at[1] - 0.9), "DNA", pos="below")


def icon_ribosome(c, at):
    c.circle(at, 0.4, color=k.RIBO, width=0.0, fill=k.RIBO)
    c.text((at[0], at[1] - 0.9), "ribosome", pos="below")


def icon_atp(c, at):
    c.rounded_rect(at[0] - 0.6, at[1] - 0.25, at[0] - 0.1, at[1] + 0.25, 0.12, color="ink", width=0.8)
    for i in range(3):
        c.circle((at[0] + 0.15 + 0.28 * i, at[1]), 0.14, color="ink", width=0.7)
    c.path([(at[0] - 0.35, at[1] + 0.4), (at[0] - 0.5, at[1] + 0.75), (at[0] - 0.2, at[1] + 0.75)],
           color="ink", width=0.9)
    c.text((at[0], at[1] - 0.9), "ATP", pos="below")


@figure("c1-03-summary-two-plans", size=(5.0, 3.25),
        alt="On the left, four icons under the words every cell: a double-line membrane, a DNA thread, a ribosome "
            "grain and an ATP molecule. On the right, a small bacterium labelled prokaryote and a large cell with a "
            "rust-red nucleus and rooms labelled eukaryote. Above, three branches labelled Bacteria, Archaea and "
            "Eukaryotes, with the Eukaryote branch rising from within the Archaea.")
def summary_two_plans(c):
    inches(c, 5.0, 3.25)
    # the three domains, above both, drawn in ink so the accent stays on the nucleus alone
    top, mid, low = 3.0, 2.75, 2.5
    for pts in ([(1.3, 2.8), (1.3, top), (2.9, top)], [(1.3, 2.8), (1.3, 2.62), (1.8, 2.62), (1.8, mid), (2.9, mid)],
                [(1.8, 2.62), (1.8, low), (2.9, low)]):       # the Eukaryotes rise from within the Archaea
        c.path(pts, color="ink", width=1.2)
    for y, words in ((top, "Bacteria"), (mid, "Archaea"), (low, "Eukaryotes")):
        c.text((2.9, y), words, pos="right")
    # left: every cell has the same four things
    c.text((0.98, 2.1), "every cell", pos="center")
    p = Part(c, (0, 0), 0.24)
    icon_membrane(p, (2.1, 6.9))
    icon_dna(p, (6.2, 6.9))
    icon_ribosome(p, (2.1, 3.1))
    icon_atp(p, (6.2, 3.1))
    c.segment((2.05, 2.2), (2.05, 0.1), color="light", width=0.6)
    # right: the two plans
    p = Part(c, (2.86, 1.3), 0.24)
    k.draw_bacterium(p, (0, 0), 2.2, 1.0, seed=1, flagella=1, tail_len=1.7)
    c.text((2.68, 1.12), "prokaryote", pos="below")
    p = Part(c, (4.08, 1.16), 0.2)
    r = k.draw_animal(p, (0, 0), 3.9, seed=2)
    c.text((4.08, 0.34), "eukaryote", pos="below")
    c.segment((3.4, 2.02), np.array([4.08, 1.16]) + 0.2 * np.array(r["nucleus"]) - (0.25, 0), color="muted", width=0.5)
    c.text((3.4, 2.02), "nucleus", pos="above", color="accent", gap=1.5)
