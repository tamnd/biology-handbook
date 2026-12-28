"""E1, Chapter 14, fig:e1-14-summary (summary.md). The three answers of the chapter."""

from _e1_14 import CODE, dna, gene, oval, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-14-summary", size=(w(1), 1.85), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, a copy: one coloured box becomes two, and the second takes another colour. Panel b,"
            " a switch: two lines of DNA with the same gene; in the upper one the switch is there and in the lower one"
            " it is missing, with the words same protein. Panel c, an old part: two small bones at a jaw joint, and the"
            " same two bones in the ear.")
def summary(a, b, c):
    for one in (a, b, c):
        one.view(0, 1.66, 0, 1.42)
    old, new = tint("ink", 0.65), "accent"
    dna(a, 0.1, 1.55, 1.2)
    gene(a, 0.3, 0.7, 1.2, fill=old)
    a.path([(0.83, 0.98), (0.83, 0.82)], color="ink", width=1.1, arrow="->")
    dna(a, 0.1, 1.55, 0.6)
    gene(a, 0.3, 0.7, 0.6, fill=old)
    gene(a, 0.95, 1.35, 0.6, fill=new)
    a.text((0.5, 0.3), "old work", color="mutedtext")
    a.text((1.2, 0.12), "new work", color="accent")
    a.caption = "a copy"

    dna(b, 0.1, 1.55, 1.2)
    b.circle((0.35, 1.2), 0.1, fill="accent", color="ink", width=0.9)
    gene(b, 0.95, 1.4, 1.2, fill=old)
    dna(b, 0.1, 0.18, 0.6)
    dna(b, 0.52, 1.55, 0.6)
    b.path([(0.18, 0.6), (0.52, 0.6)], color="muted", width=0.9, dash="dashed")
    gene(b, 0.95, 1.4, 0.6, fill=old)
    b.text((0.83, 0.2), "same protein", color="mutedtext")
    b.caption = "a switch"

    jaw = tint("ink", 0.85)
    c.spline([(0.02, 1.02), (0.55, 1.02), (0.68, 1.1), (0.72, 0.98), (0.6, 0.78), (0.02, 0.8)], color="ink", width=0.9,
             closed=False, fill=jaw)
    c.spline(oval(0.86, 1.0, 0.13, 0.09, 15), closed=True, fill="accent", color="ink", width=0.9)
    c.spline(oval(0.9, 1.2, 0.12, 0.09, -10), closed=True, fill=tint("accent", 0.5), color="ink", width=0.9)
    c.text((1.33, 1.08), "jaw", color="mutedtext")
    c.path([(0.83, 0.82), (0.83, 0.62)], color="ink", width=1.1, arrow="->")
    c.circle((0.83, 0.32), 0.25, fill="white", color="ink", width=0.9)
    c.spline(oval(0.76, 0.29, 0.085, 0.055, 60), closed=True, fill="accent", color="ink", width=0.8)
    c.spline(oval(0.91, 0.35, 0.08, 0.05, -20), closed=True, fill=tint("accent", 0.5), color="ink", width=0.8)
    c.text((1.33, 0.32), "ear", color="mutedtext")
    c.caption = "an old part"
