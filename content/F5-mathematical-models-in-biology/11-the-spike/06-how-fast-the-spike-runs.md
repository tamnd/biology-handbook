---
title: How fast the spike runs
---

Touch a squid, and the whole mantle squeezes at once. For this the message must run down the animal in a few milliseconds. The spike has to travel.

So far a wire ran along the inside, and the membrane had the same voltage everywhere. Take the wire out. Now current can flow *along* the axon, from one stretch to the next.

## A row of patches

Cut the axon in thought into short rings. In each ring the four equations hold. Where a ring fires, its inside is 90 mV higher than that of its neighbour. Current runs to the neighbour and pushes it over the threshold, and it pushes the next one. It is a row of dominoes that stand up again.

The spike does not run back, because the ring behind it has shut $h$ gates and open $n$ doors.

Call the radius of the axon $a$ and the *resistivity* of its salt water $\rho$. The road for the current along the inside grows with the area of the cross-section, $\pi a^2$. The film that must be charged grows with the way around it, $2\pi a$.

::: derivation der:f5-11-cable (What the neighbours add) {lean="none: a limit of short rings, from Ohm's law and the conservation of charge"}
*Step 1.* The current along the inside is the drop of the voltage divided by the resistance, and a ring of length $\Delta x$ has the resistance $\rho\,\Delta x/(\pi a^2)$.

*Step 2.* A ring gets current from the left and gives current to the right. What stays in it is the *difference* of the two slopes, so the second derivative:
$$ \frac{\pi a^2}{\rho}\,\frac{\partial^2 V}{\partial x^2}\,\Delta x. $$

*Step 3.* Divide by the membrane of the ring, $2\pi a\,\Delta x$. This is the current for each unit of area that the neighbours supply. It takes the place of the electrode:
$$ I_\mathrm{s} = \frac{a}{2\rho}\,\frac{\partial^2 V}{\partial x^2}. $$ {#eq:f5-11-cable}

*Step 4.* Suppose that a spike runs with the constant speed $\theta$ and keeps its shape. A ring further along sees the same curve later, by the time $x/\theta$. Then each slope in space is the slope in time divided by $\theta$, and the second derivative in space is the one in time divided by $\theta^2$.
:::

A shape that runs on without a change is a [[travelling-wave>]]. Put the last line into the equation of the voltage:

::: law law:f5-11-running (The running spike) {evidence=lab:f5-11-run-the-squid lean="none: the equation of the voltage for a wave of constant shape"}
$$ \frac{a}{2\rho\,\theta^2}\,\frac{d^2V}{dt^2} = C\,\frac{dV}{dt} + g_\mathrm{Na}(V - E_\mathrm{Na}) + g_\mathrm{K}(V - E_\mathrm{K}) + g_\mathrm{L}(V - E_\mathrm{L}). $$ {#eq:f5-11-running}
:::

In words: *what the neighbours send goes onto the film or out through the three ways.*

## The speed that fits

The speed $\theta$ is not known, so you guess. The authors put the unknown things into one number,
$$ K = \frac{2\rho\,\theta^2 C}{a}, $$ {#eq:f5-11-k}
chose a value, and turned the crank from the foot of the spike upward. If $K$ is too small, the voltage runs away downward. If it is too large, it runs away upward. Only at one value does the curve go up, come down and settle at rest. We did it again with a program.

| $K$, per ms | What the voltage does |
|---|---|
| 10.40 | goes up a little, then runs down |
| 10.4395 | a spike of 90.6 mV that comes back to rest |
| 10.44 | near a spike, then runs up |

By hand the authors had found 10.47 per millisecond for a nerve at 18.5 °C [@hodgkin1952].

::: example ex:f5-11-speed (The speed of 18.8 metres per second)
Solve @eq:f5-11-k for the speed:
$$ \theta = \sqrt{\frac{K\,a}{2\rho\,C}}. $$ {#eq:f5-11-speed}
The axon had $a = \qty{238}{\micro m}$ and $\rho = \qty{0.354}{\ohm.m}$, and $C = \qty{0.01}{F/m^2}$. With $K = \qty{10470}{s^{-1}}$ the speed is
$$ \sqrt{\frac{10470 \times 0.000238}{2 \times 0.354 \times 0.01}} = \sqrt{352} = 18.8 $$
metres per second. The spike in this axon had been timed: 21.2 metres per second [@hodgkin1952].
:::

Nobody had put a speed into this number. It came out 11 % too low, and that is how a good prediction looks.

## Thick is fast, but not fast enough

The number $K$ belongs to the membrane and does not depend on the thickness. So @eq:f5-11-speed says how nerves of one kind compare: *the speed grows with the square root of the thickness.* Four times as thick is twice as fast. That answers the second question from the start of the chapter.

::: example ex:f5-11-thick (Two designs for a fast nerve)
A nerve cell of a mammal may have an axon with a radius of 0.5 µm. With the membrane of the squid its spike would run at $18.8 \times \sqrt{0.5/238} = 0.86$ metres per second. From your toe to your back that would take more than a second.

For 100 metres per second the radius would have to be larger by the factor $(100/18.8)^2 = 28.3$, which gives an axon 13 mm thick. The other way in @eq:f5-11-speed is to make $C$ small, with a thick wrap of fat around the axon. This is [[myelin>]], and Volume N1 tells its story.
:::

Warmth changes the picture. The rates $\alpha$ and $\beta$ grow about threefold for each 10 °C. At 18.5 °C they are 3.8 times as large as at 6.3 °C. The spike is then shorter and a little lower: 97 mV and not 105 after a push of 15 mV.

::: check chk:f5-11-no-return
You push an axon in the middle. Which way do the spikes run? Two spikes start at the two ends and meet in the middle. What happens?
:::
