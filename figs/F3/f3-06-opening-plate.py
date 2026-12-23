"""F3, Chapter 6, fig:opening-plate. Glycine: a molecule that behaves like a salt, drawn as a zwitterion."""

from _f3_06 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A white crystalline solid in a small dish on the left, labelled glycine, a solid that melts near 233 degrees"
       " and dissolves in water like table salt. On the right the glycine molecule is drawn as a zwitterion: a"
       " nitrogen group written H3N plus on the left, joined through a central carbon to a carboxyl group on the"
       " right that carries a negative charge, written COO minus. A dashed ring is drawn around the positive end and"
       " another around the negative end, and a caption reads one molecule, a plus charge and a minus charge at once.")


@figure("f3-06-opening-plate", size=(w(1), 3.0), aspect="auto", alt=ALT)
def opening_plate(c):
    # the solid in a dish, on the left
    dx = 1.9
    c.arc((dx, 1.7), 0.75, 200, 340, color="ink", width=1.0)
    c.segment((dx - 0.70, 1.44), (dx + 0.70, 1.44), color="ink", width=1.0)
    for i, (ox, oy) in enumerate([(-0.3, 0.1), (0.05, 0.25), (0.35, 0.05), (-0.05, -0.05), (0.2, -0.1)]):
        s = 0.12
        c.polygon([(dx + ox - s, 1.55 + oy - s), (dx + ox + s, 1.55 + oy - s),
                   (dx + ox + s, 1.55 + oy + s), (dx + ox - s, 1.55 + oy + s)],
                  color="ink", width=0.7, fill="light")
    c.text((dx, 0.95), "glycine, a white solid", pos="center", size="footnotesize", color="ink")
    c.text((dx, 0.68), "melts near 233 degrees, dissolves in water", pos="center", size="footnotesize",
           color="mutedtext")

    # the molecule as a zwitterion, on the right
    nx, ny = 4.75, 1.75
    ca = (5.55, 1.75)                 # the central carbon
    co = (6.25, 2.05)                 # the carboxyl carbon
    c.label((nx, ny), r"\mathrm{H_3N^+}", pos="center", size="small", color="accent")
    c.segment((nx + 0.35, ny), ca, color="ink", width=0.9)
    c.segment(ca, co, color="ink", width=0.9)
    o_up = (6.25, 2.65)
    o_right = (6.95, 1.8)
    double_bond(c, co, o_up, color="ink", width=0.9)
    c.label(o_up, r"\mathrm{O}", pos="above", size="footnotesize", color="ink")
    c.segment(co, o_right, color="ink", width=0.9)
    c.label(o_right, r"\mathrm{O^-}", pos="right", size="small", color="accent")
    # rings around the two charges
    c.circle((nx, ny), 0.42, color="accent", width=0.8, dash="dashed")
    c.circle((6.5, 2.2), 0.6, color="accent", width=0.8, dash="dashed")
    c.label((nx, ny + 0.62), r"+", pos="center", size="footnotesize", color="accent")
    c.label((6.9, 2.7), r"-", pos="center", size="footnotesize", color="accent")
    c.text((5.8, 0.95), "one molecule,", pos="center", size="footnotesize", color="ink")
    c.text((5.8, 0.68), "a plus and a minus charge at once", pos="center", size="footnotesize", color="mutedtext")
