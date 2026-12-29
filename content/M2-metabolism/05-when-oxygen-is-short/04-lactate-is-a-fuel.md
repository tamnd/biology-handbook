---
title: Lactate is a fuel
---

Fifteen men from Cameroon sat on a bicycle in a laboratory, one after the other, and rode hard for two minutes. Before the ride their blood held 1.35 millimoles of lactate in a litre. About six minutes after the ride it reached its peak, 11.07 on average. Then it fell, and after 80 minutes of sitting still it was almost back at the start [@messonnier2021]. Where did it go?

## Away in an hour

In every minute the same share of what is still too much goes away. For the slow part of the fall the authors found a share of 0.0528 for each minute [@messonnier2021]. The left side of @fig:m2-05-soreness has the curve.

::: example ex:m2-05-lactate-half-time (How fast is lactate used up?)
*Half of it.* With a fixed share $k$ the half-time is $\ln 2/k = 0.693/0.0528 \approx 13$ minutes.

*The start.* The peak is 11.07 and the rest value 1.35, so 9.72 millimoles per litre are too much.

*After half an hour.* Thirty minutes hold $30/13.1 \approx 2.3$ half-times. What is left is $9.72 \times 0.5^{2.3} \approx 2.0$, and with the rest value 3.3 millimoles per litre.

*Later.* After an hour the curve gives about 1.8, and after 80 minutes 1.5. The lactate of the ride is gone.
:::

::: figure fig:m2-05-soreness {fig=m2-05-soreness width=1 alt="(a) A graph with minutes after two minutes of hard cycling across, from 0 to 80, and lactate in the blood up, from 0 to 12 millimoles per litre. The curve starts at the peak of 11 and falls to 3.3 at 30 minutes, to 1.8 at 60 and to 1.5 at 80; a dashed line marks the value at rest, 1.35. (b) A line of days from 0 to 7. Lactate is a thin mark at the left end. A hill for soreness begins on the first day, is highest between day 1 and day 3, and is gone by day 7."}
Two clocks. (a) Lactate in the blood after two minutes of hard cycling, drawn from the mean values and the rate that were measured in fifteen men [@messonnier2021]. (b) The time in which muscles are sore after unusual work, a drawing after a review [@mizumura2024]. The height of the hill has no scale.
:::

## Somebody burns it

Lactate holds nearly all the energy that the glucose had. What it needs is a cell with oxygen and with empty NAD. There lactate dehydrogenase runs the other way: lactate becomes pyruvate, the pyruvate goes into the mitochondrion, and its carbons leave as carbon dioxide.

Your heart does this all day. In hard work lactate can be up to about 60 percent of the fuel that the heart uses [@gladden2004]. Muscle fibres with many mitochondria take lactate from their neighbours that have few. In the 1980s George Brooks gave this traffic its name, the lactate shuttle [@brooks1985; @brooks2018]. The liver takes lactate as well and builds glucose from it: the [[cori-cycle>|Cori cycle]] of Chapter 9, Making and storing glucose.

How large is the traffic? One group measured it in resting animals, and @fig:m2-05-lactate-traffic shows the result.

::: evidence ev:m2-05-lactate-tracer (How much carbon travels as lactate?)
*Question.* In a resting animal, which molecule passes through the blood fastest, and what do the tissues burn?

*Method.* Sheng Hui and co-workers let a solution with heavy carbon, carbon 13, run slowly into the blood of mice for two and a half hours. The mark was in glucose, in lactate, or in another fuel. How much it is thinned out in the blood shows how fast the animal itself brings the same molecule in. Then they measured the mark in the molecules of the [[citric-acid-cycle>|citric acid cycle]] in each tissue [@hui2017].

*Control.* The same measurement with each fuel by itself, and mice that had eaten beside mice after eight hours without food.

*Result.* After eight hours without food 374 nanomoles of lactate passed through the blood for each gram of mouse in a minute, with a standard deviation of 112. For glucose it was 151, with 47. Lactate marked the citric acid cycle in all tissues that were tested. Glucose from the blood fed the cycle mostly by way of this lactate; only in the brain did it feed much of it directly [@hui2017].

*Rules out.* That lactate in a resting animal is a small leftover. Counted in molecules, no other fuel in the blood of these mice was used up faster.

*Open.* How it is in people. A mouse has a much faster metabolism for its size than you have, and exercise was not studied.
:::

::: figure fig:m2-05-lactate-traffic {fig=m2-05-lactate-traffic width=1 alt="(a) A bar chart of the turnover in the blood of fasted mice, in nanomoles for each gram of mouse and minute. Glucose 151 with an error bar from 104 to 198; lactate 374 with an error bar from 262 to 487. (b) A scheme with a band for the blood in the middle. Glucose from the blood enters a cell on the left, which makes lactate and sends it into the blood. A cell on the right takes lactate up and turns it into carbon dioxide in the citric acid cycle."}
Lactate on the road. (a) How much glucose and lactate passes through the blood of mice after eight hours without food; mean and standard deviation [@hui2017]. (b) One cell makes lactate and sends it out, and another takes it up and burns it. The arrows show the net way of the carbon.
:::

Read the two bars with care. A lactate has three carbons and a glucose six. For carbon you must compare $374 \times 3 = 1122$ with $151 \times 6 = 906$. Lactate still leads, by a quarter and not by two and a half times.

So glucose is split in one cell, and its halves are burned in another. Between the two the carbon travels as lactate, and nobody has to be short of oxygen for it. Lactate forms in muscle with oxygen enough, whenever glycolysis runs faster than the mitochondria take its pyruvate up [@gladden2004].

## And the pain?

Does lactic acid make muscles sore? Set the two clocks of @fig:m2-05-soreness beside each other. The lactate is gone in little more than an hour. The soreness begins 12 to 24 hours after the work, is worst after one to three days, and is gone within a week [@mizumura2024]. But a clock is only a hint, for something could start early and hurt late. Better is an experiment that takes the two apart.

::: evidence ev:m2-05-downhill (Can muscles get sore without lactate?)
*Question.* Do muscles get sore after a run that raises lactate, or after a run that stretches them under load?

*Method.* James Schwane and co-workers let people run for 45 minutes on a treadmill, some on the level and some down a slope of 10 percent. They measured lactate during and after the run, and asked about soreness for the next 72 hours [@schwane1983].

*Control.* The level run, for the same time.

*Result.* On the level lactate rose, and the runners were not sore afterwards. Downhill lactate never rose, and the runners were sore on the following days.

*Rules out.* That lactate is needed for this soreness, or enough for it.

*Open.* What does cause it. Small damage, swelling and signals to the nerves are studied [@mizumura2024].
:::

And the burning in the last seconds of the lap itself? That is another feeling at another time. In ten volunteers a tiny amount of acid, of lactate or of ATP at the thumb muscle did nothing by itself. All three together gave a feeling of tiredness and ache [@pollak2014]. So lactate may be one voice in that choir.

::: check chk:m2-05-swap-the-runs
Suppose that the level runners had been sore and the downhill runners not. Which idea would that have supported, and what would you still have to rule out?
:::
