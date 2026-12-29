"""F11, Chapter 15, fig:which-door. From a worry to a door: a path that many institutions draw in much the same way."""

from _f11_15 import CODE, SAND, box, door, mid, w  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure

DOORS = [("supervisor", ("a mistake in", "the daily work")), ("committee", ("people or animals", "in a study")),
         ("integrity office", ("false results,", "hidden money")), ("authority", ("a breach of law,", "or no answer inside"))]
L, R = 1.62, 4.35                       # the middle of the left and of the right column


def question(c, x, y, line, half=1.42, h=0.17):
    c.path([(x - half, y), (x - half + 0.16, y + h), (x + half - 0.16, y + h), (x + half, y), (x + half - 0.16, y - h),
            (x - half + 0.16, y - h)], closed=True, color="ink", width=1.1, fill=SAND)
    mid(c, x, y, line)


@figure("f11-15-which-door", size=(w(1), 3.58), aspect="equal",
        alt="A flow chart. Is somebody in danger now? Yes: stop, call for help, tell the person in "
            "charge. No: write the note, saw, did not see, what else could explain it. Ask one colleague "
            "whom you trust. Is there a harmless explanation? Yes: good, keep the note, help to mend the "
            "slip. No: four doors: supervisor, committee, integrity office, authority. The names of "
            "patients stay out.")
def which_door(c):
    question(c, L, 3.38, "is somebody in danger now?")
    c.segment((L + 1.42, 3.38), (R - 0.89, 3.38), color="ink", width=1.1, arrow="->")
    mid(c, L + 1.6, 3.5, "yes")
    box(c, R - 0.89, 3.18, R + 0.89, 3.57, fill=hx("F3D9CF"))
    mid(c, R, 3.375, ("stop, call for help, tell", "the person in charge"))
    c.segment((L, 3.21), (L, 2.94), color="ink", width=1.1, arrow="->")
    mid(c, L + 0.28, 3.08, "no")
    box(c, L - 1.42, 2.53, L + 1.42, 2.94, fill="white")
    mid(c, L, 2.735, ("write the note: saw, did not see,", "what else could explain it"))
    c.segment((L, 2.53), (L, 2.36), color="ink", width=1.1, arrow="->")
    box(c, L - 1.42, 2.1, L + 1.42, 2.36, fill="white")
    mid(c, L, 2.23, "ask one colleague whom you trust")
    c.segment((L, 2.1), (L, 1.94), color="ink", width=1.1, arrow="->")
    question(c, L, 1.77, "a harmless explanation?")
    c.segment((L + 1.42, 1.77), (R - 0.89, 1.77), color="ink", width=1.1, arrow="->")
    mid(c, L + 1.6, 1.89, "yes")
    box(c, R - 0.89, 1.57, R + 0.89, 1.97, fill="white")
    mid(c, R, 1.77, ("good: keep the note,", "help to mend the slip"))
    xs = [0.68 + 1.31 * k for k in range(4)]
    c.segment((L, 1.6), (L, 1.39), color="ink", width=1.1)
    mid(c, L + 0.28, 1.5, "no")
    c.segment((xs[0], 1.39), (xs[3], 1.39), color="ink", width=1.1)
    for x, (name, what) in zip(xs, DOORS):
        c.segment((x, 1.39), (x, 1.25), color="ink", width=1.1, arrow="->")
        door(c, x, 0.83, 0.4)
        mid(c, x, 0.72, name)
        mid(c, x, 0.44, what, color="muted")
    box(c, 0.02, 0.0, 5.26, 0.24, fill=hx("EEF1F4"), color="muted", width=0.6)
    mid(c, 2.64, 0.12, "the names of patients stay out")
