"""C1, Chapter 3, fig:domains-tree. The three domains of life (woese1990; eme2017). Branch lengths are not times."""

from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"

TIP = 7.6     # the x of the tips


def branch(c, x0, y0, x1, y1, colour, dash="solid"):
    """A rectangular branch: a vertical step then a horizontal run, in a domain colour."""
    c.segment((x0, y0), (x0, y1), color=colour, width=1.6, dash=dash)
    c.segment((x0, y1), (x1, y1), color=colour, width=1.6, dash=dash)


@figure("c1-03-domains-tree", size=(WIDE, 2.6),
        alt="A tree that grows from one root at the left. The top branch is Bacteria, with E. coli named. The"
            " other branch splits into two: Archaea, with Haloferax named and a group marked Asgard, and"
            " Eukaryotes, with animals, plants and fungi named. The Eukaryote branch joins the tree from within"
            " the Archaea, close to the Asgard group. A note says the branch lengths are not times.")
def domains_tree(c):
    root = (0.6, 5.0)
    c.point(root, color="ink", r=1.6)
    branch(c, root[0], root[1], TIP, 6.2, k.BACTERIA)         # Bacteria, up from the root
    c.segment((root[0], root[1]), (root[0], 3.0), color=k.ARCHAEA, width=1.6)
    c.segment((root[0], 3.0), (1.8, 3.0), color=k.ARCHAEA, width=1.6)
    branch(c, 1.8, 3.0, TIP, 4.3, k.ARCHAEA)                  # Haloferax, an archaeon
    c.segment((1.8, 3.0), (1.8, 1.8), color=k.ARCHAEA, width=1.6)
    c.segment((1.8, 1.8), (3.0, 1.8), color=k.ARCHAEA, width=1.6)
    branch(c, 3.0, 1.8, TIP, 2.6, k.ARCHAEA)                  # Asgard, still within the archaea
    branch(c, 3.0, 1.8, TIP, 1.0, k.EUKARYA)                  # Eukaryotes, from within the archaea near Asgard
    tips = ((6.2, "Bacteria (E. coli)", k.BACTERIA), (4.3, "Archaea (Haloferax)", k.ARCHAEA),
            (2.6, "Asgard archaea", k.ARCHAEA), (1.0, "Eukaryotes", k.EUKARYA))
    for y, words, colour in tips:
        c.point((TIP, y), color=colour, r=2.4)
        c.text((TIP + 0.25, y), words, pos="right", color=colour)
    c.text((TIP + 0.25, 0.55), "animals, plants, fungi", pos="right", color="muted")
    c.text((0.3, 0.0), "branch lengths are not times", pos="right", color="muted")
