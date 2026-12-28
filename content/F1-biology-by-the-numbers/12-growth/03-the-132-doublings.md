---
title: The 132 doublings
---

Now turn the arithmetic on the question. One cell is to grow, by doubling, until the mass of cells matches the mass of the Earth. The question is how many doublings that takes, and then how long.

The number of doublings follows from the rule $N = N_0 \, 2^n$, read for mass instead of count. One cell has a mass of about $m_0 = 10^{-15}$ kilograms. The Earth has a mass of about $M = 6 \times 10^{24}$ kilograms [@milo2015]. After $n$ doublings the mass is $m_0 \, 2^n$, and you want this to reach $M$, so

$$ 2^n = \frac{M}{m_0} = \frac{6 \times 10^{24}}{10^{-15}} = 6 \times 10^{39}. $$

The gap to cross is a factor of $6 \times 10^{39}$. To turn that into doublings, count in blocks of ten. Ten doublings give a factor of about a thousand, so each block of ten covers three powers of ten. The gap is about 39.8 powers of ten, which is about 13 blocks of ten doublings, so around 130 doublings. The exact figure uses the logarithm.

::: estimate est:f1-12-earth-doublings (How many doublings to the mass of the Earth?)
The mass after $n$ doublings reaches the mass of the Earth when $2^n = M / m_0 = 6 \times 10^{39}$. Take the logarithm to base two:

$$ n = \log_2\!\left(6 \times 10^{39}\right) = \frac{\log_{10}\!\left(6 \times 10^{39}\right)}{\log_{10} 2} = \frac{39.8}{0.301} \approx 132. $$

So 132 doublings take a single bacterium from one cell to the mass of the whole Earth. The gap looked unthinkable, forty powers of ten, yet doubling crosses it in 132 steps.
:::

That 132 is the heart of the chapter, and it rewards a second look. Forty powers of ten, the factor between a bacterium and a planet, feels like a distance that no amount of patience could cover. Yet doubling crosses it in 132 steps, because each step is not an addition but a multiplication, and multiplication eats powers of ten in blocks. The gap is wide only on a straight scale. Counted in doublings, which is the honest way to count multiplying growth, the Earth is a mere 132 steps from a single cell.

Now the time. Each doubling is one doubling time, 20 minutes, so 132 doublings take

$$ t = n \, t_d = 132 \times \qty{20}{min} = \qty{2640}{min}. $$

::: estimate est:f1-12-earth-time (How long is 132 doublings?)
At 20 minutes a doubling, 132 doublings take

$$ t = 132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h} \approx 1.8 \text{ days}. $$

So a single bacterium, doubling every 20 minutes with no check, would make a mass of cells as heavy as the Earth in about 44 hours, under two days. The absurd-sounding answer to the two-day question is yes.
:::

@fig:f1-12-doublings-to-earth draws the climb. The mass axis is logarithmic, so each block of ten doublings lifts the line by the same height, a factor of about a thousand, and the climb is a straight line. Familiar masses mark the way: a grain of sand, a gram, a person, a mountain, the Earth. After 30 doublings, or 10 hours, the clump has the mass of a grain of sand. By 40 doublings it is about a gram, the mass of a small coin, after more than half a day of growth. Then the rest arrives in a rush: from a gram to the Earth is the last 92 doublings, under a day and a half. Most of the mass comes at the end, because each doubling adds as much mass as everything grown so far.

::: figure fig:f1-12-doublings-to-earth {fig=f1-12-doublings-to-earth width=0.9 alt="A chart with the number of doublings from zero to one hundred and thirty-two on the horizontal axis and the mass of the clump in kilograms on a logarithmic vertical axis, from ten to the minus fifteen up to ten to the twenty-five. A straight line climbs steadily from bottom left to top right. Points on the line are marked: one cell at zero doublings, a grain of sand at thirty, a gram at forty, a person at about fifty-six, a mountain at a hundred, and the Earth at a hundred and thirty-two. The straight climb on the logarithmic axis shows that each block of doublings multiplies the mass by the same factor."}
The mass of a clump that starts as one cell and doubles without a check. On a logarithmic axis the growth is a straight line, from one cell at $10^{-15}$ kilograms to the Earth at $6 \times 10^{24}$ kilograms after 132 doublings. At 20 minutes a doubling, the whole climb takes 44 hours.
:::

The size of the result is worth one more comparison, because 44 hours is so short. A human takes about nine months to grow one baby from one cell, and that baby is a few kilograms. The same 44 hours that would, on paper, grow a bacterium to the mass of the Earth would not take a human embryo past a small cluster of cells. The difference is the doubling time and nothing else: 20 minutes against about a day. Shorten the doubling time and the runaway comes sooner; that one number sets the whole pace, as @sec:doubling-time-and-rate makes exact.

So the arithmetic is settled and the answer stands: yes, in under two days, on paper. The words on paper carry the weight, because no bacterium has ever done this, and none ever will. @sec:why-it-never-happens is about the gap between the paper and the world, and it is as instructive as the sum itself.

::: check chk:f1-12-132
Show that reaching the mass of the Earth from one bacterium takes about 132 doublings. What two numbers do you divide to get the mass gap, and how do you turn that gap into a count of doublings?
:::

::: check chk:f1-12-44-hours
Turn 132 doublings into a time at a 20-minute doubling time. Why does most of the final mass appear in the last stretch of the climb rather than spread evenly across it?
:::
