"""F2, Chapter 8, fig:limiting. The balloon test: with the baking soda fixed, more vinegar makes more gas until the
baking soda runs out, then the balloon stops growing."""

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def bottle(c, x, balloon_r, liquid=0.5, soda=False):
    base, bw, bh = 0.4, 0.9, 1.3
    c.rounded_rect(x - bw / 2, base, x + bw / 2, base + bh, 0.08, color="ink", width=1.0, fill="white")
    # the vinegar inside
    c.polygon([(x - bw / 2 + 0.03, base + 0.03), (x + bw / 2 - 0.03, base + 0.03),
               (x + bw / 2 - 0.03, base + liquid), (x - bw / 2 + 0.03, base + liquid)],
              fill=tint("water", 0.4), color=None)
    # the neck
    c.polygon([(x - 0.2, base + bh), (x + 0.2, base + bh), (x + 0.16, base + bh + 0.28),
               (x - 0.16, base + bh + 0.28)], color="ink", width=1.0, fill="white")
    # leftover baking soda as white counters at the bottom
    if soda:
        for dx in (-0.18, 0.0, 0.18):
            c.circle((x + dx, base + 0.12), 0.06, color="ink", width=0.5, fill="white")
    # the balloon on the neck
    cy = base + bh + 0.28 + balloon_r
    c.circle((x, cy), balloon_r, color="ink", width=1.0, fill=tint("signal", 0.4))
    c.polygon([(x - 0.07, cy - balloon_r), (x + 0.07, cy - balloon_r), (x, cy - balloon_r - 0.12)],
              color="ink", width=0.8, fill=tint("signal", 0.4))


@figure("f2-08-limiting", size=(w(0.9), 3.1),
        alt="Three bottles in a row, each with a fixed scoop of baking soda and a balloon over the neck. The first"
            " bottle gets a little vinegar and the balloon is small, with leftover baking soda drawn at the bottom."
            " The second gets more vinegar and the balloon is medium. The third gets a lot of vinegar and the balloon"
            " is large, with leftover vinegar drawn as liquid. To the right, a graph of balloon size against the"
            " amount of vinegar rises as a straight line and then flattens; the bend is marked the point where the"
            " baking soda runs out.")
def limiting(c):
    bottle(c, 0.9, 0.34, liquid=0.25, soda=True)
    bottle(c, 2.5, 0.55, liquid=0.5)
    bottle(c, 4.1, 0.78, liquid=0.95)
    c.text((0.9, 0.0), "a little", pos="below", size="footnotesize")
    c.text((2.5, 0.0), "more", pos="below", size="footnotesize")
    c.text((4.1, 0.0), "a lot", pos="below", size="footnotesize")
    c.text((2.5, -0.5), "vinegar added", pos="below", size="footnotesize")

    # the graph on the right
    gx, gy, sx, sy = 6.6, 0.4, 0.9, 0.72
    c.arrow((gx, gy), (gx + 4.6, gy), width=0.9)
    c.arrow((gx, gy), (gx, gy + 3.9), width=0.9)
    c.text((gx + 4.6, gy - 0.05), "vinegar", pos="below", size="footnotesize")
    c.text((gx - 0.05, gy + 3.9), "balloon size", pos="above", size="footnotesize")
    bend = (gx + 2.5 * sx, gy + 3.0 * sy)
    end = (gx + 4.3 * sx, gy + 3.0 * sy)
    c.curve([(gx, gy), bend, end], color="accent", width=1.3)
    c.point(bend, r=1.8)
    c.helper(bend, (bend[0], gy))
    c.text((bend[0] + 0.2, bend[1] + 0.3), "baking soda runs out", pos="right", size="footnotesize")
