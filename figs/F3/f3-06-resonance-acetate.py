"""F3, Chapter 6, fig:resonance-acetate. The acetate ion: two drawn forms and the one spread-out real ion."""

from _f3_06 import CODE, carboxylate, double_bond, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("The acetate ion drawn three ways. On the left, a first form has a methyl group joined to a carboxyl carbon,"
       " with a double bond to the upper oxygen and a single bond to the lower oxygen, which carries the negative"
       " charge. A curved arrow shows a pair of electrons moving. A double-headed arrow links it to a second form,"
       " the mirror image, with the double bond and the negative charge swapped between the two oxygens. On the"
       " right, after an equals sign, the real ion is drawn with two equal part-bonds, each oxygen carrying half the"
       " negative charge, marked delta minus. A caption reads neither form is real: the charge is spread over both"
       " oxygens.")


def form(c, cx, cy, top_double):
    m = (cx - 0.72, cy - 0.28)
    co = (cx, cy)
    c.label((m[0] - 0.02, m[1]), r"\mathrm{H_3C}", pos="left", size="scriptsize", color="ink")
    c.segment(m, co, color="ink", width=0.8)
    o_up = (cx + 0.1, cy + 0.62)
    o_dn = (cx + 0.72, cy - 0.3)
    if top_double:
        double_bond(c, co, o_up, color="ink", width=0.8)
        c.label(o_up, r"\mathrm{O}", pos="above", size="scriptsize", color="ink")
        c.segment(co, o_dn, color="ink", width=0.8)
        c.label(o_dn, r"\mathrm{O^-}", pos="right", size="scriptsize", color="accent")
        push(c, (o_up[0] + 0.12, o_up[1] + 0.05), (cx + 0.55, cy + 0.35), (cx + 0.42, cy - 0.12))
    else:
        c.segment(co, o_up, color="ink", width=0.8)
        c.label(o_up, r"\mathrm{O^-}", pos="above", size="scriptsize", color="accent")
        double_bond(c, co, o_dn, color="ink", width=0.8)
        c.label(o_dn, r"\mathrm{O}", pos="right", size="scriptsize", color="ink")


@figure("f3-06-resonance-acetate", size=(w(0.95), 2.7), aspect="auto", alt=ALT)
def resonance_acetate(c):
    cy = 1.7
    form(c, 1.3, cy, top_double=True)
    c.path([(2.5, cy), (3.3, cy)], color="accent", width=1.0, arrow="<->")
    form(c, 4.0, cy, top_double=False)
    c.label((5.35, cy), r"=", pos="center", size="normalsize", color="ink")
    # the real, delocalised ion on the right
    co = (6.6, cy)
    c.label((co[0] - 0.74, co[1] - 0.28), r"\mathrm{H_3C}", pos="left", size="scriptsize", color="ink")
    c.segment((co[0] - 0.72, co[1] - 0.28), co, color="ink", width=0.8)
    carboxylate(c, co, up=0.6, side=0.72, delocalised=True)
    c.text((3.9, 0.55), "neither drawn form is real: the charge is spread over both oxygens",
           pos="center", size="footnotesize", color="mutedtext")
