"""L1, Chapter 16, fig:l1-16-nitrogen-cycle. The path of nitrogen in a field, dry on the left and flooded on the right."""

from _l1_16 import CODE, MUD, SOIL, WATER, bean, flow, leaf, rice, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

GROUND = 4.35


@figure("l1-16-nitrogen-cycle", size=(w(1), 3.55), aspect="equal",
        alt="A cut through a field with air above. On the left dry soil with air, on the right mud under water. An arrow marked"
            " fixation leads from the air into nodules on the roots of a bean. Dead leaves turn into ammonium, ammonium into"
            " nitrite and nitrate in the dry soil, and roots take up both ends. In the mud an arrow leads from nitrate up to the"
            " air.")
def nitrogen_cycle(c):
    c.view(0, 10.58, 0, 7.1)
    slab(c, 0, 6.75, 0, GROUND, SOIL, edge=None)
    slab(c, 6.75, 10.58, 0, 3.95, MUD, edge=None)
    slab(c, 6.75, 10.58, 3.95, 4.25, WATER, edge=None)
    c.path([(0, GROUND), (6.35, GROUND), (6.55, 4.55), (6.75, 4.5), (6.9, 3.95), (10.58, 3.95)], color="ink", width=0.8)
    c.polygon([(6.35, GROUND), (6.55, 4.55), (6.75, 4.5), (6.9, 3.95), (6.75, 3.9), (6.3, 4.2)], fill=SOIL, color=None)
    c.path([(6.35, GROUND), (6.55, 4.55), (6.75, 4.5), (6.9, 3.95)], color="ink", width=0.8)
    c.segment((6.86, 4.25), (10.58, 4.25), color="water", width=0.8)
    for x, y in ((1.3, 1.5), (3.0, 0.4), (6.2, 3.3), (6.3, 0.6), (0.5, 3.75), (3.6, 3.9), (3.9, 1.2)):
        c.circle((x, y), 0.07, fill="white", color="muted", width=0.5)
    bean(c, 2.15, GROUND, 2.05, width=0.9)
    for x in (7.55, 8.1, 9.95):
        rice(c, x, 3.95, 1.30)
    for x, y, a in ((4.45, 4.42, 10), (4.95, 4.47, 170), (5.05, 4.43, 25), (4.75, 4.60, -10)):
        leaf(c, x, y, 0.5, a, fill=tint("accent", 0.6), edge="ink", width=0.6)
    words(c, 0.1, 6.85, "nitrogen gas", pos="right", gap=0)
    words(c, 10.48, 6.85, "nitrogen gas", pos="left", gap=0)
    # into the bean
    flow(c, (0.55, 6.55), (0.15, 4.6), (1.42, 3.62), width=1.8)
    words(c, 0.1, 2.55, "fixation", pos="right", gap=0, color="accent")
    words(c, 0.1, 2.20, "in nodules", pos="right", gap=0)
    # through the soil
    x = 4.95
    for y, name in ((3.25, "ammonium"), (1.85, "nitrite"), (0.45, "nitrate")):
        words(c, x, y, name)
    flow(c, (x, 4.25), (x, 3.9), (x, 3.52))
    flow(c, (x, 3.0), (x, 2.6), (x, 2.12))
    flow(c, (x, 1.6), (x, 1.2), (x, 0.72))
    words(c, x + 0.1, 2.55, r"\emph{Nitrosomonas}", pos="right", gap=2)
    words(c, x + 0.1, 1.15, r"\emph{Nitrospira}", pos="right", gap=2)
    # back into the bean
    flow(c, (4.15, 3.25), (3.6, 3.3), (3.12, 3.55), color="plastid")
    flow(c, (4.35, 0.45), (2.9, 0.55), (2.42, 2.75), color="plastid")
    words(c, 2.45, 1.15, "uptake", pos="left", gap=2, color="plastid")
    # out of the mud
    flow(c, (5.55, 0.45), (9.35, 0.05), (9.3, 6.55), width=1.8)
    words(c, 8.50, 3.00, "denitrifying", pos="left", gap=0)
    words(c, 8.50, 2.65, "bacteria", pos="left", gap=0)
    words(c, 10.48, 0.3, "no oxygen", pos="left", gap=0)
    words(c, 0.1, 0.3, "air in the soil", pos="right", gap=0)
