"""C1, Chapter 3, fig:summary-two-plans. The chapter in one picture: four shared things, two plans, three domains. Not to scale."""

import numpy as np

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


@figure("c1-03-summary-two-plans", size=(WIDE, 2.9),
        alt="On the left, four icons under the words every cell: a double-line membrane, a DNA thread, a ribosome "
            "grain and an ATP molecule. On the right, a small bacterium labelled prokaryote and a large cell with a "
            "rust-red nucleus and rooms labelled eukaryote. Above, three branches labelled Bacteria, Archaea and "
            "Eukaryotes, with the Eukaryote branch rising from within the Archaea.")
def summary_two_plans(c):
    # the three domains, above both, drawn in ink so the accent stays on the nucleus alone
    root = (-6, 7.0)
    c.segment(root, (root[0], 8.0), color="ink", width=1.2)
    c.segment((root[0], 8.0), (2.0, 8.0), color="ink", width=1.2)        # Bacteria
    c.text((2.1, 8.0), "Bacteria", pos="right")
    c.segment(root, (root[0] + 2.0, 7.0), color="ink", width=1.2)
    c.segment((root[0] + 2.0, 7.0), (root[0] + 2.0, 7.6), color="ink", width=1.2)
    c.segment((root[0] + 2.0, 7.6), (2.0, 7.6), color="ink", width=1.2)  # Archaea
    c.text((2.1, 7.6), "Archaea", pos="right")
    c.segment((root[0] + 2.0, 7.0), (root[0] + 2.0, 6.4), color="ink", width=1.2)
    c.segment((root[0] + 2.0, 6.4), (2.0, 6.4), color="ink", width=1.2)  # Eukaryotes, from within the archaea
    c.text((2.1, 6.4), "Eukaryotes", pos="right")
    # left: every cell has the same four things
    c.text((-6.4, 4.6), "every cell", pos="center")
    icon_membrane(c, (-8.3, 3.0))
    icon_dna(c, (-4.5, 3.0))
    icon_ribosome(c, (-8.3, 0.8))
    icon_atp(c, (-4.5, 0.8))
    c.segment((-2.6, 5.0), (-2.6, -2.0), color="light", width=0.6)
    # right: the two plans
    k.draw_bacterium(c, (1.0, 2.6), 2.2, 1.0, seed=1, flagella=1, tail_len=2.0)
    c.text((1.0, 1.4), "prokaryote", pos="below")
    r = k.draw_animal(c, (8.0, 0.5), 3.4, seed=2)
    c.text((8.0, -3.2), "eukaryote", pos="below")
    c.segment((11.4, 4.0), r["nucleus"], color="muted", width=0.4)
    c.text((11.4, 4.0), "nucleus", pos="right", color="accent")
