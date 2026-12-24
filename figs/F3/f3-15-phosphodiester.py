"""F3, Chapter 15, fig:phosphodiester. A phosphate joins two sugars by two esters; the backbone is stable yet cut."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "A reaction drawn left to right. On the left, two nucleotides, each a five-membered sugar ring with a flat base hanging to one side and a phosphate group on the other, drawn as a P in a circle with oxygens and a negative charge. A reaction arrow labelled condensation, lose water joins the phosphate of the first to a hydroxyl on the sugar of the second, with a water molecule leaving, and the reverse arrow is labelled hydrolysis. On the right, the two nucleotides joined, with the phosphate now bonded to two sugars through two oxygens, marked the phosphodiester bond, a double ester, and the spare oxygen marked negative, turns water away. Below, a short strand: a sugar-phosphate backbone running down with a base hanging off each sugar. A caption reads two esters to one phosphate; the backbone is negative, stable yet cut on command."


def nucleotide(c, cx, cy, phosphate=True):
    """A schematic nucleotide: a five-membered sugar, a base to one side, a phosphate to the other."""
    import math
    pts = [(cx + 0.26 * math.cos(math.radians(90 + 72 * k)),
            cy + 0.26 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    c.polygon(pts, color="ink", width=0.9)
    c.rounded_rect(cx + 0.35, cy - 0.12, cx + 0.75, cy + 0.12, 0.05, color="accent", width=0.8)
    c.text((cx + 0.55, cy), "base", pos="center", size="scriptsize", color="accent")
    if phosphate:
        c.circle((cx - 0.5, cy), 0.14, color="accent", width=0.9, fill="white")
        c.label((cx - 0.5, cy), r"\mathrm{P}", pos="center", size="scriptsize", color="accent")
        c.segment((cx - 0.36, cy), (cx - 0.26, cy), color="ink", width=0.8)
        c.label((cx - 0.5, cy + 0.26), r"\mathrm{O^-}", pos="center", size="scriptsize", color="accent")


@figure("f3-15-phosphodiester", size=(w(1.0), 3.2), aspect="auto", alt=ALT)
def phosphodiester(c):
    y = 4.6
    nucleotide(c, 1.3, y)
    nucleotide(c, 3.0, y)
    c.arrow((3.9, y + 0.07), (5.3, y + 0.07), color="ink", width=0.9)
    c.arrow((5.3, y - 0.07), (3.9, y - 0.07), color="ink", width=0.9)
    c.text((4.6, y + 0.32), "condensation, lose water", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.6, y - 0.34), "hydrolysis", pos="center", size="scriptsize", color="mutedtext")
    c.label((4.6, y + 0.62), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
    # right: joined
    nucleotide(c, 6.0, y, phosphate=True)
    c.segment((6.0 - 0.5, y), (5.7, y - 0.5), color="accent", width=1.0)
    c.text((6.0, y - 0.75), "phosphodiester bond, a double ester", pos="center", size="scriptsize", color="accent")
    c.label((5.5, y + 0.28), r"\mathrm{O^-}", pos="center", size="scriptsize", color="accent")
    c.text((5.5, y + 0.55), "negative, turns water away", pos="center", size="scriptsize", color="mutedtext")
    # below: a short strand
    xs = 1.6
    ys = [2.5, 1.9, 1.3]
    for i, yy in enumerate(ys):
        import math
        pts = [(xs + 0.2 * math.cos(math.radians(90 + 72 * k)),
                yy + 0.2 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
        c.polygon(pts, color="ink", width=0.8)
        c.rounded_rect(xs + 0.3, yy - 0.09, xs + 0.6, yy + 0.09, 0.04, color="accent", width=0.7)
        if i < len(ys) - 1:
            c.circle((xs, yy - 0.3), 0.1, color="accent", width=0.8, fill="white")
            c.label((xs, yy - 0.3), r"\mathrm{P}", pos="center", size="scriptsize", color="accent")
    c.text((xs + 1.4, 1.9), "a sugar-phosphate backbone, a base on each sugar", pos="center", size="scriptsize",
           color="ink")
    c.text((4.0, 0.6), "two esters to one phosphate; the backbone is negative, stable yet cut on command",
           pos="center", size="scriptsize", color="mutedtext")
