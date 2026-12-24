---
title: Doubling time and rate
---

The chapter has counted growth in whole doublings, which suits a cell that splits cleanly in two. But growth is smooth, not stepped: in a flask of billions of cells, some are splitting at every instant, so the number climbs as a smooth curve, not a staircase. To describe that smooth climb, and to measure it, you need the growth rate, and you need to know how it ties to the doubling time.

The smooth form of exponential growth is written with the natural logarithm's base, $e$. A quantity that grows smoothly by the same factor in equal times is

$$ N(t) = N_0 \, e^{r t}, $$

where $r$ is the growth rate, with a unit of one over time, such as per hour. The rate $r$ says what fraction the quantity adds in a short slice of time: a rate of $r = \qty{1}{h^{-1}}$ means the quantity grows by about itself each hour at the start. The larger $r$ is, the faster the climb.

The doubling time and the growth rate are two ways of saying the same thing, and one simple formula links them. The quantity has doubled when $N / N_0 = 2$, which happens at the time $t_d$ for which $e^{r t_d} = 2$. Take the natural logarithm of both sides: $r \, t_d = \ln 2$, so

$$ t_d = \frac{\ln 2}{r}, \qquad r = \frac{\ln 2}{t_d}. $$

The number $\ln 2 \approx 0.69$ is worth holding by heart, the same way you hold $2^{10} \approx 1000$. It is the bridge between a doubling time, which is easy to measure with a clock, and a growth rate, which is the honest measure of speed for smooth growth.

::: estimate est:f1-12-rate (What is the growth rate of *E. coli*?)
*E. coli* in rich food has a doubling time of about $t_d = \qty{20}{min} = \qty{0.33}{h}$. Its growth rate is

$$ r = \frac{\ln 2}{t_d} = \frac{0.69}{\qty{0.33}{h}} \approx \qty{2.1}{h^{-1}}. $$

So at full speed an *E. coli* culture grows by about twice itself each hour, which checks against the three doublings an hour found by counting: three doublings multiply by $2^3 = 8$ each hour, and $e^{2.1} \approx 8$ as well.
:::

A doubling time is one of the easiest numbers to measure, and you can measure one at home. Any growing thing whose amount you can count or weigh each day will do: a floating water plant, a jar of yeast, a culture of anything that multiplies. Count it day by day, plot the count on a logarithmic axis, and read the doubling time off the straight part of the climb.

::: lab lab:f1-12-doubling-time (Measure a doubling time) {kind=home kit=kitchen hazard=0 minutes=15 replicates=2 control="run a second jar in the same spot and check that the two doubling times agree to within about a fifth" people=none}
*Question.* How long does a growing population take to double, and how steady is the doubling time while food and room are plentiful?

*Your prediction.* Before you start, guess the doubling time of your chosen population in days, and guess how many days until it fills its container. Write both down.

::: safety
There is little physical hazard in this lab. Keep the jar out of reach of small children, wash your hands after you handle pond water or yeast, and pour the spent water down the drain, not into a pond or stream, so you do not move a plant or a microbe between waters.
:::

*You need.* A clear jar or bowl, water, and a small living population you can count or trace each day. Duckweed, the tiny floating plant of ponds, works well: start with a few fronds in a bowl of water on a light windowsill and count the fronds each day. A packet of baker's yeast in sugar water, with the depth of froth marked each hour, works faster.

*Steps.*

1. Start with a small, counted amount: a few duckweed fronds, or a marked level of yeast froth.
2. Each day, or each hour for yeast, count the fronds or mark the level. Write the number and the time.
3. Keep food and room plentiful: do not crowd the jar, and top up the water or sugar as needed.
4. Plot the count against time on a logarithmic axis. Read the doubling time off the straight part: the time for the count to go from any value to twice that value.

*Analysis.* On a logarithmic axis the early growth is a straight line, and the doubling time is the time to climb by one doubling. Duckweed on a bright sill doubles in about two to four days; yeast in warm sugar water in about two hours. Your two jars give an honest range.

*What could be wrong.* If you crowd the jar at the start, the population is already near its ceiling and never shows the free doubling; start sparse. If the light or warmth is low, growth is slow and the doubling time is long but still real. A count that stops climbing has hit the carrying capacity of @sec:why-it-never-happens, so read the doubling time from the early, straight part only.

*Next.* Watch the curve bend. After some days the duckweed covers the surface and the count levels off: you have drawn the logistic curve of @sec:why-it-never-happens with your own plant. Mark the day the bend begins and the final count, the carrying capacity of your jar.
:::

The doubling times of living things run across a wide range, and @fig:f1-12-doubling-times sets a few side by side on a logarithmic axis. *E. coli* in rich food sits at the fast end, about 20 minutes. Baker's yeast takes about 90 minutes. A human cell grown in a dish takes about a day. Duckweed on a sill takes a few days. And the number of people on Earth, through the twentieth century, doubled only about every 40 years. The range from a bacterium to a human population is about a million-fold in doubling time, yet every one of them is exponential growth with the same arithmetic, read at a different pace.

::: figure fig:f1-12-doubling-times {fig=f1-12-doubling-times width=0.85 alt="A chart with a logarithmic axis of doubling time, running from about ten minutes to about one hundred years, marked at an hour, a day, a year. Five bars, each a living population. E. coli in rich food is shortest at about twenty minutes. Baker's yeast at about ninety minutes. A human cell in a dish at about one day. Duckweed on a windowsill at about three days. The human population of the twentieth century longest at about forty years. The bars span more than a millionfold in time, which shows that the same doubling arithmetic runs at paces from minutes to decades."}
Doubling times on a logarithmic axis, from a bacterium to the human population. The range is more than a millionfold, from 20 minutes for *E. coli* in rich food to about 40 years for the number of people in the last century. The arithmetic of doubling is the same at every pace; only the clock changes. Bacterial and cell rates from [@milo2015]; the method of reading a rate from a growth curve from [@monod1949].
:::

::: check chk:f1-12-td-and-r
Write the formula that links the doubling time $t_d$ and the growth rate $r$. Use it to find the growth rate of a human cell culture with a doubling time of one day, in units of per day.
:::

::: check chk:f1-12-measure
Outline how you would measure a doubling time from daily counts of a growing population. Why do you read the doubling time off the straight part of the curve on a logarithmic axis, and not off the later, flatter part?
:::
