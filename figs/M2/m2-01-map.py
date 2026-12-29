"""M2, Chapter 1, fig:m2-01-map. The map of the volume: every chapter lights one part of it."""

from _m2_map import inch, metabolic_map
from bhb.figlib import FULL, figure


@figure(
    "m2-01-map",
    size=(FULL, 3.6),
    alt=(
        "A map with glucose at the top. A line of arrows goes down through glucose 6-phosphate, triose phosphates and pyruvate"
        " to acetyl-CoA, then into a ring, the citric acid cycle, and to a bar at the foot, the respiratory chain, where O2"
        " enters and H2O leaves. Fat, fatty acids, ketone bodies and cholesterol stand on the right and meet the line at"
        " acetyl-CoA. Protein, amino acids, urea and nucleotides stand on the left. Dashed arrows lead back up from small"
        " molecules to large ones. The Calvin cycle is a dashed ring at the upper right, with CO2 going in."
    ))
def draw(c):
    inch(c)
    metabolic_map(c)
