"""C1, Chapter 6, fig:carrier. One carrier protein (GLUT1) moving glucose into a cell in four steps: open out and bind, close around it, open in and let go, reset. It binds and turns rather than staying open, which is why its rate has a ceiling. The panels are numbered to match mech:carrier. A drawing of our own, not to scale."""


from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_06 import SOLUTE, membrane, protein, sugar


CODE = "C1"

PANELS = 4          # one step of the picture for each step of the mechanism


@figure("c1-06-carrier", size=(5.1, 2.1), alt="Four panels of one carrier protein in a lipid bilayer, numbered. Panel 1: open to the outside, a glucose hexagon entering and binding. Panel 2: closed around the glucose. Panel 3: open to the inside, glucose leaving into the cell. Panel 4: empty and open to the outside again. A downhill arrow runs across the panels and a curved arrow returns from panel 4 to panel 1.")
def carrier(c):
    inches(c, 5.1, 2.1)
    y, half = 1.2, 0.5
    xs = [0.56 + 1.29 * k for k in range(4)]
    words = (r"open out,\\glucose binds", r"closed around\\glucose", r"open in,\\glucose leaves", r"empty,\\turns back")
    for k, (x, mouth, name) in enumerate(zip(xs, ("out", "closed", "in", "out"), words)):
        membrane(c, [(x - half, x - 0.25), (x + 0.25, x + half)], y)
        protein(c, x, y, mouth)
        c.text((x - 0.5, y + 0.52), str(k + 1), pos="center", color="accent")
        lines(c, (x, 0.42), name)
    sugar(c, (xs[0], y + 0.07))
    c.arrow((xs[0], y + 0.6), (xs[0], y + 0.18), color=SOLUTE, width=1.2)
    for dx, dy in ((0.24, 0.58), (0.42, 0.46), (-0.22, 0.5)):
        sugar(c, (xs[0] + dx, y + dy), 0.055)
    sugar(c, (xs[1], y))
    sugar(c, (xs[2], y - 0.07))
    c.arrow((xs[2], y - 0.18), (xs[2], y - 0.58), color=SOLUTE, width=1.2)
    for a, b in zip(xs, xs[1:]):
        c.arrow((a + half + 0.05, y), (b - half - 0.05, y), color="muted", width=1.0)
    c.path([(xs[3], 0.2), (xs[3], 0.1), (xs[3] - 0.08, 0.02), (xs[0] + 0.08, 0.02), (xs[0], 0.1), (xs[0], 0.2)],
           color="muted", width=1.0, arrow="->")
    c.text((0, 1.92), "outside", pos="right", gap=0, color="muted")
    c.text((xs[1], 0.72), "inside", pos="center", color="muted")
