"""F5, Chapter 10, fig:f5-10-outbreak-strip (03-the-top-of-the-wave.md). The outbreak in the school of 1,000 people in four
steps: boxes filled to the height of their number, arrows as wide as their flow."""

from _f5_10 import CODE, ILL, OVER, SUS, school, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:f5-10-rise-and-fall
DAYS = (5, 17.5, 25, 60)
XS = (0.33, 1.27, 2.21)
Y0, HIGH, WIDE = 0.27, 0.8, 0.46
SCALE = 0.22 / 39.6   # inches of width for each person per day


def broad(c, x0, x1, y, flow):
    """An arrow as wide as its flow, with a head; a thin line when the flow is near zero."""
    t = SCALE * flow
    if t < 0.01:
        c.arrow((x0, y), (x1, y), width=0.6, color="mutedtext")
        return
    k = max(0.08, t * 0.72)
    tip = 0.13
    c.polygon([(x0, y - t / 2), (x1 - tip, y - t / 2), (x1 - tip, y - k), (x1, y), (x1 - tip, y + k), (x1 - tip, y + t / 2), (x0, y + t / 2)],
              fill="ink", color=None)


@figure("f5-10-outbreak-strip", size=(w(1), 3.3), panels=PANELS, cols=2, aspect="equal",
        alt="Four panels, each with three boxes S, I and R filled to the height of their number, and two arrows whose"
            " width shows the flow. Panel 1, day 5: S 943, I 32, R 24; 15 fall ill per day and 8 recover. Panel 2, day"
            " 17.5: S 500, I 158, R 342; 40 and 40. Panel 3, day 25: S 300, I 103, R 598; 15 and 26. Panel 4, day 60: S"
            " 200, I 1, R 799; both flows near 0.")
def outbreak_strip(*panels):
    rows = school(990, 60)
    for q, day, words in zip(panels, DAYS, ("it fills", "the peak", "it empties", "some are left"), strict=True):
        q.view(0, 2.56, 0, 1.36)
        q.caption = f"day {day}: {words}"
        s, i, r = rows[rows[:, 2].argmax() if words == "the peak" else int(round(day / 0.02)), 1:]
        for x, name, colour, n in zip(XS, "SIR", (SUS, ILL, OVER), (s, i, r), strict=True):
            q.rounded_rect(x - WIDE / 2, Y0, x + WIDE / 2, Y0 + HIGH, 0.05, color=None, fill="white")
            level = Y0 + HIGH * n / 1000
            if n > 20:
                q.polygon([(x - WIDE / 2 + 0.02, Y0 + 0.015), (x + WIDE / 2 - 0.02, Y0 + 0.015), (x + WIDE / 2 - 0.02, level), (x - WIDE / 2 + 0.02, level)],
                          fill=tint(colour, 0.35), color=None)
            q.rounded_rect(x - WIDE / 2, Y0, x + WIDE / 2, Y0 + HIGH, 0.05, color=colour, width=1.1)
            q.text((x, Y0 + HIGH + 0.13), f"${name}$")
            q.text((x, Y0 - 0.13), f"{n:.0f}")
        mid = Y0 + HIGH / 2
        for a, b, n in ((XS[0], XS[1], 0.5 * s * i / 1000), (XS[1], XS[2], 0.25 * i)):
            broad(q, a + WIDE / 2 + 0.05, b - WIDE / 2 - 0.05, mid, n)
            q.text(((a + b) / 2, mid + 0.27), f"{n:.0f}")
