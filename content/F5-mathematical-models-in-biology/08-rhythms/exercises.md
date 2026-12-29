---
title: Exercises
---

Before you compute, say in words whether you expect rest, a swing that dies, or a swing that stays.

::: exercise exr:f5-08-two-steps-late {level=1 kind=computation}
Take the rule of @sec:a-shower-that-answers-late with water that comes two steps late. The start is $-8$.

1. Fill in the gaps for the steps 1 to 8.
2. How far does the water pass 38 °C, and does the swing seem to grow?
:::

::: exercise exr:f5-08-three-brakes {level=1 kind=computation}
Use @eq:f5-08-late-logistic for three made-up populations. Elephants: $r = 0.06$ per year, delay 10 years. Voles: $r = 0.02$ per day, delay 60 days. Beetles: $r = 0.3$ per day, delay 7 days.

1. Find $r\tau$ for each.
2. Which one swings for good, and with about what period at least?
:::

::: exercise exr:f5-08-one-more-crowd {level=1 kind=computation}
A cage has held 1,020 flies for more than two weeks. Use @eq:f5-08-blowfly with the numbers of the section. How many new adults come out per day, how many die, and is the number rising?
:::

::: exercise exr:f5-08-count-the-gaps {level=1 kind=data}
The counted peaks of the flies lie on the days 26, 66, 96, 144, 188, 220, 254, 288 and 334.

1. Find the mean gap of the first four peaks and of the last four.
2. A friend takes the shortest and the longest gap as the error of the mean. Why is that too much?
:::

::: exercise exr:f5-08-name-the-swing {level=1 kind=context}
Which row of the table in @sec:a-loop-that-draws-itself fits best? (a) A swing in a park that nobody pushes. (b) The warmth of a stone through day and night. (c) A heart that beats fast after a fright and is itself again after ten minutes. Say what you would do to test each answer.
:::

::: exercise exr:f5-08-back-in-two-days {level=2 kind=computation}
In @eq:f5-08-clock-rule let $r = 1.5$ per day. The solution of the logistic rule gives $\frac{A}{A_0} = \frac{1}{1 + c\, e^{-rt}}$, where $c = \frac{A_0}{A(0)} - 1$.

1. One swing starts at half the size, another at twice the size. Find both after two days.
2. How long does a swing need from a tenth of the size to nine tenths?
:::

::: exercise exr:f5-08-twice-the-liver {level=2 kind=derivation}
Give the cage twice the liver, and suppose that this doubles $N_\mathrm{m}$ and changes nothing else.

1. Put $N = N_\mathrm{m} u$ into @eq:f5-08-blowfly and show that $N_\mathrm{m}$ drops out of the equation for $u$.
2. What does this say about the resting number, the size of the swing and its period?
3. A keeper wants fewer swings and buys more liver. Comment.
:::

::: exercise exr:f5-08-how-steep {level=2 kind=derivation}
In the ring of three, $s = n q/(1+q)$ with $q = p^{*n}$.

1. Show that $s < n$, and say why $n = 2$ can never swing.
2. At the border $s = 2$. Find $q$, $p^*$ and $\alpha$ there for $n = 3$ and for $n = 4$.
3. Which ring needs less making of protein to swing? Say it in words.
:::

::: exercise exr:f5-08-dying-flies {level=2 kind=data}
From day 0 to day 18 the counts are 948, 942, 911, 858, 801, 676, 504, 397, 248 and 146.

1. If nobody new came out, the number falls as $e^{-gt}$. Find $g$ from day 0 to day 18, and from day 10 to day 18.
2. Compare with the fitted 0.161 per day. Name two reasons why the two parts differ.
:::

::: exercise exr:f5-08-ring-in-minutes {level=2 kind=estimation}
A repressor has a half-life of 10 minutes in the cell.

1. Find its mean lifetime. (It is the half-life divided by $\ln 2$.)
2. Estimate the period of a ring with $n = 3$ and $\alpha = 20$.
3. The first ring had a period of 160 minutes. Name two steps that the model leaves out and that make it slower.
:::

::: exercise exr:f5-08-embryo-delay {level=2 kind=estimation}
A gene is stopped by its own protein, and the rhythm in the embryo of a zebrafish has a period of 30 minutes.

1. Estimate the delay, once with four delays in a turn and once with 2.7.
2. List what must happen in this time between the reading of the gene and its stop.
3. An embryo is kept cooler. What do you expect of the period, and how does this differ from the clock in the tube?
:::

::: exercise exr:f5-08-lake-test {level=2 kind=context}
In a lake the water fleas have two peaks each year. One person says: spring and autumn do it. Another says: the fleas eat the algae, and the brake is late.

1. What does each idea foretell for tanks with constant light and warmth?
2. Plan the test: how many tanks, what is counted and for how long, what is the control?
3. Which result would refute the second idea?
:::

::: exercise exr:f5-08-without-a-swing {level=3 kind=derivation}
Look for a fall without a swing in $\frac{dx}{dt} = -r\, x(t-\tau)$: put in $x = e^{-mt}$ with $m > 0$.

1. Show that $m\tau\, e^{-m\tau} = r\tau$.
2. Find the largest value that $u e^{-u}$ takes for $u > 0$.
3. For which $r\tau$ is there such a fall? Place 0.3 and 1.0 of @fig:f5-08-late-brake.
:::

::: exercise exr:f5-08-border-of-the-cage {level=3 kind=derivation}
Near its resting number the model of the flies becomes $\frac{dx}{dt} = -g\, x(t) - b\, x(t-\tau)$, with $b = g\left(\ln \frac{P}{g} - 1\right)$.

1. Derive this. (The derivative of $N e^{-N/N_\mathrm{m}}$ is $(1 - N/N_\mathrm{m})\, e^{-N/N_\mathrm{m}}$.)
2. Put in $x = A \cos \omega t$ and show that $\cos \omega\tau = -g/b$ and $\omega = b \sin \omega\tau$.
3. Find the delay at the border for the numbers of the cage. Compare with 14 days.
4. Show that for $P/g$ below $e^2$ there is no such border.
:::

::: exercise exr:f5-08-longer-rings {level=3 kind=derivation}
A ring has an odd number $m$ of repressors, all alike.

1. From one protein to the next in the ring the wave is turned by half a turn and by a further angle $\pi/m$. Why must the $m$ turns add up to whole turns?
2. Show that the swing grows if $s > 1/\cos\frac{\pi}{m}$. Check it for $m = 3$.
3. Find the border for $m = 5$. Does a longer ring need a steeper brake?
:::

::: exercise exr:f5-08-run-it {level=3 kind=computation}
Write a run of @eq:f5-08-late-logistic in a spreadsheet. Take $K = 1$ and $\tau = 1$, and time steps of $0.05$. The cell for the next number is this number plus the step times the rate, and the brake reads the cell 20 rows higher.

1. Start from 0.1 with $r = 1.0$ and find the first peak.
2. Take $r = 1.8$ and find the period once the swing is regular.
3. Halve the step. Which digits change?
:::
