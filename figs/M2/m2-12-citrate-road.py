"""M2, Chapter 12, fig:m2-12-citrate-road. Two carbons leave the matrix inside citrate, and the rest goes back."""

from _m2_12 import bilayer, inch
from _m2_map import coin, square
from bhb.figlib import BACK, figure, tint


def way(c, pts, hot=False, **kw):
    c.path(pts, arrow="->", color="accent" if hot else "ink", width=1.7 if hot else 1.1, **kw)


@figure(
    "m2-12-citrate-road",
    size=(5.3, 3.35),
    alt=(
        "Two rooms with the inner membrane of a mitochondrion between them. Below, in the matrix, pyruvate gives acetyl-CoA, which"
        " joins with oxaloacetate to citrate. A thick arrow takes citrate up through a gate in the membrane into the cytosol."
        " There, with ATP, it falls into acetyl-CoA, which goes on to fat, and oxaloacetate. Oxaloacetate takes electrons from"
        " NADH and becomes malate; malate becomes pyruvate, gives NADPH and carbon dioxide, and pyruvate goes back through a"
        " second gate. Malate can also go back through the citrate gate."
    ))
def road(c):
    inch(c)
    c.rounded_rect(-0.35, -0.42, 4.9, 1.0, 0.06, fill="#F6F3EE", color=None, layer=BACK)
    bilayer(c, -0.35, 4.9, 1.13, high=0.17, step=0.105, gaps=((0.72, 1.18), (3.72, 4.12)))
    for x in (0.95, 3.92):
        c.rounded_rect(x - 0.17, 0.99, x + 0.17, 1.27, 0.06, fill=tint("protein", 0.7), color="protein", width=1.0)
    c.text((4.87, 2.72), "cytosol", pos="left", color="muted")
    c.text((4.87, -0.3), "matrix", pos="left", color="muted")
    # the matrix
    c.text((3.92, 0.55), "pyruvate")
    c.text((2.45, 0.55), "acetyl-CoA", color="accent")
    c.text((2.0, -0.1), "oxaloacetate")
    c.text((0.95, 0.55), "citrate", color="accent")
    way(c, [(3.58, 0.55), (2.86, 0.55)])
    c.label((3.2, 0.33), r"\mathrm{CO_{2}}", pos="center", color="muted")
    way(c, [(2.04, 0.55), (1.26, 0.55)], True)
    c.spline([(1.9, 0.02), (1.72, 0.32), (1.5, 0.48)], color="ink", width=1.1)
    # up
    way(c, [(0.95, 0.68), (0.95, 1.72)], True)
    c.text((0.95, 1.85), "citrate", color="accent")
    way(c, [(0.95, 1.98), (0.95, 2.36)], True)
    coin(c, (0.62, 2.16), 3, word="left")
    c.text((0.95, 2.5), "acetyl-CoA", color="accent")
    way(c, [(1.4, 2.5), (1.95, 2.5)], True)
    c.text((2.0, 2.5), "to fat and cholesterol", pos="right", color="accent")
    way(c, [(1.22, 1.88), (1.68, 1.95)])
    c.text((2.13, 1.97), "oxaloacetate")
    way(c, [(2.58, 1.97), (3.02, 1.97)])
    square(c, (2.8, 2.17), full=True, word="right")
    c.text((3.28, 1.97), "malate")
    way(c, [(3.52, 1.92), (3.8, 1.74)])
    square(c, (4.06, 2.0), full=True, cut=True, word="right")
    c.text((3.92, 1.6), "pyruvate")
    way(c, [(3.92, 1.47), (3.92, 0.7)])
    c.path([(3.2, 1.85), (3.05, 1.5), (1.45, 1.5), (1.03, 1.3)], color="muted", width=1.0, dash="densely dashed", arrow="->")
