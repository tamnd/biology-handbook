---
title: Solutions
---

## Are you ready?

::: answer chk:f1-12-ready
1. $2^{10} = 1024$, close to $10^3$, a thousand.
2. Exponential growth.
3. Three doublings in an hour, and $72$ in a day.
4. $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
5. $\ln 2 \approx 0.69$.
:::

## Check yourself

::: answer chk:f1-12-the-question
The two-day question asks how long one *E. coli* cell, doubling freely, would take to grow a mass of cells as heavy as the Earth. The number that drives it is the doubling time of about 20 minutes, which is three doublings an hour.
:::

::: answer chk:f1-12-adding-vs-doubling
Crossing a huge gap feels slow because the mind counts by adding, and equal added steps do take a long time to cross a wide gap. For doubling the feeling is wrong, because each step is a multiplication that covers as much ground as everything before it, so the gap falls away in a rush rather than step by step.
:::

::: answer chk:f1-12-two-to-the-n
A starting number is multiplied by $2^n$ after $n$ doublings. After 10 doublings one cell becomes $2^{10} = 1024$ cells, near $10^3$, a thousand. After 20 doublings it becomes $2^{20} \approx 1.05 \times 10^6$, near $10^6$, a million.
:::

::: answer chk:f1-12-doubling-time
A doubling time is the time a growing quantity needs to double. For *E. coli* in rich food it is about 20 minutes. In six hours there are $n = \qty{360}{min} / \qty{20}{min} = 18$ doublings.
:::

::: answer chk:f1-12-132
You divide the mass of the Earth, about $\qty{6e24}{kg}$, by the mass of one bacterium, about $\qty{1e-15}{kg}$, to get a gap of $6 \times 10^{39}$. You turn that gap into a count of doublings with the base-two logarithm: $n = \log_2(6 \times 10^{39}) = 39.8 / 0.301 \approx 132$.
:::

::: answer chk:f1-12-44-hours
$t = 132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h}$, about 1.8 days. Most of the final mass appears in the last stretch because each doubling adds as much mass as everything grown before it, so the clump is still tiny next to the Earth for most of the climb and then leaps to the full size in the last few doublings.
:::

::: answer chk:f1-12-why-not
The three limits are food, waste and space. The one with a clear number is food, read through the flask: a one-litre flask of rich food holds about $10^{12}$ cells when full, which is about 40 doublings from a single cell, so a flask runs out after about 40 doublings, not 132.
:::

::: answer chk:f1-12-logistic
Real growth has three acts: a free exponential rise while food is plentiful, a bend as food thins and waste gathers, and a flat top where births balance deaths. The carrying capacity is the ceiling number the flask can hold. The logistic curve follows the exponential rise at first and then levels off at the carrying capacity, while the exponential curve of the opening question never levels and runs off to infinity.
:::

::: answer chk:f1-12-td-and-r
$t_d = \ln 2 / r$, so $r = \ln 2 / t_d$. For a human cell culture with $t_d = \qty{1}{d}$, the rate is $r = 0.69 / \qty{1}{d} \approx \qty{0.69}{d^{-1}}$.
:::

::: answer chk:f1-12-measure
Count the population at equal times, plot the count on a logarithmic axis, and read the doubling time as the time for the count to climb by one doubling on the straight part. You read it off the straight early part because that is where food and room are plentiful and the growth is freely exponential. The later, flatter part is the logistic bend, where the limits have begun to slow the growth, so it no longer shows the true free rate.
:::

::: answer chk:f1-12-pond
The pond was half covered on day 29 and a quarter covered on day 28, because the cover doubles each day, so it went from half to full in the last day. The puzzle exposes the first wrong idea, that doubling is slow: the pond looks almost clear for most of the month and then chokes in the last day or two.
:::

::: answer chk:f1-12-head-start
A thousand cells is about $2^{10}$, so starting from a thousand instead of one is like starting 10 doublings along, which saves only 10 of the 132 doublings. A head start is worth little in exponential growth, because the number of doublings to the finish depends on the gap to be crossed, not on where you start, and even a large head start is only a few doublings.
:::

## Recall

::: answer chk:f1-12-recall
1. By $2^n$.
2. About 20 minutes in rich food, which is three doublings an hour and 72 in a day.
3. About 132 doublings, from $2^n = \qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
4. $132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h}$, under two days.
5. Food, waste and space.
6. About 40 doublings, because a one-litre flask holds about $10^{12} \approx 2^{40}$ cells.
7. $t_d = \ln 2 / r$.
8. $r = 0.69 / \qty{0.33}{h} \approx \qty{2.1}{h^{-1}}$, about twice itself an hour.
9. Exponential growth never levels and runs off to infinity; logistic growth follows it at first and then bends to a flat top at the carrying capacity.
10. Day 29, because the cover doubles each day and so goes from half to full in the last day.
:::

