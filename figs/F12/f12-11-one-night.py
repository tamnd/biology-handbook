"""F12, Chapter 11, fig:f12-11-one-night (section 1). One night as a line: an example with made-up numbers."""

from _f12_11 import night, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
X0, X1 = 1.30, W - 0.12
Y = {"awake": 2.36, "rem": 1.85, "light": 1.34, "slow": 0.83}
BASE = 0.46


@figure("f12-11-one-night", size=(W, H), aspect="equal",
        alt="A line that goes up and down in steps, from 11 at night to half past 6 in the morning. The levels from top to bottom: awake, REM sleep, light sleep, "
            "slow-wave sleep. The line falls to slow-wave sleep three times, all before half past 3. It rises to REM sleep five times, first for 8 minutes, later "
            "for up to 26. It goes up to awake three times.")
def one_night(c):
    c.view(0, W, 0, H)
    k = (X1 - X0) / 450
    for s, words in (("awake", "awake"), ("rem", "REM sleep"), ("light", "light sleep"), ("slow", "slow-wave sleep")):
        c.segment((X0, Y[s]), (X1, Y[s]), color="light", width=0.7)
        say(c, X0 - 0.08, Y[s], words, pos="left", color="accent" if s == "rem" else "ink")
    c.segment((X0, BASE), (X1, BASE), color="ink", width=0.9)
    for i in range(8):
        x = X0 + k * 60 * i
        c.segment((x, BASE), (x, BASE - 0.06), color="ink", width=0.9)
        say(c, x, BASE - 0.18, ("23:00", "0:00", "1:00", "2:00", "3:00", "4:00", "5:00", "6:00")[i])
    night(c, X0, X1, Y)
