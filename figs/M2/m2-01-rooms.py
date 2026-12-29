"""M2, Chapter 1, fig:m2-01-rooms. The rooms of a cell as a floor plan."""

from _m2_01 import inch, lines
from _m2_map import coin
from bhb.figlib import figure, tint


@figure(
    "m2-01-rooms",
    size=(5.35, 3.2),
    alt=(
        "A cell drawn as a floor plan. The large room is the cytosol, with the words sugar to pyruvate and fat is built. A room"
        " with two walls inside it is the matrix of the mitochondrion, with the words pyruvate and fatty acids to acetyl-CoA, and"
        " citric acid cycle. Arrows lead pyruvate and fatty acids in, and ATP out. At the left a room with a dashed wall is the"
        " chloroplast, only in green cells, with the words sugar from carbon dioxide; a dashed arrow leads sugar out."
    ))
def rooms(c):
    inch(c)
    c.rounded_rect(0, 0, 5.2, 3.0, 0.3, fill="#FBFAF6", color="membrane", width=2.4)
    c.text((2.45, 2.75), r"\textbf{cytosol}")
    c.rounded_rect(0.22, 0.75, 1.62, 2.4, 0.2, fill=tint("plastid", 0.85), color="plastid", width=1.6, dash="densely dashed")
    lines(c, (0.92, 2.05), r"\textbf{chloroplast}|only in|green cells")
    lines(c, (0.92, 1.2), "sugar from|carbon dioxide")
    c.arrow((1.68, 1.35), (2.05, 1.62), width=1.4, dash="densely dashed")
    c.text((2.14, 1.75), "sugar")
    c.arrow((2.14, 1.62), (2.14, 1.1), width=1.4)
    c.text((2.14, 0.97), "pyruvate")
    lines(c, (0.95, 0.38), "fat is built here")
    c.rounded_rect(3.0, 0.3, 5.0, 2.45, 0.3, fill="white", color="membrane", width=1.4)
    c.rounded_rect(3.1, 0.4, 4.9, 2.35, 0.24, fill=tint("membrane", 0.88), color="membrane", width=1.4)
    lines(c, (4.05, 2.08), r"\textbf{matrix} of the|mitochondrion")
    lines(c, (4.05, 1.35), "to acetyl-CoA")
    c.arrow((4.05, 1.23), (4.05, 0.95), width=1.4)
    lines(c, (4.05, 0.72), "citric acid|cycle")
    c.arrow((2.5, 0.99), (3.42, 1.24), width=1.4)
    c.text((2.32, 2.2), "fatty acids")
    c.arrow((2.72, 2.12), (3.3, 1.5), width=1.4)
    c.arrow((3.3, 0.6), (2.75, 0.38), width=1.4, color="energy")
    coin(c, (2.62, 0.35), word="left")
