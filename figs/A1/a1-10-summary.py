"""A1, Chapter 10, fig:a1-10-summary (summary.md). The three shared features, and the named species: numbers of the Catalogue of Life, 4 December 2026."""

from _a1_10 import GREY, SHADE, head, limb, say, w, woodlouse
from bhb.figlib import figure

W, H = w(1), 3.5
KINDS = [("insects", 1012868, "1,013,000"), ("spiders and kin", 98139, "98,000"), ("crabs, woodlice and kin", 44356, "44,000"), ("other joint-legged animals", 53396, "53,000"), ("all other animals", 282562, "283,000")]


@figure("a1-10-summary", size=(W, H), aspect="equal",
        alt="At the top, three pictures with names: an outer skeleton, a woodlouse with plates; jointed limbs, a claw, a leg and a paddle; the moult, a woodlouse half in colour with a white empty front skin. "
            "Below, a bar chart of the named species: insects 1,013,000; spiders and kin 98,000; crabs, woodlice and kin 44,000; other joint-legged animals 53,000; all other animals 283,000.")
def summary(c):
    c.view(0, W, 0, H)
    d = W / 3
    for k, words in enumerate(("outer skeleton", "limbs with joints", "moult")):
        c.rounded_rect(d * k + 0.05, 2.22, d * (k + 1) - 0.05, H - 0.04, 0.08, color="muted", width=0.8, fill="white")
        say(c, d * (k + 0.5), 2.38, words)
    y = 2.98
    woodlouse(c, d * 0.5 - 0.05, y, 1.15, front=SHADE, back=SHADE, edge="ink", width=0.6)
    for k, (kind, s) in enumerate((("jaw leg", 0.95), ("claw", 0.66), ("leg", 0.72), ("paddle", 1.05))):
        limb(c, d * 1.5 - 0.51 + 0.34 * k, y + 0.38, s, kind)
    woodlouse(c, d * 2.5 + 0.06, y, 1.05, front="white", back=None, edge="ink", width=0.6, limb="muted")
    woodlouse(c, d * 2.5 - 0.08, y, 1.05, front=None, back="accent", edge="ink", width=0.6)
    head(c, W / 2, 1.98, "named species")
    x0, full = 2.12, 2.30
    for k, (name, n, words) in enumerate(KINDS):
        v = 1.66 - 0.36 * k
        long = full * n / KINDS[0][1]
        c.polygon([(x0, v - 0.11), (x0 + long, v - 0.11), (x0 + long, v + 0.11), (x0, v + 0.11)], fill=GREY if k == 4 else "accent", color=None)
        say(c, x0 - 0.10, v, name, pos="left", gap=0)
        say(c, x0 + long + 0.08, v, words, pos="right", gap=0)
    c.segment((x0, 0.04), (x0, 1.84), color="ink", width=1.0)
