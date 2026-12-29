"""B1, Chapter 6, fig:b1-06-cold-warm-hot (section 4). Measured growth rates of four microbes against temperature, in percent of the best."""

import numpy as np

from _b1_06 import CODE, rates, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.2
SHOW = [("Colwellia psychrerythraea", "series1", "Colwellia", 11, False), ("Escherichia coli", "series2", "E. coli", 37, True),
        ("Geobacillus stearothermophilus", "series3", "Geobacillus", 66, False), ("Methanopyrus kandleri", "series4", "Methanopyrus", 105, True)]


@figure("b1-06-cold-warm-hot", size=(W, H), aspect="equal",
        alt="A chart with temperature from 0 to 125 degrees across and growth rate in percent of the best up. Four hills made of points stand side by side. "
            "Colwellia has its best at 14 degrees and still half of it at 2 degrees. Escherichia coli has its best at 39 degrees and 13 percent at 48. "
            "Geobacillus has its best at 68 degrees. Methanopyrus has its best at 105 degrees and 8 percent at 122. Each hill rises slowly on the left and falls "
            "steeply on the right.")
def hills(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 125), (0, 100), box=(0.50, 0.50, W - 0.14, 2.56))
    f.axes(x="", y="", xticks=range(0, 126, 25), yticks=range(0, 101, 25), over=0.06)
    say(c, 0.02, H - 0.10, "growth rate in percent of the best", pos="right")
    say(c, W - 0.08, 0.12, "temperature in degrees Celsius", pos="left")
    data = rates()
    for name, color, short, x, hollow in SHOW:
        t, r = data[name]
        p = 100 * r / r.max()
        kt = np.unique(t)
        kp = np.array([p[t == u].mean() for u in kt])
        c.path(f.pts(kt, kp), color=color, width=1.2)
        for u, v in zip(t, p, strict=True):
            c.point(f(u, v), color=color, r=2.0, hollow=hollow)
        c.text((f(x, 0)[0], f(0, 100)[1] + 0.17), rf"\strut\emph{{{short}}}", color=color)
