"""F11, Chapter 7, fig:donors-by-country. Donors after death for each million people in 2024 [@godt2025; @vnexpress2026],
with the kind of law [@shepherd2014; @molinaperez2022]."""

from _f11_07 import CODE, box, tint, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [("Spain", 53.9, 1), ("United States", 49.7, 0), ("Portugal", 36.6, 1), ("Belgium", 32.5, 1), ("Italy", 30.6, 1),
        ("France", 28.6, 1), ("Sweden", 22.7, 1), ("United Kingdom", 20.4, 1), ("Australia", 19.7, 0),
        ("Argentina", 17.4, 1), ("New Zealand", 13.2, 0), ("Germany", 11.4, 0), ("Bulgaria", 2.4, 1), ("Japan", 1.1, 0),
        ("Viet Nam", 0.4, 0)]
X0, UNIT, STEP, TOP = 1.25, 3.55 / 55, 0.205, 3.03
FILL = tint("series1", 0.45)


@figure("f11-07-donors-by-country", size=(w(1), 3.5), aspect="equal",
        alt="Fifteen bars in order of length show donors after death for each million people in 2024. Opt-out bars are "
            "filled and opt-in bars are open. Spain 53.9, opt out. United States 49.7, opt in. Portugal 36.6, Belgium "
            "32.5, Italy 30.6, France 28.6, Sweden 22.7 and United Kingdom 20.4, all opt out. Australia 19.7, opt in. "
            "Argentina 17.4, opt out. New Zealand 13.2 and Germany 11.4, opt in. Bulgaria 2.4, opt out. Japan 1.1 and "
            "Viet Nam 0.4, opt in.")
def donors_by_country(c):
    words(c, 0.05, 3.33, "donors after death for each million people, 2024")
    for k, (name, value, out) in enumerate(ROWS):
        y = TOP - STEP * k
        words(c, X0 - 0.05, y, name, pos="left")
        box(c, X0, y - 0.07, X0 + value * UNIT, y + 0.07, fill=FILL if out else "white")
        words(c, X0 + value * UNIT + 0.04, y, f"{value}")
    c.segment((X0, TOP + 0.13), (X0, TOP - 14 * STEP - 0.13), color="ink", width=1.2)
    for y, name, fill in ((1.0, "opt out", FILL), (0.75, "opt in", "white")):
        box(c, 3.5, y - 0.07, 3.8, y + 0.07, fill=fill)
        words(c, 3.86, y, name)
