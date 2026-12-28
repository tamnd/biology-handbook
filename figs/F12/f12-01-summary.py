"""F12, Chapter 1, fig:f12-01-summary (summary.md). Four foods, who does the work, and what holds or guards the food."""

from _f12_01 import CLEAR, FAINT, GREY, OLIVE, bowl, chain, fish, head, jar, leaves, rod, say, slice_, under, view, w, yeast
from bhb.figlib import figure

W, H = w(1), 2.95
PW = W / 4


@figure("f12-01-summary", size=(W, H), aspect="equal",
        alt="Four panels, each with a food and its worker. Bread: a cut loaf and a budding yeast cell; gas. Yoghurt: a bowl and a chain of bacteria; acid. Pickles: a jar and "
            "rods; salt, acid, no air. Fish sauce: a bottle and a fish; enzymes and salt.")
def summary(c):
    c.view(0, W, 0, H)
    names = ["Bread", "Yoghurt", "Pickles", "Fish sauce"]
    who = ["yeast", "bacteria", "bacteria", "enzymes of the fish"]
    what = [("gas in a net", "of gluten"), ("acid makes", "a net of casein"), ("salt, acid", "and no air"), ("much salt,", "many months")]
    for i in range(4):
        x0, x1 = PW * i + 0.03, PW * (i + 1) - 0.03
        x = (x0 + x1) / 2
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, x, H - 0.18, names[i])
        view(c, x, 1.27, 0.32, fill=CLEAR)
        say(c, x, 0.76, who[i])
        c.path([(x0 + 0.12, 0.61), (x1 - 0.12, 0.61)], color="muted", width=0.6)
        say(c, x, 0.44, what[i][0])
        say(c, x, 0.24, what[i][1])
    y = 1.80
    x = PW * 0.5
    slice_(c, x, y, 0.78, 0.68)
    yeast(c, x - 0.04, 1.23, 0.15, angle=50)
    x = PW * 1.5
    c.polygon(under(x, y + 0.42, 0.78, 0.36), fill=FAINT, color=None)
    c.path([(x - 0.39, y + 0.42), (x + 0.39, y + 0.42)], width=0.9)
    bowl(c, x, y + 0.50, 0.88, 0.46)
    chain(c, x, 1.27, 5, 0.045, 25, bow=0.6)
    x = PW * 2.5
    jar(c, x, y, 0.60, 0.74, 0.78, FAINT)
    leaves(c, x, y, 0.60, 0.74, OLIVE, 0.9)
    for u, v, a in ((-0.12, 0.12, 20), (0.12, 0.10, -50), (-0.13, -0.08, 70), (0.08, -0.13, 10), (0.0, 0.01, 110)):
        rod(c, x + u, 1.27 + v, 0.15, a)
    x = PW * 3.5
    p = [(x - 0.06, y + 0.74), (x - 0.06, y + 0.56), (x - 0.17, y + 0.42), (x - 0.17, y), (x + 0.17, y), (x + 0.17, y + 0.42), (x + 0.06, y + 0.56), (x + 0.06, y + 0.74)]
    c.polygon([(x - 0.17, y + 0.36), (x - 0.17, y), (x + 0.17, y), (x + 0.17, y + 0.36)], fill=OLIVE, color=None)
    c.path(p, width=1.3)
    c.path([(x - 0.08, y + 0.75), (x + 0.08, y + 0.75)], color=GREY, width=3.0)
    fish(c, x, 1.27, 0.50)
