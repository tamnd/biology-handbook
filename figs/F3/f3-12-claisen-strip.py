"""F3, Chapter 12, fig:claisen-strip. The Claisen condensation of two acetyl units, in four numbered panels."""

from _f3_12 import CODE, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four panels, left to right, numbered. Panel one: an acetyl-CoA drawn as a methyl carbon, a carbonyl, and a"
       " sulfur joined to a block labelled CoA; a base drawn as B lifts an alpha hydrogen off the methyl carbon, with"
       " a curved arrow. Panel two: the enolate of the donor, its alpha carbon carrying a lone pair in the accent"
       " colour, beside a second acetyl-CoA whose carbonyl carbon is marked delta plus; a curved arrow runs from the"
       " alpha carbon to that carbonyl carbon. Panel three: the new carbon-to-carbon bond drawn, the acceptor oxygen"
       " now an alkoxide, and a curved arrow showing the alkoxide pushing back down to reform the carbonyl and push the"
       " S-CoA group out, which leaves as coenzyme A. Panel four: the product, a four-carbon chain with a carbonyl two"
       " carbons from the thioester carbonyl, labelled a beta-keto thioester, with one coenzyme A released. A note"
       " reads an aldol addition, then the leaving group goes: carbon joins to carbon.")


def _acetyl(c, x, y, delta=False, alpha_accent=False):
    """An acetyl-CoA: methyl carbon at (x, y), carbonyl to its right, then S and a CoA block."""
    mcol = "accent" if alpha_accent else "ink"
    c.label((x, y), r"\mathrm{CH_3}", pos="center", size="scriptsize", color=mcol)
    c.segment((x + 0.22, y), (x + 0.42, y), color="ink", width=0.8)
    c.label((x + 0.55, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (x + 0.55, y + 0.12), (x + 0.55, y + 0.34), color="ink", width=0.7)
    c.label((x + 0.55, y + 0.46), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.segment((x + 0.67, y), (x + 0.85, y), color="ink", width=0.8)
    c.label((x + 0.97, y), r"\mathrm{S}", pos="center", size="scriptsize", color="accent")
    c.segment((x + 1.07, y), (x + 1.2, y), color="ink", width=0.8)
    c.text((x + 1.35, y), "CoA", pos="left", size="scriptsize", color="mutedtext")
    if delta:
        c.label((x + 0.55, y - 0.2), r"\delta^+", pos="center", size="scriptsize", color="accent")


PANELS = 4


@figure("f3-12-claisen-strip", size=(w(1), 2.6), panels=4, cols=4, alt=ALT)
def claisen_strip(cs):
    # panel 1: a base lifts an alpha hydrogen off the methyl
    a = cs[0]
    a.text((0.05, 2.1), "1", pos="left", size="small", color="accent")
    _acetyl(a, 0.35, 1.3)
    a.label((0.35, 1.6), r"\alpha", pos="center", size="scriptsize", color="accent")
    a.label((0.35, 1.0), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    a.segment((0.35, 1.18), (0.35, 1.08), color="accent", width=0.7)
    a.label((0.1, 0.8), r"\mathrm{B}", pos="center", size="scriptsize", color="accent")
    lone_pair(a, (0.2, 0.92), 150, dist=0.09, color="accent")
    push(a, (0.35, 1.0), (0.2, 1.0), (0.2, 0.9))
    a.caption = "lift the alpha H"

    # panel 2: the enolate meets a second acetyl-CoA
    b = cs[1]
    b.text((0.05, 2.1), "2", pos="left", size="small", color="accent")
    _acetyl(b, 0.35, 1.6, alpha_accent=True)
    lone_pair(b, (0.2, 1.6), 180, dist=0.12, color="accent")
    _acetyl(b, 0.35, 0.7, delta=True)
    push(b, (0.25, 1.5), (0.5, 1.05), (0.82, 0.78))
    b.caption = "the enolate adds"

    # panel 3: new bond, alkoxide, the S-CoA leaves
    d = cs[2]
    d.text((0.05, 2.1), "3", pos="left", size="small", color="accent")
    d.label((0.35, 1.5), r"\mathrm{CH_2}", pos="center", size="scriptsize", color="accent")
    d.segment((0.4, 1.36), (0.6, 1.1), color="accent", width=1.0)
    d.circle((0.5, 1.22), 0.15, color="accent", width=0.8)
    d.label((0.75, 0.95), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    d.label((0.75, 1.25), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    d.label((0.98, 1.4), r"-", pos="center", size="scriptsize", color="accent")
    d.segment((0.75, 1.12), (0.75, 1.0), color="ink", width=0.7)
    d.segment((0.87, 0.95), (1.05, 0.95), color="ink", width=0.8)
    d.label((1.18, 0.95), r"\mathrm{S}", pos="center", size="scriptsize", color="accent")
    push(d, (0.9, 1.1), (1.0, 1.0), (1.02, 0.95))
    d.text((0.95, 0.5), "S-CoA leaves", pos="center", size="scriptsize", color="mutedtext")
    d.caption = "reform, push out"

    # panel 4: the beta-keto thioester product
    e = cs[3]
    e.text((0.05, 2.1), "4", pos="left", size="small", color="accent")
    e.label((0.35, 1.3), r"\mathrm{CH_3}", pos="center", size="scriptsize", color="ink")
    e.label((0.7, 1.5), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    double_bond(e, (0.7, 1.4), (0.7, 1.22), color="ink", width=0.7)
    e.segment((0.52, 1.3), (0.62, 1.3), color="ink", width=0.8)
    e.label((0.7, 1.1), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    e.segment((0.78, 1.1), (0.95, 1.1), color="ink", width=0.8)
    e.circle((0.86, 1.1), 0.12, color="accent", width=0.8)
    e.label((1.05, 1.1), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    e.label((1.3, 1.3), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    double_bond(e, (1.1, 1.18), (1.26, 1.26), color="ink", width=0.7)
    e.segment((1.13, 1.1), (1.3, 1.1), color="ink", width=0.8)
    e.label((1.42, 1.1), r"\mathrm{S}", pos="center", size="scriptsize", color="accent")
    e.text((0.9, 0.55), "beta-keto thioester", pos="center", size="scriptsize", color="mutedtext")
    e.text((0.9, 0.3), "one CoA freed", pos="center", size="scriptsize", color="mutedtext")
    e.caption = "the product"
