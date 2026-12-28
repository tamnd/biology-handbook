"""F12, Chapter 3, fig:f12-03-summary (summary.md). Four tools of a safe kitchen, and the nose that is no test."""

from _f12_03 import clock, fridge, head, nose, pot, put, say, tap, thermo, w, washing, waves
from bhb.figlib import figure

W, H = w(1), 3.10
PW = W / 4
Y = 0.62


@figure("f12-03-summary", size=(W, H), aspect="equal",
        alt="Four panels, each with a picture and a few words. Clock: a clock and a pot; into the cold within two hours. Cold: a refrigerator; it slows and does not kill. Heat: a pot "
            "with a thermometer; 70 degrees in the middle. Soap: two hands under a tap; soap for 20 seconds. Below them a nose and one line: a good smell is no proof.")
def summary(c):
    c.view(0, W, 0, H)
    names = ["Clock", "Cold", "Heat", "Soap"]
    words = [("into the cold", "within 2 hours"), ("it slows,", "it does not kill"), ("70 °C", "in the middle"), ("20 seconds,", "all places")]
    for i in range(4):
        x0, x1 = PW * i + 0.03, PW * (i + 1) - 0.03
        x = (x0 + x1) / 2
        c.rounded_rect(x0, Y, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, x, H - 0.18, names[i])
        c.path([(x0 + 0.12, Y + 0.54), (x1 - 0.12, Y + 0.54)], color="muted", width=0.6)
        say(c, x, Y + 0.38, words[i][0])
        say(c, x, Y + 0.17, words[i][1])
    y = Y + 0.70
    x = PW * 0.5
    clock(c, x, y + 1.0, 0.27, 2)
    pot(c, x, y, 0.62, 0.36)
    x = PW * 1.5
    fridge(c, x, y, 0.72, 1.26, 1.0, 3)
    x = PW * 2.5
    pot(c, x - 0.14, y, 0.62, 0.44, lid=False)
    waves(c, x - 0.14, y + 0.54, 0.36, 0.42, 3)
    thermo(c, x + 0.42, y, 0.92, 0.72)
    x = PW * 3.5
    tap(c, x - 0.06, y + 0.92, 0.46, water=0.86)
    washing(c, x - 0.05, y + 0.44, 0.68)
    c.rounded_rect(0.03, 0.02, W - 0.03, Y - 0.08, 0.08, color="muted", width=0.8, fill="white")
    nose(c, put(0.42, 0.28, 0.44), 0.8)
    head(c, W / 2 + 0.10, 0.28, "A good smell is no proof.")
