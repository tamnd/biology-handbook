"""F12, Chapter 16, fig:f12-16-road (section 5). From the news story to the paper, in five steps."""

from _f12_16 import FAINT, SHADE, pen, put, sheet, telephone, w
from bhb.figlib import figure

PANELS = 5
W, H = w(1), 1.72


@figure("f12-16-road", size=(W, H), aspect="equal", panels=PANELS, cols=5,
        alt="Five panels in a row, each with a drawing. Panel a, names: a newspaper with one line underlined. Panel b, search: a telephone with a search field and a list. Panel c, short text: a sheet of "
            "paper whose first paragraph is in a coloured frame. Panel d, pens: the same sheet with underlined pieces and a pen. Panel e, later: a pile of sheets, with a stamp across the top sheet.")
def road(a, b, d, e, f):
    for c in (a, b, d, e, f):
        c.view(0, 0.96, 0, 1.20)
    # a folded newspaper
    a.polygon([(0.10, 0.10), (0.90, 0.10), (0.90, 1.12), (0.10, 1.12)], fill=FAINT, color="ink", width=0.8)
    a.polygon([(0.05, 0.14), (0.85, 0.14), (0.85, 1.16), (0.05, 1.16)], fill="white", color="ink", width=1.0)
    a.segment((0.11, 1.06), (0.79, 1.06), color="ink", width=2.4)
    a.segment((0.11, 0.97), (0.60, 0.97), color="ink", width=1.6)
    for i, y in enumerate((0.85, 0.77, 0.69, 0.61, 0.53, 0.45, 0.37, 0.29, 0.21)):
        for x0, x1 in ((0.11, 0.42), (0.48, 0.79)):
            a.segment((x0, y), (x1 - (0.10 if i in (4, 8) else 0), y), color="muted", width=0.7)
    a.segment((0.46, 0.575), (0.81, 0.575), color="accent", width=2.2)
    a.caption = "names"
    telephone(b, 0.18, 0.06, 0.60, 1.10)
    b.caption = "search"
    sheet(d, 0.10, 0.06, 0.76, 1.10, lines=9)
    d.polygon([(0.15, 0.70), (0.81, 0.70), (0.81, 0.97), (0.15, 0.97)], fill=SHADE, color="accent", width=1.4)
    for i, y in enumerate((0.915, 0.835, 0.755)):
        d.segment((0.20, y), (0.76 if i < 2 else 0.55, y), color="ink", width=0.8)
    d.caption = "short text"
    sheet(e, 0.06, 0.06, 0.76, 1.10, lines=9)
    for x0, x1, y in ((0.16, 0.44, 0.885), (0.40, 0.70, 0.79), (0.16, 0.38, 0.605), (0.18, 0.52, 0.225)):
        e.segment((x0, y), (x1, y), color="accent", width=2.0)
    pen(e, 0.93, 0.62, 0.54, 0.245, "accent", 0.075)
    e.caption = "pens"
    for k, (x, y, t) in enumerate(((0.16, 0.16, -5), (0.07, 0.10, 4), (0.12, 0.05, 0))):
        sheet(f, x, y, 0.70, 0.98, lines=8, turn=t)
    q = put(0.47, 0.50, 1.0, 24)
    f.polygon(q([(-0.31, -0.10), (0.31, -0.10), (0.31, 0.10), (-0.31, 0.10)]), fill="white", color="accent", width=2.0)
    f.path(q([(-0.24, 0.0), (0.24, 0.0)]), color="accent", width=3.4)
    f.caption = "later"
