"""F9, Chapter 6, fig:f9-06-koch-steps. The solid ground, and the ladder of Koch's argument on tuberculosis. A scheme."""

from _f9_06 import CODE, SPOTS, dish, specks, w, words  # noqa: F401
from bhb.figlib import figure, tint

STEPS = [["always", "there"], ["there", "first"], ["more germs,", "more damage"], ["apart, and", "again"]]


@figure("f9-06-koch-steps", size=(w(1), 2.6), panels=2, ratios=[0.8, 1.5], aspect="equal",
        alt="Panel a: a tube of liquid with red, black and white dots mixed, all mixed; a round dish with separate spots of"
            " one colour each, one spot, one kind. Panel b: a staircase of four steps, always there, there first, more"
            " germs more damage, apart and again. A bracket under the first three says probable, and an arrow at the"
            " fourth says cause.")
def koch_steps(a, b):
    a.view(0, 5.3, 0, 6.3)
    a.path([(0.6, 5.6), (0.6, 2.5), (0.75, 2.1), (1.1, 1.9), (1.45, 2.1), (1.6, 2.5), (1.6, 5.6)], color="ink", width=1.2)
    a.polygon([(0.63, 4.9), (0.63, 2.5), (0.78, 2.13), (1.1, 1.95), (1.42, 2.13), (1.57, 2.5), (1.57, 4.9)],
              fill=tint("ink", 0.9), color=tint("ink", 0.9), width=0.2)
    a.segment((0.6, 4.9), (1.6, 4.9), color="ink", width=0.8)
    mix = ("accent", "ink", "white", "ink", "accent", "white", "accent", "ink", "white", "ink", "white", "accent", "ink",
           "accent", "white", "ink")
    for k, col in enumerate(mix):
        x = 0.88 + 0.22 * (k % 3) + (0.05 if k % 2 else -0.05)
        y = 2.4 + 0.15 * k
        a.circle((x, y), 0.085, color="ink", width=0.6, fill=col)
    dish(a, 3.75, 3.6, 1.32, SPOTS)
    words(a, 1.1, 1.0, ["all", "mixed"], 0.5, color="ink")
    words(a, 3.75, 1.0, ["one spot,", "one kind"], 0.5, color="ink")
    a.caption = "a solid ground"

    b.view(0, 10.3, 0, 6.3)
    for k, t in enumerate(STEPS):
        x0, y1 = 0.15 + 2.5 * k, 2.3 + 0.85 * k
        last = k == 3
        b.polygon([(x0, 1.15), (x0 + 2.5, 1.15), (x0 + 2.5, y1), (x0, y1)], width=1.1,
                  fill=tint("accent", 0.82) if last else "white", color="accent" if last else "ink")
        words(b, x0 + 1.25, y1 - 0.6, t, 0.46, color="ink")
    b.path([(0.2, 0.95), (0.2, 0.78), (7.6, 0.78), (7.6, 0.95)], color="muted", width=1.0)
    words(b, 3.9, 0.38, ["probable"], color="ink")
    b.arrow((8.9, 4.95), (8.9, 5.6), color="accent", width=1.4)
    words(b, 8.9, 5.95, ["cause"], color="accent")
    b.caption = "the ladder"
