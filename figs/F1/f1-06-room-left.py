"""F1, Chapter 6, fig:room-left. A square of cytoplasm, about a quarter full of macromolecules. Around one molecule a

dashed shell marks the excluded volume, the room closed to any new molecule because this one's bulk is there.
"""

from _f1_06 import CODE, blob, crowd, w  # noqa: F401
from bhb.figlib import figure

R = 0.62


@figure("f1-06-room-left", size=(w(0.8), 2.8), aspect="equal",
        alt="A square drawn as a patch of cytoplasm, filled about a quarter full with rounded protein shapes and thin"
            " channels of water between them. Around one protein near the middle a dashed ring is drawn, larger than"
            " the protein, marking the excluded volume, the room closed to any new molecule because this protein is"
            " already there. A label reads about a quarter of the volume is full, and another points to the dashed"
            " ring and reads excluded volume.")
def room_left(c):
    c.rounded_rect(0.4, 0.4, 9.6, 9.6, 0.4, color="ink", width=1.2, fill="white")
    crowd(c, 1.0, 1.0, 9.0, 9.0, step=1.7, r=R, seed=3.0, skip=(5.0, 5.0, 2.2))
    # one highlighted molecule with its excluded shell
    blob(c, 5.0, 5.0, R, seed=9.0, fill="white", width=1.4)
    c.circle((5.0, 5.0), 2.0 * R, color="ink", width=0.8, dash="dashed")
    c.text((7.8, 6.2), "excluded volume", pos="right", size="footnotesize")
    c.segment((5.0 + 2.0 * R, 5.0 + 0.4), (7.7, 6.2), color="muted", width=0.6)
    c.text((5.0, 0.0), "about a quarter full", pos="below", size="footnotesize")
