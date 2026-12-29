"""F9, Chapter 7, fig:f9-07-spring-1900. The dates of the papers of 1900, after Sturtevant (1965), chapter 4."""

from datetime import date

from _f9_07 import CODE, rect, w  # noqa: F401
from bhb.figlib import figure

START, END = date(1899, 12, 1), date(1900, 8, 1)
X0, X1 = 2.55, 15.6
MONTHS = [(1899, 12, "Dec"), (1900, 1, "Jan"), (1900, 2, "Feb"), (1900, 3, "Mar"), (1900, 4, "Apr"), (1900, 5, "May"),
          (1900, 6, "Jun"), (1900, 7, "Jul")]
LANES = {"de Vries": 6.6, "Correns": 4.5, "Tschermak": 2.8, "Bateson": 1.1}


def px(y, m, d):
    return X0 + (date(y, m, d) - START).days * (X1 - X0) / (END - START).days


@figure("f9-07-spring-1900", size=(w(1), 2.95), aspect="equal",
        alt=("A calendar from December 1899 to July 1900 with four lanes. De Vries: open dots on 14 and 26 "
             "March, a full dot on 25 April, a light bar in July. Correns: an open dot on 22 December, a full "
             "dot on 25 January, a bar in May. Tschermak: a bar over May and June. Bateson: a red dot on 8 "
             "May, talk in London. A dashed arrow at 21 April from de Vries to Correns: reprint arrives."))
def spring(c):
    c.view(0, 15.87, 0, 8.85)
    for y, m, name in MONTHS:
        x = px(y, m, 1)
        x2 = px(y + m // 12, m % 12 + 1, 1)
        for lane in LANES.values():
            c.segment((x, lane - 0.2), (x, lane + 0.2), color="muted", width=0.8)
        c.text(((x + x2) / 2, 8.2), "\\strut " + name, pos="center", size="footnotesize")
    for lane in LANES.values():
        c.segment((X1, lane - 0.2), (X1, lane + 0.2), color="muted", width=0.8)
    for name, y in LANES.items():
        c.segment((X0, y), (X1, y), color="muted", width=0.9)
        c.text((X0 - 0.2, y), "\\strut " + name, pos="left", size="footnotesize")

    def bar(y, x0, x1, fill):
        rect(c, x0, y - 0.16, x1, y + 0.16, fill=fill, width=0.8)

    def dot(y, x, label, dy, full=True, col="ink", pos="center", dx=0.0):
        c.circle((x, y), 0.15, color=col, fill=col if full else "white", width=1.3)
        c.text((x + dx, y + dy), "\\strut " + label, pos=pos, size="footnotesize")

    v, k, t, b = LANES.values()
    x21 = px(1900, 4, 21)
    c.path([(x21, v), (x21, k + 0.1)], color="ink", width=1.1, dash="dashed", arrow="->")
    c.text((x21 + 0.2, (v + k) / 2 + 0.2), "\\strut 21 April: reprint arrives", pos="right", size="footnotesize")
    bar(v, px(1900, 7, 1), px(1900, 8, 1), "light")
    dot(v, px(1900, 3, 14), "14 March", 0.52, full=False)
    dot(v, px(1900, 3, 26), "26 March", -0.55, full=False)
    dot(v, px(1900, 4, 25), "25 April", 0.52)
    bar(k, px(1900, 5, 1), px(1900, 6, 1), "muted")
    dot(k, px(1899, 12, 22), "22 Dec", 0.52, full=False)
    dot(k, px(1900, 1, 25), "25 Jan", 0.52)
    c.text((px(1900, 5, 16), k + 0.52), "\\strut on the rule", pos="center", size="footnotesize")
    bar(t, px(1900, 5, 1), px(1900, 7, 1), "muted")
    dot(b, px(1900, 5, 8), "8 May: talk in London", 0.52, col="accent")