## Problems

::: answer exr:f1-12-doublings-rule
1. About $10^3$. 2. About $10^9$. 3. 64 cells.
:::

::: solution exr:f1-12-doublings-rule
1. $2^{10} = 1024 \approx 10^3$.
2. $2^{30} = (2^{10})^3 \approx (10^3)^3 = 10^9$.
3. Two hours is $\qty{120}{min} / \qty{20}{min} = 6$ doublings, so $2^6 = 64$ cells.
:::

::: answer exr:f1-12-day-count
1. 3 doublings. 2. 72 doublings. 3. About $10^{22}$.
:::

::: solution exr:f1-12-day-count
1. $\qty{60}{min} / \qty{20}{min} = 3$ doublings in an hour.
2. $\qty{1440}{min} / \qty{20}{min} = 72$ doublings in a day.
3. $2^{72} = (2^{10})^{7.2} \approx (10^3)^{7.2} = 10^{21.6}$, so about $5 \times 10^{21}$, near $10^{22}$.
:::

::: answer exr:f1-12-true-false
1. False. 2. False. 3. True. 4. False.
:::

::: solution exr:f1-12-true-false
1. False: a gap of forty powers of ten is crossed in about 132 doublings.
2. False: exponential growth always meets a ceiling of food, waste or room, and bends into the logistic curve.
3. True: a fixed factor in a fixed time is exponential growth, however slow.
4. False: a million cells is about 20 doublings, so it saves about 20 of 132 doublings, a small part of the time, not half.
:::

::: answer exr:f1-12-ten-blocks
1. About $10^6$. 2. About $10^{12}$. 3. About 40 doublings.
:::

::: solution exr:f1-12-ten-blocks
1. $2^{20} = (2^{10})^2 \approx (10^3)^2 = 10^6$.
2. $2^{40} = (2^{10})^4 \approx (10^3)^4 = 10^{12}$.
3. A factor of $10^{12}$ is four blocks of ten doublings, so about 40 doublings.
:::

::: answer exr:f1-12-earth-mass
1. $6 \times 10^{39}$. 2. About 132. 3. About 44 hours, under 2 days.
:::

::: solution exr:f1-12-earth-mass
1. $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
2. $n = \log_2(6 \times 10^{39}) = 39.8 / 0.301 \approx 132$ doublings.
3. $132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h} \approx 1.8$ days.
:::

::: answer exr:f1-12-flask
1. $10^{12}$ cells. 2. About 40 doublings. 3. About 13 hours, short by about 92 doublings.
:::

::: solution exr:f1-12-flask
1. $\qty{1e9}{} \text{ cells/mL} \times \qty{1000}{mL} = 10^{12}$ cells.
2. $n = \log_2 10^{12} \approx 40$, because $2^{40} \approx 10^{12}$.
3. $40 \times \qty{20}{min} = \qty{800}{min} \approx \qty{13}{h}$, which is $132 - 40 = 92$ doublings short of the Earth.
:::

::: answer exr:f1-12-td-to-r
1. About $\qty{2.1}{h^{-1}}$. 2. About $\qty{0.69}{d^{-1}}$. 3. About 1.4 hours.
:::

::: solution exr:f1-12-td-to-r
1. $r = \ln 2 / t_d = 0.69 / \qty{0.33}{h} \approx \qty{2.1}{h^{-1}}$.
2. $r = 0.69 / \qty{1}{d} \approx \qty{0.69}{d^{-1}}$.
3. $t_d = \ln 2 / r = 0.69 / \qty{0.5}{h^{-1}} \approx \qty{1.4}{h}$.
:::

::: answer exr:f1-12-r-to-td
1. About 30 minutes, and about 2 hours. 2. About 4 times. 3. The condition, the food and warmth, is what a rate means nothing without.
:::

::: solution exr:f1-12-r-to-td
1. $t_d = 0.69 / \qty{1.4}{h^{-1}} \approx \qty{0.49}{h} \approx \qty{30}{min}$, and $t_d = 0.69 / \qty{0.35}{h^{-1}} \approx \qty{2.0}{h}$.
2. $\qty{1.4}{h^{-1}} / \qty{0.35}{h^{-1}} = 4$.
3. The rate by itself is a bare number; the condition tells you in which food and at what warmth it was measured, without which it cannot be compared or used.
:::

::: answer exr:f1-12-pond
1. Day 29. 2. Day 28. 3. About 26 of the 30 days.
:::

::: solution exr:f1-12-pond
1. The cover doubles each day, so half covered became fully covered in one day: day 29.
2. A day before that, day 28, the cover was a quarter.
3. The cover is less than a tenth when it has more than about 3.3 doublings to go, which is up to about day 26, so for about 26 of the 30 days the pond looks less than a tenth covered.
:::

