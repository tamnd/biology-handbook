"""B1, Chapter 5, fig:b1-05-energy-bars (section 4). The standard free energy of one mole of hydrogen with four takers, at 25 degrees and pH 7.

The free energies of formation (kJ/mol) are those of the table in OpenStax Chemistry 2e, Appendix G. Protons are at pH 7."""

from _b1_05 import GREY, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 2.25
# from the script that checked the numbers of the chapter
VALUES = [("oxygen", 237.1), ("nitrate", 225.1), ("sulfate", 37.8), ("carbon dioxide", 32.6)]


@figure("b1-05-energy-bars", size=(W, H), aspect="equal",
        alt="A bar chart with four horizontal bars. The axis is the free energy set free, in kilojoules for each mole of hydrogen, from 0 to 250. Oxygen: 237. Nitrate to nitrogen gas: "
            "225. Sulfate to sulfide: 38. Carbon dioxide to methane: 33.")
def bars(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 250), (0, 4), box=(1.16, 0.58, W - 0.30, H - 0.06))
    f.axes("", "", xticks=range(0, 251, 50), yticks=[], grid=False, over=(0.14, 0))
    for k, (name, v) in enumerate(VALUES):
        y = 3.5 - k
        c.polygon(f.pts([0, v, v, 0], [y - 0.32, y - 0.32, y + 0.32, y + 0.32]), fill=GREY, color="ink", width=0.8)
        say(c, 1.10, f(0, y)[1], name, pos="left")
        if v > 100:
            say(c, f(v, 0)[0] - 0.06, f(0, y)[1], f"{v:.0f}", pos="left", color="white")
        else:
            say(c, f(v, 0)[0] + 0.06, f(0, y)[1], f"{v:.0f}", pos="right")
    say(c, f(125, 0)[0], 0.16, "free energy set free (kJ for each mole of hydrogen)")
