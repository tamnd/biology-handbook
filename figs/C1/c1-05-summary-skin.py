"""C1, Chapter 5, fig:summary-skin. The chapter in one line, built in four steps: a lipid with two ends, a closed
bilayer bag, the bag with proteins set in it, and crooked arrows to mark that the sheet moves. Below, a small inset
of the fusion result: a half-and-half cell going to a fully mixed one.

A schematic, not to scale. No rust accent: the inset already carries the two fusion-label colours, so the figure
keeps to those and the chapter head, tail and protein colours."""

import numpy as np

from bhb.figlib import figure

from _c1_05 import CODE, HEAD, HUMAN, MOUSE, PROTEIN, TAIL, crooked_arrow, lipid, protein_blob  # noqa: F401

W = 5.0  # about 0.95 of the text block (0.95 x 5.3 in)


def vesicle(c, centre, rout=1.2, n=16, length=0.32, proteins=(), arrows=()):
    """A closed bilayer bag: an outer leaflet with heads out and an inner leaflet with heads in, tails meeting in
    the middle. `proteins` and `arrows` are angles (degrees) to set a protein or a drift arrow."""
    centre = np.asarray(centre, float)
    rin = rout - 2 * length
    skip = {round(p) for p in proteins}
    for k in range(n):
        ang = 360 * k / n
        if round(ang) in skip:
            continue
        d = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        lipid(c, centre + rout * d, angle=ang + 180, length=length, head_r=0.12, tail_len=2 * length - 0.24,
              width=0.8)
        lipid(c, centre + rin * d, angle=ang, length=length, head_r=0.12, tail_len=2 * length - 0.24, width=0.8)
    for p in proteins:
        d = np.array([np.cos(np.radians(p)), np.sin(np.radians(p))])
        protein_blob(c, centre + (rout - length) * d, 0.34, 2 * length + 0.4, width=0.9)
    for ang in arrows:
        d = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        t = np.array([-d[1], d[0]])
        base = centre + (rout + 0.3) * d
        crooked_arrow(c, base - 0.45 * t, base + 0.45 * t, color="ink", width=0.9, wiggle=0.08)


def mixed_cell(c, centre, r, blur, rng):
    """A small cell with mouse and human dots, mixed by the amount `blur`."""
    cx, cy = centre
    done = 0
    c.circle(centre, r, color="ink", width=1.0)
    while done < 26:
        x, y = rng.uniform(cx - r, cx + r), rng.uniform(cy - r, cy + r)
        if (x - cx) ** 2 + (y - cy) ** 2 > (r - 0.08) ** 2:
            continue
        done += 1
        if rng.random() < 1.0 / (1.0 + np.exp((x - cx) / max(blur, 1e-3))):
            c.circle((x, y), 0.06, color=MOUSE, width=0.5, fill=MOUSE)
        else:
            c.circle((x, y), 0.07, color=HUMAN, width=0.7)


@figure("c1-05-summary-skin", size=(W, 2.9),
        alt="One picture built in four labelled steps, left to right: a single lipid with two ends; a closed bilayer "
            "bag; the bag with proteins set in it; and thin crooked arrows on the lipids and proteins to mark that "
            "the sheet moves. Below, a small inset of the fusion strip: a cell half one colour and half the other "
            "going to a fully mixed cell.")
def summary_skin(c):
    y = 6.0
    xs = [2.0, 6.0, 10.0, 14.0]

    lipid(c, (xs[0], y + 1.0), angle=-90, length=1.8, head_r=0.42, width=1.2)
    vesicle(c, (xs[1], y))
    vesicle(c, (xs[2], y), proteins=(30, 150, 270))
    vesicle(c, (xs[3], y), proteins=(30, 150, 270), arrows=(90, 210, 330))

    labels = ["1  a lipid", "2  a closed sheet", "3  proteins set in", "4  the sheet moves"]
    for x, lab in zip(xs, labels):
        c.text((x, y - 2.0), lab)
    for x0, x1 in ((xs[0], xs[1]), (xs[1], xs[2]), (xs[2], xs[3])):
        c.arrow((x0 + 1.5, y), (x1 - 1.5, y), color="muted", width=1.0)

    # the inset below: a half-and-half cell going to a fully mixed one
    c.segment((0.6, 2.9), (15.4, 2.9), color="muted", width=0.6, dash="dashed")
    rng = np.random.default_rng(3)
    mixed_cell(c, (4.0, 1.4), 1.0, 0.02, rng)
    c.segment((4.0, 1.4 - 1.0), (4.0, 1.4 + 1.0), color="muted", width=0.7, dash="dashed")
    mixed_cell(c, (11.0, 1.4), 1.0, 3.0, rng)
    c.arrow((5.6, 1.4), (9.4, 1.4), color="muted", width=1.0)
    c.text((7.5, 1.4 + 1.3), "the membrane is a fluid")
