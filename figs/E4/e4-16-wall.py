"""E4, Chapter 16, fig:e4-16-wall (06-is-there-a-direction.md). Sixteen counters that step up or down beside a wall; their mean climbs."""

from _e4_16 import line, say, tint, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.2
STEP, D = 0.41, 0.115


def rounds():
    """From each step half of the counters go up and half go down; those on the lowest step that should go down stay."""
    heap = [16]
    out = [heap]
    for _ in range(4):
        new = [0] * (len(heap) + 1)
        for k, n in enumerate(heap):
            up = n // 2
            new[k + 1] += up
            new[max(k - 1, 0)] += n - up
        heap = new
        out.append(heap)
    return out


@figure("e4-16-wall", size=(W, H), aspect="equal",
        alt="Five stacks of columns, one for each round from 0 to 4, each made of 16 round counters on steps 1 to 5 above a hatched wall at the bottom. Round 0: all 16 on step 1. Round 1: 8 and 8. "
            "Round 2: 8, 4, 4. Round 3: 6, 6, 2, 2. Round 4: 6, 4, 4, 1, 1. A short line marks the mean, which climbs from 1 to 2.19. The lowest step always holds counters.")
def wall(c):
    c.view(0, W, 0, H)
    floor, left = 0.62, 0.42
    ph.ground(c, left - 0.06, W - 0.05, floor, depth=0.09, gap=0.12)
    for k in range(5):
        y = floor + STEP * k
        if k:
            line(c, (left - 0.06, y), (W - 0.05, y), color="light", width=0.8)
        say(c, left - 0.2, y + STEP / 2, str(k + 1))
    say(c, 0.06, H - 0.14, "step", pos="right")
    say(c, 0.06, 0.22, "mean", pos="right")
    data = [[16], [8, 8], [8, 4, 4], [6, 6, 2, 2], [6, 4, 4, 1, 1]]
    got = rounds()
    pitch = (W - 0.05 - left) / 5
    for r, heap in enumerate(data):
        assert sum(heap) == 16 and got[r][:len(heap)] == heap, (got[r], heap)
        x = left + pitch * (r + 0.5)
        say(c, x, H - 0.14, f"round {r}")
        mean = sum((k + 1) * n for k, n in enumerate(heap)) / 16
        y = floor + STEP * (mean - 0.5)
        line(c, (x - 0.475, y), (x + 0.475, y), color="accent", width=1.8)
        for k, n in enumerate(heap):
            rows = (n + 7) // 8
            for i in range(n):
                row, col = i // 8, i % 8
                many = min(8, n - row * 8)
                c.circle((x + (col - (many - 1) / 2) * D, floor + STEP * (k + 0.5) + D * (row - (rows - 1) / 2)), D * 0.46, fill=tint("water", 0.55), color="ink", width=0.5, n=24)
        say(c, x, 0.22, f"{mean:.2f}", color="accent")
