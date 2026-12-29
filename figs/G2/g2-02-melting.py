"""G2, Chapter 2, fig:g2-02-melting. Melting curves of one DNA at three salt contents, and 43 melting temperatures against the share of G and C (Marmur and Doty, 1962)."""

import numpy as np

from _g2_02 import frame, inch, rows, say, smooth, w
from bhb.figlib import figure

W, H = w(1), 2.75


@figure("g2-02-melting", size=(W, H), aspect="equal",
        alt=("Two charts. Panel a: absorbance against temperature for DNA of E. coli at three salt contents. Each curve rises steeply from "
        "1.0 to about 1.4. The rise lies near 70 degrees Celsius with 0.01 moles of salt in a litre, near 87 with 0.10 and near 99 with "
        "1.0. Panel b: 43 dots of melting temperature against the share of G and C, close to a straight line that rises from about 80 "
        "to about 100 degrees."))
def melting(c):
    inch(c, W, H)
    y0, high = 0.52, 1.72
    at = frame(c, 0.42, y0, 2.05, high, (60, 110), (0.95, 1.5), (60, 70, 80, 90, 100, 110), (1.0, 1.2, 1.4), "temperature (°C)", "absorbance", ynames=("$1.0$", "$1.2$", "$1.4$"))
    c.path([at(60, 1.2), at(110, 1.2)], color="muted", width=0.8, dash="dashed")
    data = rows("dna-melting-1962", "curves.csv")
    for k, (salt, color, x) in enumerate((("0.01", "series1", 66), ("0.10", "series2", 84), ("1.0", "series3", 101))):
        p = [(float(r["temperature_c"]), float(r["absorbance"])) for r in data if r["kcl_mol_per_l"] == salt]
        q = np.array([at(*v) for v in p])
        line = smooth(np.column_stack([q, np.zeros(len(q))]), 8)[:, :2]
        c.path(line, color=color, width=1.4)
        for v in q:
            c.circle(v, 0.028, fill=color, color="white", width=0.3)
        say(c, at(x, 1.47)[0], at(x, 1.47)[1], f"${salt}$", color=color)
    data = [(float(r["gc_percent"]), float(r["tm_c"])) for r in rows("dna-melting-1962", "tm.csv")]
    assert len(data) == 43
    at = frame(c, 3.18, y0, 1.90, high, (20, 80), (70, 105), (20, 40, 60, 80), (70, 80, 90, 100), "G and C (percent)", "melting temperature (°C)")
    c.path([at(x, 69.3 + 0.41 * x) for x in (25, 75)], color="ink", width=1.0)
    for v in data:
        c.circle(at(*v), 0.032, fill="series4", color="white", width=0.3)
    say(c, 0.10, H - 0.10, "(a)")
    say(c, 2.86, H - 0.10, "(b)")
