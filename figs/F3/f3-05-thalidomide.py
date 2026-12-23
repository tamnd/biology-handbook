"""F3, Chapter 5, fig:thalidomide. The two mirror forms of thalidomide. One carbon is the stereocentre, with a
hydrogen on a wedge. In the body the two forms turn into each other, so a patient given one form soon carries both
(Reist and others 1998). The rings are drawn in outline."""

import math

from _f3_05 import wedge, w  # noqa: F401
from bhb.figlib import figure


def poly(cx, cy, n, r, phase):
    return [(cx + r * math.cos(math.radians(phase + i * 360 / n)),
             cy + r * math.sin(math.radians(phase + i * 360 / n))) for i in range(n)]


def carbonyl(c, v, direction, label_pos):
    dx, dy = direction
    out = (v[0] + dx, v[1] + dy)
    nx, ny = -dy, dx
    L = math.hypot(nx, ny)
    nx, ny = 0.045 * nx / L, 0.045 * ny / L
    c.segment((v[0] + nx, v[1] + ny), (out[0] + nx, out[1] + ny), color="ink", width=1.0)
    c.segment((v[0] - nx, v[1] - ny), (out[0] - nx, out[1] - ny), color="ink", width=1.0)
    c.label(out, r"\mathrm{O}", pos=label_pos)


def molecule(c, ox, flip):
    # the glutarimide six-ring, with the stereocentre at the bottom vertex
    gc = (ox, 1.0)
    gv = poly(gc[0], gc[1], 6, 0.52, -90)      # -90 bottom, 90 top, 30 upper-right, 150 upper-left
    cstar = gv[0]
    for i in range(6):
        c.segment(gv[i], gv[(i + 1) % 6], color="ink", width=1.3)
    c.label(gv[3], r"\mathrm{NH}", pos="above")
    carbonyl(c, gv[2], (0.42, 0.18), "right")
    carbonyl(c, gv[4], (-0.42, 0.18), "left")
    c.circle(cstar, 0.07, fill="accent", color="accent", width=0.8)
    # the hydrogen on a wedge, toward the reader
    wedge(c, cstar, (cstar[0], cstar[1] - 0.72))
    c.label((cstar[0], cstar[1] - 0.78), r"\mathrm{H}", pos="below")
    # the bond to the phthalimide nitrogen, to the outer side
    npos = (ox - flip * 0.95, cstar[1] + 0.02)
    c.segment(cstar, npos, color="ink", width=1.3)
    c.label(npos, r"\mathrm{N}", pos="below")
    # the five-membered imide ring, fused to a benzene ring, further out
    p5 = poly(ox - flip * 1.55, cstar[1] + 0.42, 5, 0.46, 90 - flip * 18)
    # order the pentagon so the vertex nearest N sits by npos
    for i in range(5):
        c.segment(p5[i], p5[(i + 1) % 5], color="ink", width=1.2)
    c.segment(npos, min(p5, key=lambda q: (q[0] - npos[0]) ** 2 + (q[1] - npos[1]) ** 2),
              color="ink", width=1.2)
    # two carbonyls on the pentagon, pointing up and out
    top2 = sorted(p5, key=lambda q: -q[1])[:2]
    for v in top2:
        carbonyl(c, v, (flip * 0.12 * (1 if v[0] > ox - flip * 1.55 else -1), 0.4), "above")
    # the benzene ring fused on the far edge of the pentagon
    far = sorted(p5, key=lambda q: (q[0] - ox) * flip)[:2]   # the two outermost pentagon vertices
    mx = (far[0][0] + far[1][0]) / 2
    my = (far[0][1] + far[1][1]) / 2
    bc = (mx - flip * 0.55, my)
    bz = poly(bc[0], bc[1], 6, 0.5, 0)
    for i in range(6):
        c.segment(bz[i], bz[(i + 1) % 6], color="ink", width=1.3)
    c.circle(bc, 0.27, color="ink", width=0.9)


@figure("f3-05-thalidomide", size=(w(1), 3.1),
        alt="Two outline drawings of thalidomide, one on each side of a double-headed arrow. Each has a six-membered"
            " ring carrying an N-H and two carbon-oxygen double bonds, joined at the stereocentre carbon to a nitrogen"
            " that belongs to a five-membered ring fused to a benzene ring. A hydrogen sits on a solid wedge at the"
            " stereocentre, marked with a red dot. The right molecule is the mirror image of the left. The double"
            " arrow is labelled the forms turn into each other in the body.")
def thalidomide(c):
    molecule(c, -2.3, +1)
    molecule(c, 2.3, -1)
    c.arrow((-0.6, 0.6), (0.6, 0.6), color="ink", width=1.2, both=True)
    c.text((0.0, 0.95), "in the body", pos="above", size="footnotesize")
    c.text((0.0, 0.3), "the two forms turn into each other", pos="below", size="footnotesize")
    c.text((-2.3, -0.6), "one mirror form", pos="below")
    c.text((2.3, -0.6), "the other", pos="below")
