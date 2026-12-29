"""M2, Chapter 1, fig:m2-01-funnels. Breaking paths meet, building paths part."""

from _m2_01 import inch, lines
from bhb.figlib import figure, tint

FOOD = ["starch", "sugars", "fats", "proteins"]
OWN = ["glycogen", "fats", "cholesterol", "proteins", "nucleotides"]


@figure(
    "m2-01-funnels",
    size=(5.3, 3.0),
    alt=(
        "Left: starch, sugars, fats and proteins; four full arrows run together to a narrow box in the middle with the words"
        " pyruvate, acetyl-CoA, 2-oxoglutarate and a few more. Right: five dashed arrows run apart from the box to glycogen,"
        " fats, cholesterol, proteins and nucleotides. From the box a full arrow goes down to CO2 and H2O."
    ))
def funnels(c):
    inch(c)
    c.polygon([(-1.72, 1.12), (-0.62, 0.4), (-0.62, -0.4), (-1.72, -1.12)], fill=tint("ink", 0.93), color=None)
    c.polygon([(1.72, 1.12), (0.62, 0.4), (0.62, -0.4), (1.72, -1.12)], fill=tint("accent", 0.9), color=None)
    c.rounded_rect(-0.62, -0.42, 0.62, 0.42, 0.08, fill="white", color="ink", width=1.4)
    lines(c, (0, 0), "pyruvate|acetyl-CoA|2-oxoglutarate|a few more")
    for k, w in enumerate(FOOD):
        y = 0.9 - 0.6 * k
        c.text((-1.78, y), w, pos="left")
        c.arrow((-1.7, y), (-0.68, 0.3 * y), width=1.5)
    for k, w in enumerate(OWN):
        y = 1.0 - 0.5 * k
        c.text((1.78, y), w, pos="right")
        c.arrow((0.68, 0.3 * y), (1.7, y), width=1.5, color="accent", dash="densely dashed")
    c.arrow((0, -0.46), (0, -1.02), width=1.5)
    c.label((0, -1.05), r"\mathrm{CO_2}, \mathrm{H_2O}", pos="below")
    c.text((-1.75, 1.32), "breaking down")
    c.text((1.75, 1.32), "building up", color="accent")
