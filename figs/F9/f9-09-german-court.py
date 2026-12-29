"""F9, Chapter 9: the way of a file under the German law of 14 July 1933 [@erblaw1933; @bundestag2006]."""

from _f9_09 import CODE, arrow, box, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f9-09-german-court", size=(w(1), 3.1), aspect="equal",
        alt="A path from left to right. First box: doctors report a person. Second box: a state doctor or the head of "
            "an institution applies to the court. Third box, larger: the court, behind closed doors, with three "
            "seats: a judge, a state doctor and a second doctor. Last box: the operation, also against the will of the "
            "person, by force. Below, a dashed box: the person and the family may write a letter; a dashed arrow leads "
            "to the court.")
def court(c):
    box(c, 0, 3.0, 2.2, 4.4, ("doctors", "report", "a person"))
    box(c, 2.85, 2.8, 5.05, 4.6, ("a state doctor", "or the head of", "an institution", "applies"))
    c.rounded_rect(5.7, 2.1, 8.1, 5.6, 0.1, color="ink", fill="white", width=1.2)
    words(c, 6.9, 5.12, ("the court,", "doors closed"))
    for k, seat in enumerate(("a judge", "a state doctor", "a second doctor")):
        y = 4.05 - 0.7 * k
        c.rounded_rect(5.82, y - 0.25, 7.98, y + 0.25, 0.06, color="muted", fill="white", width=0.8)
        c.text((6.9, y), "\\strut " + seat, pos="center", size="footnotesize", math=False)
    box(c, 8.75, 2.8, 10.95, 4.6, ("the operation,", "also against", "the will,", "by force"), color="accent")
    for a, b in ((2.25, 2.8), (5.1, 5.65), (8.15, 8.7)):
        arrow(c, (a, 3.7), (b, 3.7), color="ink")
    c.path([(0.9, 0), (6.0, 0), (6.0, 1.1), (0.9, 1.1)], color="muted", width=1.0, dash="dashed", closed=True)
    words(c, 3.45, 0.55, ("the person and the family may write", "a letter, but they have no vote"), color="mutedtext")
    c.path([(6.06, 0.55), (6.9, 0.55)], color="muted", width=1.0, dash="dashed")
    arrow(c, (6.9, 0.55), (6.9, 2.03), color="muted", dash="dashed")
