"""F1, Chapter 8, fig:across-scales. The same small molecule at three scales. Across a bacterium and a body cell
diffusion is quick; down a nerve it would take years, so the cell runs a motor along a track instead.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, crooked, flow, time_dir, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-08-across-scales", size=(w(0.9), 2.8), aspect="auto",
        alt="Three scenes in a row, drawn larger to the right. First, a tiny bacterium about one micrometre wide,"
            " labelled crossed in about half a millisecond, with a short crooked diffusion arrow across it. Second, a"
            " body cell about twenty micrometres wide, labelled crossed in about a fifth of a second, with a longer"
            " crooked arrow. Third, a nerve cell: a small round body at the left and a long track running off to the"
            " right to a distant end one metre away. A crooked diffusion arrow along the track is labelled sixteen"
            " years; a long smooth arrow along the same track, a motor, is labelled about two weeks. The first two"
            " cross by diffusion; the third must pump.")
def across_scales(c):
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1

    # 1: a bacterium, crossed by diffusion in about half a millisecond
    c.circle((1.0, 2.4), 0.45, fill=tint(KEY, 0.5), color=KEY, width=1.0)
    crooked(c, (0.65, 2.4), (1.35, 2.5), color=KEY, width=0.9, steps=7, wobble=0.12)
    for k, t in enumerate(["bacterium", r"1 $\mu$m", "~0.5 ms"]):
        c.text((1.0, 1.6 - 0.42 * k), t, pos="center", size="footnotesize")

    # 2: a body cell, crossed by diffusion in about a fifth of a second
    c.circle((3.4, 2.4), 1.0, fill=tint(KEY, 0.5), color=KEY, width=1.1)
    crooked(c, (2.5, 2.3), (4.3, 2.6), color=KEY, width=0.9, steps=9, wobble=0.12)
    for k, t in enumerate(["body cell", r"20 $\mu$m", "~0.2 s"]):
        c.text((3.4, 1.1 - 0.42 * k), t, pos="center", size="footnotesize")

    # 3: a nerve, a round body and a long track; diffusion is hopeless, so a motor runs the track
    c.circle((6.1, 2.8), 0.4, fill=tint(KEY, 0.5), color=KEY, width=1.0)
    c.path([(6.4, 2.8), (11.4, 2.8)], color="muted", width=0.9)
    for xt in (7.4, 8.6, 9.8, 11.0):
        c.point((xt, 2.8), color="ink", r=1.1)
    crooked(c, (6.6, 3.3), (11.2, 3.5), color=KEY, width=0.9, steps=15, wobble=0.07)
    c.label((8.8, 3.6), "diffusion, 16 yr", pos="above", size="footnotesize", color=KEY, math=False)
    flow(c, (6.6, 2.3), (11.2, 2.3), color="signal", width=1.3)
    c.label((8.8, 2.1), "a motor, ~2 weeks", pos="below", size="footnotesize", math=False)
    for k, t in enumerate(["nerve", "1 m", "pump"]):
        c.text((8.8, 1.3 - 0.42 * k), t, pos="center", size="footnotesize")