::: answer exr:f1-12-head-start
1. About 10 doublings. 2. About 20 doublings. 3. The finish depends on the gap, not the start, so a few saved doublings barely move it.
:::

::: solution exr:f1-12-head-start
1. $1000 \approx 2^{10}$, so a thousand-cell head start saves about 10 doublings.
2. A million is $10^6 \approx 2^{20}$, so it saves about 20 doublings.
3. The number of doublings to the finish is set by the mass gap to be crossed, not by the starting number, so even a million-cell head start removes only about 20 of 132 doublings and the finish comes at nearly the same time.
:::

::: answer exr:f1-12-smooth
1. About $4 \times 10^8$ cells. 2. About 8.7 doublings, a factor of about 400. 3. Yes.
:::

::: solution exr:f1-12-smooth
1. $N = \qty{1e6}{} \times e^{2 \times 3} = \qty{1e6}{} \times e^{6} \approx \qty{1e6}{} \times 403 \approx 4 \times 10^8$.
2. Doublings in 3 hours: $n = r t / \ln 2 = 6 / 0.69 \approx 8.7$, a factor of $2^{8.7} \approx 400$, so $\qty{1e6}{} \times 400 = 4 \times 10^8$.
3. The two agree to one figure, about $4 \times 10^8$, as they must, since the two forms describe the same growth.
:::

::: answer exr:f1-12-coin
1. About £5. 2. About £5 million. 3. The last few days add more than all before because each doubling adds as much as the whole value so far.
:::

::: solution exr:f1-12-coin
1. On day 10 the penny has doubled 9 times: $2^9 = 512$ pence, about £5.
2. On day 30 it has doubled 29 times: $2^{29} \approx 5.4 \times 10^8$ pence, about £5 million.
3. Each doubling adds as much as the whole value built so far, so the last day by itself adds about half the final total, and the last few days add more than the whole month before them.
:::

::: hint exr:f1-12-radius
Volume grows with the number of cells, and radius grows with the cube root of volume, so each mass doubling multiplies the radius by $2^{1/3}$. For the size after 40 doublings, find the total volume as $2^{40}$ cells of about $\qty{1}{\micro m^3}$ each, then take the cube root of three-quarters of that over pi.
:::

::: answer exr:f1-12-radius
1. By $2^{1/3} \approx 1.26$. 2. The inside starves because the cells there use food faster than it can diffuse in across the thick outer layers. 3. About \qty{6}{mm}, far thicker than diffusion can feed.
:::

::: solution exr:f1-12-radius
1. The volume grows with the number of cells, and the radius with the cube root of the volume, so each doubling of mass multiplies the radius by $2^{1/3} \approx 1.26$.
2. Diffusion feeds only a thin outer shell, about $\qty{100}{\micro m}$ by the result of Chapter 8. In a larger ball the cells at the centre use their food faster than diffusion can bring more in across the outer layers, so the middle starves even while food sits at the edge, which is one of the space limits of @sec:why-it-never-happens.
3. After 40 doublings the volume is about $2^{40} \times \qty{1}{\micro m^3} \approx \qty{1e12}{\micro m^3}$, so the radius is about $(3 \times \qty{1e12}{\micro m^3} / 4\pi)^{1/3} \approx \qty{6000}{\micro m} = \qty{6}{mm}$. This is about sixty times the $\qty{100}{\micro m}$ that diffusion can feed, so the clump has long since starved at its centre.
:::

::: hint exr:f1-12-doubling-time
Plot the count on a logarithmic axis and use only the straight early part to read the doubling time, the time for the count to go from any value to twice that value. Keep both jars sparse at the start so they show the free rise.
:::

::: answer exr:f1-12-doubling-time
A sample result: duckweed counted as 4, 7, 12, 22, 40, 70 fronds on six days gives a straight climb with a doubling time of about 1.6 days, and a second jar gives about 2.1 days, an honest range of roughly 1.5 to 2 days. The curve begins to bend at about day 9, when the surface is crowded, and levels off near 300 fronds. The bend shows the limits of food and room starting to bite, and the final count of about 300 fronds is the carrying capacity of the jar.
:::

::: hint exr:f1-12-world
Find the growth factor first, turn it into a count of doublings with base two, then divide the span of years by that number of doublings to get an average doubling time.
:::

::: answer exr:f1-12-world
1. $\qty{8e9}{} / \qty{1e9}{} = 8$.
2. $8 = 2^3$, so about 3 doublings over $2023 - 1800 = 223$ years, an average doubling time of about $223 / 3 \approx 74$ years.
3. This cannot go on because the Earth has a carrying capacity set by food, water and room, the same food limit of @sec:why-it-never-happens, so the growth must bend into a logistic curve and level off, as the slowing rate of the last decades already shows.
:::
