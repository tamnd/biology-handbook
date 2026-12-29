"""A2, Chapter 16, fig:a2-16-two-days-without-food (section 4). Glucose, insulin and ketone bodies of nine women and nine men, 4, 24 and 48 hours after the last meal (Browning and others 2012)."""

from _a2_16 import GREY, Plot, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
T = (4, 24, 48)
SETS = [("glucose", "mg/dL", (0, 100), (0, 50, 100), (90, 87, 79), (88, 90, 73)),
        ("insulin", "µU/mL", (0, 18), (0, 6, 12, 18), (16, 5, 3), (10, 2, 1)),
        ("ketone bodies", "mmol/L", (0, 2), (0, 1, 2), (0.05, 0.33, 1.22), (0.09, 0.41, 1.94))]


@figure("a2-16-two-days-without-food", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three small plots side by side, each with 4, 24 and 48 hours after the last meal along the bottom, a grey line for nine women and a red line for nine men. "
            "Glucose in milligrams per decilitre: women 90, 87, 79 and men 88, 90, 73, almost flat for a day. Insulin in microunits per millilitre: women 16, 5, 3 and "
            "men 10, 2, 1, a steep fall in the first day. Ketone bodies in millimoles per litre: women 0.05, 0.33, 1.22 and men 0.09, 0.41, 1.94, with most of the "
            "rise in the second day.")
def days(*cs):
    for c, (name, unit, ys, yt, women, men) in zip(cs, SETS):
        c.view(0, 1.65, 0, 2.35)
        q = Plot(c, (0.36, 0.52, 1.60, 1.98), (0, 52), ys)
        q.frame(xt=T, yt=yt, xname="hours", yname=unit, xdown=0.36)
        for vals, color in ((women, GREY), (men, "accent")):
            p = [q.at(t, v) for t, v in zip(T, vals)]
            c.path(p, color=color, width=1.8)
            for i in p:
                c.circle(i, 0.045, fill=color, color="ink", width=0.5)
        c.caption = name
        c.q = q
    a, b, d = cs
    P = b.q.at
    say(b, *P(20, 12.6), "women", pos="right")
    b.path([P(19.5, 12.4), P(11.5, 12.0)], width=0.6)
    say(b, *P(24, 8.6), "men", color="accent", pos="right")
    b.path([P(23.5, 8.4), P(9.5, 7.6)], color="accent", width=0.6)
