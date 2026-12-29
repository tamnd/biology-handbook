"""A2, Chapter 12, fig:a2-12-co2-road. Four steps of carbon dioxide from a muscle through a red cell to the air."""

import numpy as np

from _a2_12 import AIR, MUSCLE, PLASMA, WALL, inch, number, oval, rect, say, w
from bhb.figlib import figure, tint

PANELS = 4
ALT = ("Four panels, each with a red blood cell in a capillary. In: carbon dioxide leaves a muscle cell and enters the red cell. "
       "Change: inside the cell carbon dioxide and water become hydrogen carbonate and a hydrogen ion, and haemoglobin holds the hydrogen ion. "
       "Swap: hydrogen carbonate leaves through a door in the membrane and chloride comes in. "
       "Out: beside an alveolus the arrows run the other way, and carbon dioxide leaves into the air.")
W, H = w(1), 2.78
WIDE, STEP = 1.25, 1.3467
CELL = tint("energy", 0.70)
CO2, HCO3, CL = r"$\mathrm{CO_2}$", r"$\mathrm{HCO_3^-}$", r"$\mathrm{Cl^-}$"
MID = 1.08


def go(c, *pts):
    c.path(list(pts), color="accent", width=1.8, arrow="->")


def door(c, x, y):
    """An opening in the skin of the cell with two posts."""
    rect(c, x - 0.14, y - 0.05, x + 0.14, y + 0.05, fill="white", color=None)
    for m in (-0.17, 0.17):
        rect(c, x + m - 0.03, y - 0.07, x + m + 0.03, y + 0.07, fill=tint("protein", 0.3), width=0.7)


@figure("a2-12-co2-road", size=(W, H), alt=ALT)
def co2_road(c):
    inch(c, W, H)
    for k, (title, over, tone) in enumerate((("In", "muscle", MUSCLE), ("Change", "muscle", MUSCLE), ("Swap", "muscle", MUSCLE), ("Out", "air", AIR))):
        x0 = k * STEP
        x = x0 + WIDE / 2
        rect(c, x0, 0.02, x0 + WIDE, 2.36, fill=PLASMA, color=None)
        rect(c, x0, 1.92, x0 + WIDE, 2.36, fill=tone, color=None)
        rect(c, x0, 1.86, x0 + WIDE, 1.92, fill=WALL, width=0.6)
        c.polygon(oval(x, MID - 0.08, 0.565, 0.60), fill=CELL, color="energy", width=1.4)
        rect(c, x0, 0.02, x0 + WIDE, 2.36, fill=None, width=0.8)
        number(c, x0 + 0.14, 2.60, k + 1)
        c.text((x0 + 0.29, 2.60), r"\strut\textbf{" + title + "}", pos="right", gap=0)
        say(c, x0 + 0.05, 2.25, over, pos="right", gap=0)
        if k == 0:
            say(c, x + 0.10, 2.05, CO2)
            go(c, (x + 0.10, 1.95), (x + 0.10, 1.17))
            say(c, x, 0.99, CO2)
        elif k == 1:
            say(c, x, 1.33, CO2 + r"$\;+\;\mathrm{H_2O}$")
            go(c, (x, 1.21), (x, 0.96))
            say(c, x - 0.22, 0.83, HCO3)
            c.polygon(oval(x + 0.27, 0.80, 0.19, 0.24), fill=tint("energy", 0.42), color="energy", width=0.8)
            say(c, x + 0.27, 0.89, r"$\mathrm{H^+}$")
            say(c, x + 0.27, 0.70, "Hb", color="ink")
        elif k == 2:
            y = MID + 0.52
            door(c, x, y)
            say(c, x - 0.28, 1.18, HCO3)
            say(c, x + 0.36, 1.75, CL)
            go(c, (x - 0.16, 1.30), (x - 0.055, y), (x - 0.13, 1.80))
            go(c, (x + 0.20, 1.70), (x + 0.055, y), (x + 0.14, 1.26))
        else:
            y = MID + 0.10
            say(c, x + 0.26, 2.08, CO2)
            go(c, (x + 0.20, 1.24), (x + 0.20, 1.97))
            say(c, x + 0.18, 1.12, CO2)
            say(c, x - 0.02, 0.68, HCO3)
            go(c, (x + 0.02, 0.80), (x + 0.12, 1.01))
