"""F9, Chapter 14, fig:f9-14-years-between. Years between an event and its nearest source, nine stories of the volume."""

from _f9_14 import CODE, rect, scale, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [("Darwin's note", 0, ""), ("Carrie Buck", 0, ""), ("Merian", 5, "about "), ("the photograph", 1967 - 1952, ""), ("the train", 28, ""),
        ("Anarcha", 35, "about "), ("Loewi's dream", 40, "about "), ("agar", 1939 - 1881, ""), ("Tuệ Tĩnh", 1717 - 1385, "")]
assert [r[1] for r in ROWS] == [0, 0, 5, 15, 28, 35, 40, 58, 332]
at = scale(4.3, 13.0, 0, 60)


@figure("f9-14-years-between", size=(w(1), 3.5), aspect="equal",
        alt="Bars on a scale from 0 to 60 years. Darwin's note 0, the judgement on Carrie Buck 0, Merian about 5, "
            "the photograph 15, the train 28, Anarcha about 35, Loewi's dream about 40, agar 58. The last bar, "
            "Tuệ Tĩnh, is cut by a break and marked 332.")
def years_between(c):
    c.view(0, 15.87, 0, 10.5)
    for v in range(0, 61, 10):
        c.segment((at(v), 1.3), (at(v), 1.12), color="ink", width=1.0)
        words(c, at(v), 0.9, [str(v)])
    c.segment((at(0), 1.3), (at(60), 1.3), color="ink", width=1.0)
    c.segment((at(0), 1.3), (at(0), 10.3), color="ink", width=1.0)
    words(c, at(30), 0.3, ["years"], color="ink")
    for k, (name, years, about) in enumerate(ROWS):
        y = 9.8 - 0.99 * k
        words(c, 2.15, y, [name], color="ink")
        far = years > 60
        end = at(min(years, 60)) + (0.9 if far else 0)
        if years == 0:
            c.circle((at(0), y), 0.16, color="ink", width=0.8, fill="ink")
        else:
            rect(c, at(0), y - 0.27, end, y + 0.27, fill="accent" if far else tint("muted", 0.35), color="accent" if far else "ink", width=0.8)
        if far:
            m = at(57)
            c.polygon([(m - 0.12, y - 0.36), (m + 0.14, y - 0.36), (m + 0.34, y + 0.36), (m + 0.08, y + 0.36)], fill="white", color="white", width=0.4)
            for s in (-0.12, 0.14):
                c.segment((m + s, y - 0.4), (m + s + 0.2, y + 0.4), color="ink", width=1.1)
        words(c, end + (1.0 if about else 0.5), y, [about + str(years)], color="ink")
