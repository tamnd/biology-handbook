"""F2, Chapter 16, fig:electron-tower. The respiratory chain as a staircase: electrons from food fall step by step
to oxygen, and the fall drives the making of ATP."""

from _f2_16 import CODE, bow, electron, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-16-electron-tower", size=(w(0.96), 2.8),
        alt="A descending staircase from upper left to lower right, with energy up the side. At the top left, a step"
            " labelled NADH holds high-energy electrons. The electrons fall down three large steps, each marked pumps"
            " protons, to reach the bottom right, where oxygen takes them and becomes water. A down arrow beside each"
            " step is labelled energy released. A bracket on the right spans the whole drop and reads about 1.1 volts"
            " of pull from NADH to oxygen. A line below reads the energy of the fall pumps protons across a membrane,"
            " and the protons flowing back make ATP.")
def electron_tower(c):
    pitch, drop, wide, high = 1.08, 0.36, 0.42, 0.24
    x = [i * pitch for i in range(5)]
    y = [-i * drop for i in range(5)]
    # the membrane slopes with the stairs; three proteins sit in it
    a, b = 0.52, 3.72
    top, foot = [(t, -drop * t / pitch + 0.13) for t in (a, b)], [(t, -drop * t / pitch - 0.13) for t in (b, a)]
    c.polygon(top + foot, fill=tint("membrane", 0.75), color=None)
    c.segment(*top, color="membrane", width=1.4)
    c.segment(*foot, color="membrane", width=1.4)
    names = [r"electrons\\from food:\\NADH", "iron", "iron", r"iron and\\copper", r"oxygen\\becomes\\water"]
    fills = [tint("energy", 0.6), "#eed3c8", "#eed3c8", "#e6bfae", tint("water", 0.6)]
    for i in range(5):
        h = high + 0.03 if i in (0, 4) else high
        c.rounded_rect(x[i] - wide, y[i] - h, x[i] + wide, y[i] + h, 0.06, fill=fills[i], width=1.0)
        lines(c, (x[i], y[i]), names[i])
        if i:
            p, q = (x[i - 1] + wide + 0.02, y[i - 1] + 0.17), (x[i], y[i] + h + 0.02)
            bow(c, p, (q[0] - 0.02, p[1] + 0.02), (q[0], p[1]), q, color="accent", width=1.4, arrow="->")
            electron(c, p[0] + 0.23, p[1] + 0.0, 0.045)
        if 0 < i < 4:
            c.arrow((x[i], y[i] - h - 0.02), (x[i], y[i] - h - 0.3), color="energy", width=2.0)
            lines(c, (x[i], y[i] - h - 0.32), r"energy\\stored", pos="below", gap=0)
    far = x[4] + 0.14
    c.segment((wide + 0.04, 0.27), (far + 0.08, 0.27), color="muted", width=0.8, dash="dashed")
    c.arrow((far, 0.25), (far, y[4] + high + 0.06), width=1.1, both=True)
    lines(c, (far - 0.05, -0.12), r"about\\1.1 volts", pos="left", align="right")
    c.text((x[2], 0.31), "the fall of the electrons", pos="above", color="accent")
