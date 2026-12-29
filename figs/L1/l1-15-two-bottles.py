"""L1, Chapter 15, fig:l1-15-two-bottles. A clear and a dark bottle in a pond, and the oxygen in them. Made-up numbers."""

from _l1_15 import CODE, MUD, WATER, bottle, frame, slab, w  # noqa: F401
from bhb.figlib import figure, tint

START, CLEAR, DARK = 6.0, 8.6, 4.4


@figure("l1-15-two-bottles", size=(w(0.95), 3.1), panels=2, cols=2, ratios=(1, 1.75), aspect="auto", share=False,
        alt="On the left a cut through a pond with two bottles on a string below the surface, one clear with green "
            "dots in it and one dark. On the right a bar graph of oxygen in milligrams per litre from 0 to 10. A bar "
            "for sunrise reaches 6.0, a bar for the clear bottle after one day reaches 8.6, and a bar for the dark "
            "bottle after one day reaches 4.4. Two brackets mark the net production, 2.6, from 6.0 up to 8.6, and the "
            "breathing, 1.6, from 6.0 down to 4.4.")
def two_bottles(a, b):
    a.view(0, 4, 0, 6.6)
    a.polygon([(0, 0.55), (1.4, 0.3), (4, 0.6), (4, 5.4), (0, 5.4)], fill=WATER, color=None)
    a.polygon([(0, 0), (4, 0), (4, 0.6), (1.4, 0.3), (0, 0.55)], fill=MUD, color=None)
    a.segment((0, 5.4), (4, 5.4), color=tint("water", 0.1), width=1.0)
    a.segment((0.3, 5.9), (3.7, 5.9), color="ink", width=1.6)
    for x, dark in ((1.15, False), (2.85, True)):
        a.segment((x, 5.9), (x, 4.0), color="ink", width=0.8)
        bottle(a, x, 2.75, 1.28, dark)
    a.caption = "in the pond"
    frame(b, (0, 6.2), (0, 10), "", "oxygen (mg/L)", yticks=range(0, 11, 2), over=(0.0, 0.05))
    for x, v, fill, name in ((1.0, START, tint("water", 0.6), "sunrise"), (3.0, CLEAR, tint("plastid", 0.55), "clear"),
                             (5.0, DARK, "muted", "dark")):
        slab(b, x - 0.42, x + 0.42, 0, v, fill, width=0.8)
        b.text((x, v), f"{v:.1f}", pos="above", gap=2, size="footnotesize")
        b.text((x, 0), "\\strut " + name, pos="below", gap=2, size="footnotesize")
    b.segment((1.42, START), (6.1, START), color="muted", width=0.7, dash="dashed")
    for x, p, q, name in ((3.75, START, CLEAR, "net"), (5.75, DARK, START, "breathing")):
        b.path([(x - 0.12, p), (x, p), (x, q), (x - 0.12, q)], color="accent", width=1.1)
    b.text((3.82, 7.3), "net: 2.6", pos="right", gap=3, size="footnotesize")
    b.text((5.75, 6.0), "breathing: 1.6", pos="above", gap=3, size="footnotesize")
    b.caption = "oxygen after one day"
