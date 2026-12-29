"""M1, Chapter 4, fig:m1-04-ramachandran (section 2). The two angles of the residues of ten proteins, without and with a side chain."""

from _m1_04 import rows
from bhb.figlib import figure, tint

W, H = 5.29, 3.0
TICKS = [-180, -90, 0, 90, 180]


def field(c, pts, size):
    c.view(-262, 200, -248, 205)
    c.path([(-180, -180), (180, -180), (180, 180), (-180, 180)], closed=True, color="ink", width=0.6)
    for t in (-90, 0, 90):
        c.path([(t, -180), (t, 180)], color="light", width=0.4)
        c.path([(-180, t), (180, t)], color="light", width=0.4)
    for t in TICKS:
        c.path([(t, -180), (t, -187)], color="ink", width=0.5)
        c.path([(-180, t), (-187, t)], color="ink", width=0.5)
        c.label((t, -189), f"{t}", pos="below", tick=True, size="footnotesize")
        c.label((-189, t), f"{t}", pos="left", tick=True, size="footnotesize")
    c.stipple(pts, size, color="ink")
    c.label((0, -231), r"\phi", pos="center")
    c.label((-250, 45), r"\psi", pos="center")


@figure("m1-04-ramachandran", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two square maps with phi from minus 180 to 180 degrees across and psi from minus 180 to 180 degrees up. Left: 1,875 residues that are neither glycine nor "
            "proline. Most dots crowd into two boxes on the left half, one marked helix near minus 63 and minus 41 and one marked strand near minus 119 and 138; the "
            "right half is almost empty. Right: 187 glycines, whose dots lie on both halves of the map.")
def ramachandran(a, b):
    r = [x for x in rows("angles.csv") if x["phi"] and x["psi"]]
    gly = [(float(x["phi"]), float(x["psi"])) for x in r if x["residue"] == "GLY"]
    rest = [(float(x["phi"]), float(x["psi"])) for x in r if x["residue"] not in ("GLY", "PRO")]
    assert (len(rest), len(gly)) == (1875, 187)
    field(a, rest, 4.0)
    field(b, gly, 7.0)
    a.path([(-100, -70), (-40, -70), (-40, -10), (-100, -10)], closed=True, color="accent", width=1.2)
    a.path([(-180, 90), (-45, 90), (-45, 180), (-180, 180)], closed=True, color="accent", width=1.2)
    a.text((-12, -60), "helix", pos="right", color="accent", gap=1)
    a.text((-38, 135), "strand", pos="right", color="accent", gap=1)
    a.caption = "1,875 residues with a side chain"
    b.caption = "187 glycines"
    _ = tint
