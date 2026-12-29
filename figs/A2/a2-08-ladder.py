"""A2, Chapter 8, fig:a2-08-ladder (section 6). Substances of the blood on a scale of powers of ten."""

from _a2_08 import FAINT, glucose, insulin, log10, say, w
from bhb.figlib import figure

W, H = w(1), 2.05
X0, X1 = 0.35, W - 0.40
LOW, HIGH = -11, -2
ROWS = [(50e-12, "insulin, fasting", "50 pmol/L", 2), (270e-12, "adrenaline, at rest", "0.27 nmol/L", 1), (55e-9, "cortisol, at night", "55 nmol/L", 2), (430e-9, "cortisol, morning", "430 nmol/L", 1), (4.8e-3, "glucose", "4.8 mmol/L", 1)]
NAMES = {-11: "10 pmol/L", -9: "1 nmol/L", -6: r"1 \textmu mol/L", -3: "1 mmol/L"}


def at(v):
    return X0 + (log10(v) - LOW) * (X1 - X0) / (HIGH - LOW)


@figure("a2-08-ladder", size=(W, H), aspect="equal",
        alt="A horizontal scale of concentration in steps of ten, from 10 picomoles per litre on the left to 10 millimoles per litre on the right. Marks from left "
            "to right: insulin before breakfast at 50 picomoles, adrenaline at rest at 0.27 nanomoles, cortisol at night at 55 nanomoles, cortisol in the morning "
            "at 430 nanomoles, glucose at 4.8 millimoles. A line below runs from insulin to glucose with the words 100 million times.")
def ladder(c):
    c.view(0, W, 0, H)
    y = 0.80
    for k in range(LOW, HIGH):
        a, b = X0 + (k - LOW) * (X1 - X0) / (HIGH - LOW), X0 + (k + 1 - LOW) * (X1 - X0) / (HIGH - LOW)
        c.polygon([(a, y - 0.05), (b, y - 0.05), (b, y + 0.05), (a, y + 0.05)], fill=FAINT if (k - LOW) % 2 else "white", color="ink", width=0.6)
    for k, name in NAMES.items():
        x = X0 + (k - LOW) * (X1 - X0) / (HIGH - LOW)
        say(c, x, y - 0.17, name)
    for v, name, much, row in ROWS:
        x = at(v)
        top = y + (0.34 if row == 1 else 0.80)
        c.segment((x, y + 0.05), (x, top - 0.02), color="ink", width=0.7)
        pos, dx = ("left", 0.10) if name == "glucose" else ("right", -0.06)
        say(c, x + (0.34 if name == "glucose" else dx), top + 0.24, name, pos=pos)
        say(c, x + (0.34 if name == "glucose" else dx), top + 0.08, much, pos=pos)
        if name == "glucose":
            glucose(c, x, y, 0.06)
        elif name.startswith("insulin"):
            insulin(c, x, y, 0.055)
        else:
            c.circle((x, y), 0.05, fill="ink", color=None, n=20)
    a, b = at(ROWS[0][0]), at(ROWS[-1][0])
    c.path([(a, 0.32), (b, 0.32)], color="accent", width=1.4, arrow="<->")
    say(c, (a + b) / 2, 0.16, "100 million times", color="accent")
