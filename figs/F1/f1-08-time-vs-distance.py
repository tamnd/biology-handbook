"""F1, Chapter 8, fig:time-vs-distance. The time to diffuse a distance, for a small molecule in water. The line rises
two steps for each step across: the square law. Above a dashed line diffusion is too slow and a cell must pump.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, lg, decade_grid, log_line, time_dir, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

# distance marks (micrometres) and their names
PLACES = [(1.0, "bacterium"), (20.0, "body cell"), (1.0e6, "nerve")]
# time marks on the line: (micrometres, printed time)
MARKS = [(1.0, "0.5 ms"), (20.0, "0.2 s"), (1.0e6, "16 yr")]
# time ticks: (seconds, math label)
TIMES = [(1.0e-3, r"1\,\mathrm{ms}"), (1.0, r"1\,\mathrm{s}"), (3600.0, r"1\,\mathrm{hour}"),
         (86400.0, r"1\,\mathrm{day}"), (YEAR, r"1\,\mathrm{year}"), (1000 * YEAR, r"1000\,\mathrm{yr}")]
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]


@figure("f1-08-time-vs-distance", size=(w(0.9), 3.4), aspect="auto",
        alt="A chart with powers of ten on both axes. The horizontal axis is distance, from one micrometre to one"
            " metre. The vertical axis is diffusion time, from a ten-thousandth of a second up to more than a thousand"
            " years. A single straight line rises two steps for every one step across, the square law. Three points"
            " are marked on the line: a bacterium at one micrometre and about half a millisecond; a body cell at"
            " twenty micrometres and about a fifth of a second; and a nerve at one metre and about sixteen years."
            " Marks on the time axis read one millisecond, one second, one hour, one day, one year and a thousand"
            " years. A dashed line high up marks the region where diffusion is too slow and a cell must pump or push a"
            " flow instead.")
def time_vs_distance(c):
    # check the printed times
    assert abs(time_dir(1, D_SMALL) - 5e-4) < 1e-12
    assert abs(time_dir(20, D_SMALL) - 0.2) < 1e-9
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1

    y0, y1 = -4.0, lg(1000 * YEAR)
    f = ph.Frame(c, (0, 6), (y0, y1))
    decade_grid(c, f, XEXP, list(range(-4, 11)))
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB,
           yticks=[lg(s) for s, _ in TIMES], yticklabels=[name for _, name in TIMES], grid=False, over=(0.2, 0.3))

    # the one line, the square law: two steps up for one step across
    log_line(c, f, (1.0, time_dir(1, D_SMALL)), (1e6, time_dir(1e6, D_SMALL)), color=KEY, width=1.5)

    # a dashed line high up: slower than this, a cell must pump or push a flow
    yp = lg(86400.0)
    c.path([f(0, yp), f(6, yp)], color="muted", width=0.8, dash="dashed", layer=0)
    c.label(f(0, yp), "too slow: pump or flow", pos="above right", size="footnotesize", color="mutedtext", math=False)

    # the three points on the line, with their printed times
    for um, t in MARKS:
        p = (lg(um), lg(time_dir(um, D_SMALL)))
        c.point(f(*p), color=KEY, r=1.8)
        c.label(f(*p), t, pos="below right", size="footnotesize", gap=3, math=False)

    # the places, named at the top
    poses = ["above", "above", "above left"]
    for (um, name), where in zip(PLACES, poses):
        x = lg(um)
        c.path([f(x, y0), f(x, y1)], color="muted", width=0.5, dash="dashed", layer=0)
        c.label(f(x, y1), name, pos=where, size="footnotesize", gap=2, math=False)

    c.label(f(6, y0), "distance", pos="below", gap=12, math=False)
    c.label(f(0, y1), "time", pos="left", gap=12, math=False)
