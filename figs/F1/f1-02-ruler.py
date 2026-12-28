"""F1, Chapter 2, fig:ruler. A bean pod on a ruler numbered in centimetres with a mark at every millimetre, read as
7.45 cm: the 7 and the 4 are read on marks, the 5 is judged by eye. The stretch from 7 to 8 cm is drawn again below,
about six times larger.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-ruler", size=(w(0.9), 2.4), aspect="equal",
        alt="A ruler numbered in centimetres from 0 to 10, with a mark at every millimetre, and a bean pod lying"
            " along it from zero. The end of the pod is labelled seven point four five centimetres. Below, the"
            " stretch from 7 to 8 centimetres is drawn again about six times larger. A dashed line at the end of"
            " the pod falls past the fourth millimetre mark after the 7, about halfway to the fifth. Notes beside"
            " it say that the 7 and the 4 are read, and that the 5 is judged by eye.")
def ruler(c):
    # the unit of the canvas is one inch; first the whole ruler, one centimetre every 0.43 inches
    cm, x0, top = 0.43, 0.14, 1.88
    c.rounded_rect(0, top - 0.4, x0 + 10 * cm + 0.14, top, 0.04, color="ink", width=1.0, fill="white")
    for i in range(101):
        long = 0.18 if i % 10 == 0 else 0.13 if i % 5 == 0 else 0.08
        c.segment((x0 + i * cm / 10, top), (x0 + i * cm / 10, top - long), color="ink", width=0.8 if i % 10 == 0 else 0.4)
    for i in range(11):
        c.text((x0 + i * cm, top - 0.28), str(i), pos="center", size="footnotesize", gap=0)
    end = x0 + 7.45 * cm
    c.spline([(x0, top + 0.17), (x0 + 0.3, top + 0.29), (x0 + 1.4, top + 0.33), (end - 0.5, top + 0.3), (end, top + 0.16),
              (end - 0.5, top + 0.06), (x0 + 1.4, top + 0.04), (x0 + 0.3, top + 0.07)],
             closed=True, color="ink", width=1.0, fill="light")
    for i in range(6):
        c.circle((x0 + 0.42 + 0.44 * i, top + 0.185), 0.075, color="muted", width=0.6)
    c.text((end + 0.08, top + 0.17), "\\strut $7.45$ cm", pos="right", size="footnotesize", color="accent", gap=0)
    # then the stretch from 7 to 8 cm, larger
    a, b, low = 0.75, 3.45, 0.62
    for x, xx in ((x0 + 7 * cm, a), (x0 + 8 * cm, b)):
        c.segment((x, top - 0.4), (xx, 1.12), color="muted", width=0.5)
    c.rounded_rect(a - 0.12, low - 0.57, b + 0.12, low, 0.04, color="ink", width=1.0, fill="white")
    for i in range(11):
        x = a + (b - a) * i / 10
        long = 0.27 if i % 10 == 0 else 0.21 if i == 5 else 0.14
        c.segment((x, low), (x, low - long), color="ink", width=1.0 if i % 10 == 0 else 0.7)
    for i, words in ((0, "7"), (10, "8")):
        c.text((a + (b - a) * i / 10, low - 0.4), words, pos="center", size="footnotesize", gap=0)
    e = a + (b - a) * 0.45
    c.polygon([(a - 0.12, low + 0.44), (a + 0.4, low + 0.4), (e - 0.3, low + 0.33), (e - 0.07, low + 0.25), (e, low + 0.18),
               (e - 0.07, low + 0.13), (e - 0.3, low + 0.07), (a + 0.4, low + 0.04), (a - 0.12, low + 0.03)],
              color="ink", width=1.0, fill="light")
    c.segment((e, low + 0.44), (e, low - 0.44), color="accent", width=0.9, dash="dashed")
    c.text((b + 0.2, low + 0.2), "\\strut 7, 4: read", pos="right", size="footnotesize", gap=0)
    c.text((b + 0.2, low + 0.0), "\\strut 5: judged by eye", pos="right", size="footnotesize", color="accent", gap=0)
