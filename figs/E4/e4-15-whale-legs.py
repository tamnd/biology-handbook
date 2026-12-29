"""E4, Chapter 15, fig:e4-15-whale-legs (03-whales-that-walked.md). Five early whales as skeletons, drawn to one length, with the
hind leg in the accent. Redrawn in outline after the figures and the lengths in Gingerich (2012) and in Thewissen, Hussain and Arif
(1994); simplified, with fewer vertebrae than the animals had. The dashed bodies and the posture of Pakicetus are restored."""

from _e4_15 import bar, lead, say, whale, w
from bhb.figlib import figure

W, H = w(1), 3.6
LONG, X0 = 2.66, 1.38
ROWS = [                       # name, age, length in m, words of the length, the bar in m, y of the drawing, y of the name
    ("Pakicetus", "48", 1.4, "1.4 m long", 0.5, 2.63, 3.36),
    ("Ambulocetus", "48 to 47", 3.0, "about 3 m", 1, 2.03, 2.62),
    ("Maiacetus", "47", 2.6, "2.6 m", 1, 1.36, 1.93),
    ("Dorudon", "37", 4.9, "4.9 m", 1, 0.79, 1.36),
    ("Basilosaurus", "37", 15.0, "15 m", 5, 0.12, 0.62),
]


@figure("e4-15-whale-legs", size=(W, H), aspect="equal",
        alt="Five skeletons of early whales under each other, drawn to one length, with the hind leg in one strong colour. Pakicetus: a slim animal with four long legs. Ambulocetus: a long snout"
            " and very large hind feet. Maiacetus: shorter legs with large feet, a long tail. Dorudon: front flippers, a tiny hind leg, a tail fluke. Basilosaurus: as thin as an eel, with a tiny"
            " hind leg and a fluke. Each has its age, its length and its own scale bar. The body outline is pale and dashed.")
def whale_legs(c):
    c.view(0, W, 0, H)
    for name, age, metres, words, step, y, top in ROWS:
        whale(c, name, X0, y, LONG)
        say(c, 0.02, top, [f"\\textit{{{name}}}"], pos="right")
        say(c, 0.02, top - 0.165, [f"{age} million years ago", words], pos="right", color="mutedtext")
        bar(c, 4.2, y + 0.115 * LONG if name != "Basilosaurus" else y + 0.17, step / metres * LONG, f"{step:g} m")
    say(c, 2.62, 0.62, "hind leg")
    lead(c, (2.42, 0.70), (2.36, 0.84))
