"""F2, Chapter 6, fig:opening-plate. Two ponds in winter. Left: the real pond, a lid of ice floating on liquid water
near 4 degrees, with fish alive below. Right: an imagined pond in which ice sank, frozen solid with the fish trapped.
A bracket marked "ice floats" joins the two."""

from _f2_06 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint


def fish(c, at, s=0.18, color="ink"):
    x, y = at
    c.circle((x, y), s * 0.5, fill=tint(color, 0.5), color=color, width=0.6)
    c.polygon([(x - s * 0.5, y), (x - s * 0.95, y + s * 0.3), (x - s * 0.95, y - s * 0.3)],
              fill=tint(color, 0.5), color=color, width=0.6)


def pond(c, x0, x1, ground, sky, ice_top, ice_bot, water_fill, ice_fill):
    # the bowl of the pond, a trapezoid walls
    c.polygon([(x0, sky), (x0, ground), (x1, ground), (x1, sky)], fill="none", color="none")
    # water body
    c.polygon([(x0 + 0.1, ice_bot), (x1 - 0.1, ice_bot), (x1 - 0.1, ground + 0.1), (x0 + 0.1, ground + 0.1)],
              fill=water_fill, color=WATER, width=0.8)
    # ice lid
    c.polygon([(x0 + 0.1, ice_top), (x1 - 0.1, ice_top), (x1 - 0.1, ice_bot), (x0 + 0.1, ice_bot)],
              fill=ice_fill, color=WATER, width=0.8)


@figure("f2-06-opening-plate", size=(w(1), 3.0), aspect="auto",
        alt="Two ponds in winter, side by side. On the left, the real pond: a lid of ice floats on the top, and below"
            " it the water is liquid, with fish alive in the dark. A thermometer in the deep water reads about 4"
            " degrees Celsius. On the right, an imagined pond in which ice sinks: the pond has frozen solid from the"
            " bottom up, and the fish are trapped in the ice. A bracket joins the two and is marked ice floats.")
def opening_plate(c):
    # Left: the real pond. Ice lid on top, liquid water below, fish alive.
    pond(c, 0.3, 4.3, ground=0.3, sky=4.3, ice_top=3.7, ice_bot=3.2,
         water_fill=tint(WATER, 0.65), ice_fill=tint(WATER, 0.9))
    c.text((2.3, 3.45), "ice", pos="center", size="footnotesize", color="mutedtext")
    for p in ((1.3, 1.6), (2.6, 1.0), (3.4, 1.9), (1.9, 0.8)):
        fish(c, p)
    c.text((2.3, 2.6), r"$\approx 4\,^{\circ}$C", pos="center", size="footnotesize", color="ink", math=True)
    c.text((2.3, -0.05), "ice floats: the fish live on", pos="below", size="footnotesize", color="mutedtext")

    # bracket
    c.brace((4.6, 4.2), (6.0, 4.2), label=r"\text{ice floats}", color="accent")

    # Right: the imagined pond, frozen solid, fish trapped.
    pond(c, 6.3, 10.3, ground=0.3, sky=4.3, ice_top=3.7, ice_bot=0.4,
         water_fill=tint(WATER, 0.9), ice_fill=tint(WATER, 0.9))
    c.text((8.3, 3.45), "solid ice", pos="center", size="footnotesize", color="mutedtext")
    for p in ((7.3, 1.6), (8.6, 1.0), (9.4, 1.9), (7.9, 0.8)):
        fish(c, p, color="muted")
    c.text((8.3, -0.05), "if ice sank: frozen solid", pos="below", size="footnotesize", color="mutedtext")
