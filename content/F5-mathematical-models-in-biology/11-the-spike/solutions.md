---
title: Solutions
---

## Are you ready?

::: answer chk:f5-11-ready
1. Ions of one or a few kinds. They go down their electrochemical gradient: the difference in concentration and the voltage together decide the direction.
2. Potassium is more concentrated inside, sodium outside.
3. $dx/dt = k - g x$. At rest $x = k/g$.
4. After 2 ms the share is $e^{-1} = 0.37$, and after 4 ms it is $e^{-2} = 0.14$.
5. $5/10 = 0.5$ ampere.
:::

## Check yourself

::: answer chk:f5-11-overshoot
The top lies at $-48 + 90 = 42$ mV. After a breakdown the voltage could go to zero and no further, so the spike would be 48 mV high at most.
:::

::: answer chk:f5-11-pull-by-hand
With 1, 1 and 0: $(115 - 12)/2 = 51.5$ mV, the middle. With 0, 12 and 0.3: $(-144 + 3.2)/12.3 = -11.4$ mV, close to the point of potassium.
:::

::: answer chk:f5-11-why-clamp
The voltage and the conductances. The clamp holds the voltage, and it also takes away the current that charges the film.
:::

::: answer chk:f5-11-turning-point
The push is $130 - 115 = +15$ mV, so positive charge is driven outward. The conductance is positive as before. Only the push has changed its sign.
:::

::: answer chk:f5-11-four-bolts
$0.5^4 = 0.0625$, one door in sixteen.
:::

::: answer chk:f5-11-window
Almost none: only 3 % of the slow gates are open, and at rest it was 60 %.
:::

::: answer chk:f5-11-frozen-gates
In the model it stays near 79 mV. The potassium doors open, but sodium is not shut out, and the two pulls meet at a high voltage.
:::

::: answer chk:f5-11-no-return
From the middle, one spike runs to each end. Two spikes that meet stop each other, because each finds a stretch that has fired and cannot fire yet.
:::

::: answer chk:f5-11-two-models
For example the number of subunits in the protein, the gating current, or records of single channels.
:::

::: answer chk:f5-11-cost
The one without an overlap. When sodium and potassium run at the same time, their charges cancel. The pump must bring all these ions back.
:::

::: answer chk:f5-11-which-wrong
The cell is not full of sodium: one spike changes the content by a tiny share. And the waiting time comes from the gates $h$ and $n$, not from the pump.
:::

::: answer chk:f5-11-recall
1. The film of lipid.
2. The current of one ion for each unit of area, divided by the push.
3. Because then changes of the current show changes of the conductances.
4. The share of the gates of one kind that are open.
5. $n_\infty = \alpha/(\alpha + \beta)$ and $\tau = 1/(\alpha + \beta)$.
6. Because all four gates must be open, and the last one takes time.
7. The gate $h$ shuts sodium out, and the $n$ doors let potassium out.
8. It is a race. If sodium does not win early, $n$ and $h$ win.
9. With the square root of the thickness.
10. That the curve has the right form. The machine behind it needs other evidence.
:::

## Exercises

::: answer exr:f5-11-m-gate
1. Level 0.916, time constant 0.337 ms. 2. About six times.
:::
::: solution exr:f5-11-m-gate
The sum of the rates is 2.969 per millisecond. So the level is $2.72/2.969 = 0.916$, the time constant $1/2.969 = 0.337$ ms, and $2.1/0.337 = 6.2$.
:::

::: answer exr:f5-11-dip
$-11.2$ mV, the same as in the table.
:::
::: solution exr:f5-11-dip
The sum of the conductances is 8.4. The three pulls give $(0 - 8.1 \times 12 + 0.3 \times 10.6)/8.4 = (-97.2 + 3.2)/8.4 = -11.2$ mV. The time constant is only $1/8.4 = 0.12$ ms, so the voltage has time to reach this level.
:::

::: answer exr:f5-11-one-centimetre
About 2.3 picomoles, which is about $1.4 \times 10^{12}$ ions.
:::
::: solution exr:f5-11-one-centimetre
The area is $\pi \times 0.05 \times 1 = 0.157$ cm². Times 14.5 picomoles this is 2.3 picomoles. Multiply by the Avogadro constant, $\const{N_A}$, to get $1.4 \times 10^{12}$ ions. The axon holds some 690 nanomoles of potassium, about 300,000 times as much.
:::

::: answer exr:f5-11-poisoned
No spike. The voltage falls back, faster than with a fixed membrane. Potassium and the leak still run.
:::
::: solution exr:f5-11-poisoned
Without the sodium current there is no runaway. At 30 mV above rest the $n$ gates begin to open, so the potassium conductance grows and the pull gets stronger. In the model the voltage is at 9 mV after 1 ms, and a membrane with fixed conductances would be at 15 mV.
:::

::: answer exr:f5-11-read-axon-17
1. $\alpha_n$: 0.192 and 0.915. $\beta_n$: 0.072 and 0.037, all per millisecond. 2. 0.200, 0.990 and 0.090, 0.032. 3. The opening rate is met better.
:::
::: solution exr:f5-11-read-axon-17
By @eq:f5-11-level, $\alpha = n_\infty/\tau$ and $\beta = (1 - n_\infty)/\tau$. For the first row, $0.728/3.8 = 0.192$ and $0.272/3.8 = 0.072$. The formulas are met within 8 % for $\alpha_n$ and within about 21 % for $\beta_n$. At high voltage almost all gates are open, and $\beta_n$ comes from the small rest $1 - n$. At 109 mV this rest is 0.039. An error of 0.01 in $n$ changes $\beta_n$ by one part in four.
:::

