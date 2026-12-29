"""F11, Chapter 4, fig:who-says-yes. Who answers when somebody is asked to take part in a study."""

from _f11_04 import CODE, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

BOXES = [(0.02, 1.2, "", ("Ask the person.", "Their answer", "counts.")),
         (1.38, 2.55, "a child", ("a parent permits,", "the child agrees")),
         (2.67, 4.0, "cannot decide now", ("a representative", "says yes, the", "person shows", "what they want")),
         (4.12, 5.27, "an emergency", ("rules fixed", "beforehand, the", "person is asked", "soon after"))]


@figure("f11-04-who-says-yes", size=(w(1), 3.2), aspect="equal",
        alt="A path of decisions. At the top a question in a box: can this person decide about this, now? An "
            "arrow with the word yes leads to a box on the left: ask the person, their answer counts. An arrow "
            "with the word no leads to three boxes beside each other. A child: a parent permits, the child "
            "agrees. An adult who cannot decide now: a representative says yes, the person shows what they want. "
            "An emergency: rules fixed beforehand, the person is asked as soon as possible. From all boxes arrows"
            " lead to a last box: a no stops it, and whoever can decide again is asked again.")
def who(c):
    c.rounded_rect(1.05, 2.72, 4.25, 3.1, 0.12, color="ink", width=1.3, fill=tint("series5", 0.8))
    mid(c, 2.65, 2.91, "Can this person decide about this, now?")
    y0, y1 = 0.78, 2.0
    for k, (x0, x1, name, text) in enumerate(BOXES):
        box(c, x0, y0, x1, y1, fill=tint("series1", 0.6) if k == 0 else tint("series1", 0.88), width=1.0)
        m = (x0 + x1) / 2
        if name:
            mid(c, m, y1 - 0.14, name)
            c.segment((x0 + 0.08, y1 - 0.27), (x1 - 0.08, y1 - 0.27), color="ink", width=0.7)
            mid(c, m, y0 + 0.48, text)
        else:
            mid(c, m, (y0 + y1) / 2, text)
        c.segment((m, y0), (m, 0.5), color="ink", width=1.1, arrow="->")
    c.path([(1.05, 2.91), (0.61, 2.91), (0.61, 2.04)], color="ink", width=1.3, arrow="->")
    mid(c, 0.42, 2.5, "yes")
    c.segment((3.33, 2.72), (3.33, 2.04), color="ink", width=1.3, arrow="->")
    c.segment((1.965, 2.35), (4.695, 2.35), color="ink", width=1.3)
    for x in (1.965, 4.695):
        c.segment((x, 2.35), (x, 2.04), color="ink", width=1.3, arrow="->")
    words(c, 3.38, 2.54, "no")
    c.rounded_rect(0.02, 0.08, 5.27, 0.46, 0.1, color="ink", width=1.3, fill="white")
    mid(c, 2.65, 0.27, "A no stops it. Whoever can decide again is asked again.")
