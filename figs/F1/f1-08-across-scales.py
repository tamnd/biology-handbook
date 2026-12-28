"""F1, Chapter 8, fig:across-scales. The same small molecule at three scales. Across a bacterium and a body cell
diffusion is quick; down a nerve it would take years, so the cell runs a motor along a track instead.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, crooked, flow, time_dir, w  # noqa: F401
from _f1_shapes import rod
from bhb.figlib import figure, tint


@figure("f1-08-across-scales", size=(w(0.9), 1.85), aspect="equal",
        alt="Three scenes in a row, drawn larger to the right. First, a tiny bacterium about one micrometre wide,"
            " labelled crossed in about half a millisecond, with a short crooked diffusion arrow across it. Second, a"
            " body cell about twenty micrometres wide, labelled crossed in about a fifth of a second, with a longer"
            " crooked arrow. Third, a nerve cell: a small round body at the left and a long track running off to the"
            " right to a distant end one metre away. A crooked diffusion arrow along the track is labelled sixteen"
            " years; a long smooth arrow along the same track, a motor, is labelled about two weeks. The first two"
            " cross by diffusion; the third must pump.")
def across_scales(c):
    # the unit of the canvas is one inch
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1
    soft = tint(KEY, 0.75)
    # 1: a bacterium, crossed by diffusion in about half a millisecond
    rod(c, 0.42, 1.2, 0.42, 0.24, fill=soft, color=KEY)
    crooked(c, (0.27, 1.19), (0.57, 1.21), color=KEY, width=0.8, steps=6, wobble=0.1)
    # 2: a body cell, crossed by diffusion in about a fifth of a second
    c.circle((1.6, 1.2), 0.5, fill=soft, color=KEY, width=1.0)
    crooked(c, (1.16, 1.17), (2.04, 1.24), color=KEY, width=0.9, steps=9, wobble=0.08)
    # 3: a nerve, a round body and a long track; diffusion is hopeless, so a motor runs the track
    c.circle((2.62, 1.2), 0.15, fill=soft, color=KEY, width=1.0)
    c.segment((2.77, 1.2), (4.62, 1.2), color=KEY, width=1.6)
    for dy in (-0.08, 0.08):
        c.segment((4.62, 1.2), (4.7, 1.2 + dy), color=KEY, width=1.2)
    crooked(c, (2.85, 1.42), (4.6, 1.42), color=KEY, width=0.9, steps=17, wobble=0.026)
    c.text((3.72, 1.7), "\\strut diffusion: about 16 years", pos="center", size="footnotesize", color=KEY)
    flow(c, (2.85, 1.05), (4.6, 1.05), color="signal", width=1.3)
    c.text((3.72, 0.86), "\\strut a motor: about 2 weeks", pos="center", size="footnotesize")
    for x, rows in ((0.42, ("bacterium", "1 $\\mu$m", "$\\approx$ 0.5 ms")),
                    (1.6, ("body cell", "20 $\\mu$m", "$\\approx$ 0.2 s")), (3.72, ("nerve", "1 m", "pump"))):
        for k, words in enumerate(rows):
            c.text((x, 0.48 - 0.18 * k), "\\strut " + words, pos="center", size="footnotesize")
