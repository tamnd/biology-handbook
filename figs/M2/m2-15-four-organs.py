"""M2, Chapter 15, fig:m2-15-four-organs. One map, four organs."""

from _m2_15 import brain, card, fat_cells, inch, lines, liver, muscle
from _m2_map import metabolic_map
from bhb.figlib import figure

ORGANS = [
    ("liver", liver, ["glycogen", "gluconeogenesis", "ketone", "amino-breaking", "urea"], "gives glucose,|ketone bodies"),
    ("muscle", muscle, ["glycogen", "glycolysis", "fat-burning", "pyruvate-to-acetyl", "cycle", "chain"], "burns sugar|and fat"),
    ("fat tissue", fat_cells, ["fat-burning", "fat-building", "glycerol"], "stores fat|and sends it"),
    ("brain", brain, ["glycolysis", "pyruvate-to-acetyl", "cycle", "chain"], "burns glucose"),
]


@figure(
    "m2-15-four-organs",
    size=(5.3, 3.55),
    alt=(
        "The small map of metabolism, four times in grey, each with other parts in colour. Liver: glycogen, the building of"
        " glucose, ketone bodies, the breaking of amino acids and urea. Muscle: glycogen, the breaking of glucose, the burning"
        " of fat, the ring and the respiratory chain. Fat tissue: fat with fatty acids and glycerol. Brain: the breaking of"
        " glucose, the ring and the respiratory chain."
    ))
def organs(c):
    inch(c)
    for k, (name, icon, lit, say) in enumerate(ORGANS):
        x, y = 2.68 * (k % 2), -1.8 * (k // 2)
        card(c, x - 0.02, y, x + 2.58, y + 1.68)
        icon(c, (x + 0.42, y + 1.28), 0.75)
        c.text((x + 0.42, y + 0.86), name)
        lines(c, (x + 0.42, y + 0.4), say)
        metabolic_map(c, lit=lit, at=(x + 0.93, y + 0.3), width=1.6)
