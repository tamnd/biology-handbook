---
title: Running the four equations
---

A patch of nerve in cold sea water gets a short push. An electrode puts charge on the film, and the inside goes up by 15 mV. Then you take your hands off. No clamp holds the voltage now, and the circle that we cut in @sec:holding-the-voltage-still is closed again. What happens?

::: model mod:f5-11-spike (The four equations of the nerve impulse) {lean="none: an empirical model of one patch of the squid axon"}
*Assumptions.* The patch has the same voltage everywhere. The concentrations of the ions do not change during a spike. The gates of one kind are equal and independent, and their rates depend only on the voltage.

*Equations.* The voltage follows
$$ C\,\frac{dV}{dt} = I_\mathrm{s} - \bar g_\mathrm{Na}\,m^3h\,(V - E_\mathrm{Na}) - \bar g_\mathrm{K}\,n^4\,(V - E_\mathrm{K}) - \bar g_\mathrm{L}\,(V - E_\mathrm{L}), $$ {#eq:f5-11-model}
and each of the three gates follows its own copy of @eq:f5-11-gate, with its own $\alpha$ and $\beta$ from @sec:the-gates-of-the-spike.

*Where it fails.* It describes the giant axon of the squid near the temperature of the clamp. It says nothing about the pump, about long times, or about a nerve with other channels.
:::

The state of the nerve is four numbers, $V$, $m$, $h$ and $n$. They are its [[state-variable]]s. The letters $\bar g$ with a bar are the greatest conductances of @tbl:f5-11-constants.

## Turn the crank yourself

Read the state, compute the changes, take a small step, write down the new state. At the start $V = 15$ mV and the gates are still at rest.

| Time, ms | $V$, mV | $m$ | $h$ | $n$ | Sodium | Potassium | Leak | Change of $V$ in 0.05 ms |
|---|---|---|---|---|---|---|---|---|
| 0.00 | 15.00 | 0.053 | 0.596 | 0.318 | -1.1 | 9.9 | 1.3 | -0.51 |
| 0.05 | 14.49 | 0.076 | 0.591 | 0.321 | -3.1 | 10.1 | 1.2 | -0.41 |
| 0.10 | 14.08 | 0.095 | 0.587 | 0.323 | -6.1 | 10.3 | 1.0 | -0.26 |
| 0.15 | 13.83 | 0.112 | 0.583 | 0.326 | -9.8 | 10.5 | 1.0 | -0.08 |
| 0.20 | 13.75 | 0.125 | 0.578 | 0.328 | -13.8 | 10.7 | 0.9 | +0.11 |

The three currents are in microamperes for each square centimetre, and outward is positive. Do the first line. The sum is $-1.1 + 9.9 + 1.3 = 10.1$ outward. With $C = 1$ the voltage falls by 10.1 mV per millisecond, which is 0.51 mV in 0.05 ms.

Now read down the columns. The voltage *falls* at first. But $m$ has more than doubled in a fifth of a millisecond, and the door needs three of them, so the sodium current is twelve times as large. In the fifth line it beats the other two. From here the voltage rises, and more $m$ gates open.

Go on like this for 400 lines, and you have the spike. A program does it in a blink, and here is what it gives.

| Time, ms | $V$, mV | $m$ | $h$ | $n$ | $g_\mathrm{Na}$, mS/cm² | $g_\mathrm{K}$, mS/cm² |
|---|---|---|---|---|---|---|
| 0.5 | 17.8 | 0.19 | 0.55 | 0.34 | 0.5 | 0.5 |
| 1.0 | 88.3 | 0.68 | 0.41 | 0.43 | 15.5 | 1.2 |
| 1.25 | 104.1 | 0.95 | 0.32 | 0.54 | 33.2 | 3.1 |
| 2.0 | 69.9 | 0.99 | 0.15 | 0.73 | 17.7 | 10.2 |
| 4.0 | -11.2 | 0.02 | 0.15 | 0.69 | 0.0 | 8.1 |
| 10.0 | -6.2 | 0.02 | 0.52 | 0.37 | 0.0 | 0.7 |

There it is: an [[action-potential>]], 105 mV high. @fig:f5-11-spike-steps tells it as a chain of causes.

::: mechanism mech:f5-11-spike (One spike in five steps)
1. *Rest and push.* The inside goes up by 15 mV. A few $m$ gates open.
2. *Runaway.* Sodium comes in and lifts the voltage, and this opens more $m$ gates. The push feeds itself.
3. *Top.* The sodium way is almost the only open one, so the voltage stops short of sodium's point. The $h$ gates are shutting.
4. *Fall.* Sodium is shut out by $h$, potassium goes out through the late $n$ doors, and the voltage drops.
5. *Dip and recovery.* The $n$ gates shut slowly. For some milliseconds potassium pulls the voltage *below* rest, and $h$ is still mostly shut.

::: figure fig:f5-11-spike-steps {fig=f5-11-spike-steps width=1 alt="Above, five small pictures of a membrane with a sodium and a potassium channel. 1: both shut. 2: sodium goes in. 3: the slow gate of sodium is closing. 4: sodium blocked, potassium goes out. 5: potassium still open, sodium blocked. Below, the computed voltage over 10 milliseconds with the numbers 1 to 5 on the curve."}
The chain of causes. One channel stands for the mean of thousands. The curve is computed from the equations for a push of 15 mV at 6.3 °C.
:::
:::

## Why a small push fails

Push by 6 mV, and the voltage sinks back. Push by 7 mV, and there is a full spike. Somewhere between lies a *threshold*. No equation has a line that says "at 6.5 mV, fire". It comes from a race. The push opens $m$, and sodium lifts the voltage. The same push opens $n$, and $h$ begins to shut. If the sodium current beats the others early, the runaway starts. If not, it dies, because time works for $n$ and $h$. @fig:f5-11-threshold shows both ends of the race.

::: figure fig:f5-11-threshold {fig=f5-11-threshold width=1 alt="Panel a: the voltage over 6 milliseconds after four pushes. After 90 it goes at once to 108, after 15 to 105 at 1.2 milliseconds. After 7 it waits for two milliseconds and then shoots up to 102. After 6 it sinks below zero. Panel b: the greatest voltage against the push from 0 to 20 millivolts, with a jump at 6.5 to about 100."}
A small difference in the push, a large one in the answer. (a) Four pushes in the model at 6.3 °C. The line for 6 mV is dashed. (b) The highest voltage that is reached after the push, for 80 different pushes.
:::

The top of the spike hardly depends on the push: 102 mV after 7, 105 mV after 15. In the living axon the threshold lay near 8 mV [@hodgkin1952].

The equations are smooth, so the jump in panel (b) is not a true break. There is a push with an answer of 50 mV, but you would have to set it exact to a hundred thousandth of a millivolt. A switch has two resting states ([[bistability]], Chapter 7). A nerve has one, and every spike comes back to it.

## Why the next spike has to wait

Push a second time, soon after the first. Before about 5 ms no push fires, because the $h$ gates are still shut and the $n$ doors still open. After 6 ms it takes 64 mV, after 8 ms 34 mV, and after 12 ms 13 mV. No rule about waiting was put in. It is the memory of the slow gates. The recorded axon also gave no second spike at first, and then small ones [@hodgkin1952].

## Set beside the nerve

The height, the length, the slow foot after a small push and the dip were like those of the recorded spikes [@hodgkin1952]. The authors also listed what did *not* fit. The computed voltage falls less in the first tenth of a millisecond after a push. The computed top is sharper, and there is a small hump in the falling part that the nerve does not have.

::: lab lab:f5-11-run-the-squid (Run the squid again) {kind=data data=squid-nerve minutes=60}
*Question.* Do the equations that other people typed in give the curves of the paper?

*Your prediction.* Before you start, write down the top of the spike for pushes of 90, 15, 7 and 6 mV.

*Work.*

1. Open the folder `squid-nerve` of the data of this volume. The model there is BIOMD0000000020 of BioModels, a public collection of models [@malik2020].
2. By hand: plot the measured level of $n$ in `gates.csv` against the voltage. Add the formula at three voltages.
3. By hand: compute the next line of the crank table, for 0.25 ms.
4. If you have a computer: put @eq:f5-11-model and the six rates in a spreadsheet, one line for each 0.05 ms, 200 lines.
5. Run it for the four pushes and compare the tops with `spikes.csv`.
6. Change the step to 0.025 ms, and then to 0.1 ms.

*What you should see.* The push of 15 mV gives a top near 106.6 mV with 0.05 ms, and near 106.1 with 0.025 ms. The exact value is 105.4. With 0.1 ms the numbers grow without end. This is a fault of the step, not of the nerve.

*What could be wrong.* The sign: the model file counts the voltage the other way. The rates $\alpha_n$ at exactly 10 mV and $\alpha_m$ at 25 mV divide zero by zero.

*Next.* Go on with @exr:f5-11-weaken.
:::

::: check chk:f5-11-frozen-gates
Suppose that $h$ stays at its value of rest, and only $m$ and $n$ move. Does the voltage come back to rest after the push? First predict, then give a reason.
:::
