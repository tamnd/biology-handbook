"""E1, Chapter 16, fig:e1-16-silverside (05-fish-that-grow-up-smaller.md). Length of silversides at day 190 over ten
generations, as the difference from the control, in millimetres. Read by eye from a graph of Conover, Munch and Arnott
2009, ref conover2009."""

from _e1_16 import CODE, fish, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

SMALL = [[0, 5.3, 4.6, 8.8, 9.2, 10.2, 8.8, 7.7, 7.0, 5.4, 12.0], [0, 1.4, 6.3, 8.6, 8.9, 9.7, 8.3, 9.5, 8.1, 5.9, 9.0]]
LARGE = [[0, -4.2, -4.6, -5.8, -9.0, -10.6, -11.5, -9.0, -6.2, -5.5, -7.0],
         [0, -3.3, -0.5, -7.9, -12.0, -12.5, -5.3, -9.8, -8.0, -4.8, -8.9]]
W, H = w(1), 3.3


@figure("e1-16-silverside", size=(W, H), aspect="equal",
        alt="A line graph over ten generations. The length compared with the control, in millimetres. Two populations from"
            " which the smallest fish were taken rise to about plus 10 in generation 5. Two from which the largest were"
            " taken fall to about minus 12, and come part of the way back after generation 5.")
def silverside(c):
    c.view(0, W, 0, H)
    box = (0.5, 0.55, 3.55, 2.85)
    f = ph.Frame(c, (0, 10.4), (-15, 15), box=box)
    c.polygon([f(0, -15), f(5, -15), f(5, 15), f(0, 15)], fill=tint("ink", 0.92), color=None)
    c.segment((box[0], box[1]), (box[2], box[1]), width=0.7)
    c.segment((box[0], box[1]), (box[0], box[3]), width=0.7)
    for t in range(0, 11, 1):
        c.tick(f(t, -15), (0, 1))
        if t % 2 == 0:
            c.label(f(t, -15), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    for v in range(-15, 16, 5):
        c.tick(f(0, v), (1, 0))
        c.label(f(0, v), f"${v:+d}$" if v else "$0$", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.path([f(0, 0), f(10.4, 0)], color="ink", width=0.9, dash="dashed")
    for rows, hollow, colour in ((SMALL, True, "ink"), (LARGE, False, "accent")):
        for row in rows:
            pts = [f(k, v) for k, v in enumerate(row)]
            c.path(pts, color=colour, width=1.1)
            for p in pts[1:]:
                c.point(p, r=2.1, color=colour, hollow=hollow)
    c.text((f(2.5, 0)[0], 3.0), "\\strut a choice of size", color="mutedtext")
    c.text((f(7.7, 0)[0], 3.0), "\\strut a random harvest", color="mutedtext")
    c.text(((box[0] + box[2]) / 2, 0.16), "\\strut generation")
    c.text((0.05, 3.22), "\\strut longer or shorter than the control (mm)", pos="right")
    x = 3.68
    c.text((x, f(0, 9.5)[1]), "\\strut smallest taken", pos="right")
    fish(c, x + 0.62, f(0, 5.9)[1], 1.0, fill="white")
    c.text((x, f(0, 0)[1]), "\\strut control", pos="right", color="mutedtext")
    c.text((x, f(0, -7.6)[1]), "\\strut largest taken", pos="right", color="accent")
    fish(c, x + 0.42, f(0, -10.6)[1], 0.66, fill=tint("accent", 0.55))