::: answer exr:f5-11-sodium-rise
1. Yes, between 0.5 and 1. 2. It falls to 0.77. 3. The gates $h$ and $n$.
:::
::: solution exr:f5-11-sodium-rise
The point at 0.3 lies below the line, and the others lie near it. At 40 mV the push falls from 75 to 58 mV, a share of 0.77. The nerve rose at 0.53 of its speed. When the rise is slower, $h$ shuts and $n$ opens further before the steep part, so $g_\mathrm{Na}$ is also smaller. In the model all this together gives 0.69 with half the sodium. The nerve lost more than the model. Write such a difference down, and do not hide it.
:::

::: answer exr:f5-11-units-of-speed
What is left under the root is $\mathrm{m^2/s^2}$.
:::
::: solution exr:f5-11-units-of-speed
$Ka$ has the unit m/s. $\rho C$ has ohm times farad, divided by metre. One ohm times one farad is one coulomb for each ampere, a second. So the quotient has the unit $\mathrm{m^2/s^2}$, and its root is metres for each second. With a larger resistivity less current reaches the next ring, so it takes longer to push it over the threshold.
:::

::: answer exr:f5-11-foot
1. $n \approx \alpha t$. 2. As $\alpha^4 t^4$. 3. No. One gate gives a straight start, with no flat foot.
:::
::: solution exr:f5-11-foot
With $n_0 = 0$ the curve is $n = n_\infty(1 - e^{-t/\tau})$. For short times $e^{-t/\tau}$ is close to $1 - t/\tau$, so $n \approx n_\infty t/\tau = \alpha t$, because $n_\infty/\tau = \alpha$. The door is open with the chance $n^4 \approx \alpha^4 t^4$. A single gate starts with the slope $\alpha$ at once, however small $\alpha$ is.
:::

::: answer exr:f5-11-escape
1. 10 ms. 2. A radius of about 1.1 mm. 3. Each of them is as slow as a thin axon.
:::
::: solution exr:f5-11-escape
The time is $0.20/20 = 0.010$ s. For 5 ms the speed must be 40 metres per second. The radius grows with the square of the speed: $238 \times (40/18.8)^2 = 1080$ µm, an axon more than 2 mm thick. Of ten thin axons none carries its message faster. Speed comes from the wide road inside *one* axon.
:::

::: answer exr:f5-11-let-go
Below rest $h$ opens and $n$ shuts, and both change slowly after the release.
:::
::: solution exr:f5-11-let-go
At 3.3 mV below rest the level of $h$ is 0.70 and not 0.60, and the level of $n$ is 0.27 and not 0.32. The fourth power makes the potassium conductance fall to a half. When the current stops, the voltage goes back within a millisecond or two, and $m$ follows it. But $h$ and $n$ still have their values from before, so sodium wins the race without a push. The nerve in the experiments also fired after such a release [@hodgkin1952].
:::

::: answer exr:f5-11-who-carries
Change the potassium outside, and look at the turning point of the late current.
:::
::: solution exr:f5-11-who-carries
Open the late ways with a step up. Then step to different voltages and find the one at which the late current vanishes. Repeat this with more potassium in the water. If potassium carries the current, the turning point must move by the amount that the Nernst equation gives. If it does not move, the idea is wrong. If it moves by less, a second ion takes part.
:::

::: answer exr:f5-11-brain-in-a-box
A fit with many free numbers says little about the mechanism.
:::
::: solution exr:f5-11-brain-in-a-box
With 200 free numbers many machines can match the same records. In 1952 the constants came from clamp records, and then the equations predicted things that had not been used: the form of the spike, the threshold, the waiting time and the speed. Even so the authors did not claim to know the mechanism. Ask of the brain cell: what did the model predict that was not put in?
:::

::: hint exr:f5-11-dice
A shut gate opens with the chance 1/6 in each round, and an open one shuts with 1/12. Treat the two chances as the rates of @eq:f5-11-level.
:::
::: answer exr:f5-11-dice
In the long run each gate is open with the chance 2/3, and the door with $(2/3)^4 = 0.20$. One trace jumps, and the sum of ten rises slowly and with much noise.
:::

::: hint exr:f5-11-weaken
Take small steps between 50 and 45 mS/cm². In the second part, count how often the voltage goes up through 50 mV.
:::
::: answer exr:f5-11-weaken
1. The top falls slowly at first: 103 mV at 100, 99 at 80, 90 at 60, 80 at 50. Between 48 and 46 the spike fails. 2. One spike at 5 µA/cm², four at 7 and six at 20. 3. The height changes by degrees. Whether there is a spike is close to a yes or no.
:::

::: hint exr:f5-11-own-words
Good items are the delay of the sodium block, the hump in the falling part, or the two moves in each potassium subunit. Begin with the measurement.
:::
::: answer exr:f5-11-own-words
An example. *Seen:* the block of the sodium channel starts with a delay. *Cause:* in the model $h$ starts at once. *Better:* a chain of states, in which the block follows the opening. *Test:* the delay must be shorter when the channel opens faster. *Stop:* when a further state no longer improves the prediction of new data.
:::
