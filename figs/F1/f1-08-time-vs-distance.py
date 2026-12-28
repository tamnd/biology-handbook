"""F1, Chapter 8, fig:time-vs-distance. The time to diffuse a distance, for a small molecule in water. The line rises
two steps for each step across: the square law. Above a dashed line diffusion is too slow and a cell must pump.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, lg, log_line, time_dir, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

# places on the line: (micrometres, name, printed time)
PLACES = [(1.0, "bacterium: 0.5 ms", "right"), (20.0, "body cell: 0.2 s", "right"), (1.0e6, "nerve: 16 years", "left")]
# time ticks: (seconds, math label)
TIMES = [(1.0e-3, r"1\,\mathrm{ms}"), (1.0, r"1\,\mathrm{s}"), (3600.0, r"1\,\mathrm{hour}"),
         (86400.0, r"1\,\mathrm{day}"), (YEAR, r"1\,\mathrm{year}"), (1000 * YEAR, r"1000\,\mathrm{yr}")]
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]


@figure("f1-08-time-vs-distance", size=(w(0.9), 3.2), aspect="auto",
        alt="A chart with powers of ten on both axes. The horizontal axis is distance, from one micrometre to"
            " one metre. The vertical axis is diffusion time, from a ten-thousandth of a second up to more than"
            " a thousand years. A single straight line rises two steps for every one step across, the square"
            " law. Three points are marked on the line: a bacterium at one micrometre and about half a"
            " millisecond; a body cell at twenty micrometres and about a fifth of a second; and a nerve at one"
            " metre and about sixteen years. A small corner under the line shows one step across and two steps"
            " up. Marks on the time axis read one millisecond, one second, one hour, one day, one year and a"
            " thousand years. A dashed line high up marks the region where diffusion is too slow and a cell must"
            " pump or push a flow instead.")
def time_vs_distance(c):
    # check the printed times
    assert abs(time_dir(1, D_SMALL) - 5e-4) < 1e-12
    assert abs(time_dir(20, D_SMALL) - 0.2) < 1e-9
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1

    y0, y1 = -4.6, lg(1000 * YEAR)
    f = ph.Frame(c, (0, 6), (y0, y1))
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB,
           yticks=[lg(s) for s, _ in TIMES], yticklabels=[name for _, name in TIMES], grid=False, over=(0.2, 0.3))
    # the one line, the square law: two steps up for one step across
    log_line(c, f, (1.0, time_dir(1, D_SMALL)), (1e6, time_dir(1e6, D_SMALL)), color=KEY, width=1.5)
    y2, y3 = lg(time_dir(1e3, D_SMALL)), lg(time_dir(1e4, D_SMALL))
    c.path([f(3, y2), f(4, y2), f(4, y3)], color="muted", width=0.8)
    c.text(f(3.5, y2), "one step across", pos="below right", size="footnotesize", color="mutedtext", gap=3)
    c.text(f(4, (y2 + y3) / 2), "two steps up", pos="right", size="footnotesize", color="mutedtext", gap=4)
    # a dashed line high up: slower than this, a cell must pump or push a flow
    yp = lg(86400.0)
    c.path([f(0, yp), f(6, yp)], color="muted", width=0.8, dash="dashed", layer=0)
    c.text(f(0.08, yp), "too slow: pump or flow", pos="above right", size="footnotesize", color="mutedtext")
    # the three places on the line, with their printed times
    for um, words, side in PLACES:
        p = f(lg(um), lg(time_dir(um, D_SMALL)))
        c.point(p, color=KEY, r=1.8)
        c.text(p, words, pos=side, size="footnotesize", gap=10)
    c.text(f(6, y0), "distance", pos="below", gap=20)
    c.text(f(0, y1), "time", pos="above", gap=12)
