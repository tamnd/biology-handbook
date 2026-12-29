---
title: Solutions
---

## Are you ready?

::: answer chk:f5-12-ready
1. Where as much is lost as is made: at the number made in one unit of time divided by the rate of loss for each one.
2. The mean tells where the counts lie, and the standard deviation tells how far a typical count is from the mean.
3. A share $e^{-1}$, about 0.37.
4. Multiply the chances: $1/2 \times 1/2 = 1/4$.
5. All that the question does not need. The fault would be not to say what was left out.
:::

## Check yourself

::: answer chk:f5-12-one-colour
How the noise splits. A total of 0.37 can come from the whole cell, from luck at the gene, or from both. It takes a second colour in the same cell to tell.
:::

::: answer chk:f5-12-equal-cells
On the sloping line, spread along it. The own part is near zero, because the two genes agree in each cell.
:::

::: answer chk:f5-12-chance-of-a-minute
"Rate times time" is a chance for a short time only. In 5 minutes the *expected number* of messages is 2, and the chance to make at least one is $1 - e^{-2} = 0.86$.
:::

::: answer chk:f5-12-at-rest-but-moving
Probably not. It hops all the time. "At rest" speaks about the crowd: the share of the cells with each count no longer changes.
:::

::: answer chk:f5-12-hundred-times
Both by a factor of 10. The standard deviation grows from 2 to 20, and the relative spread falls from 0.5 to 0.05.
:::

::: answer chk:f5-12-zero-rate
Each step is a step down: 3, 2, 1, 0. Then the total rate is 0, and step 1 stops the run. Without this test the program would divide by zero.
:::

::: answer chk:f5-12-equal-rates
By the formula each of them dies out for certain one day. With 5 animals this can happen within a few lifetimes. With 5,000 it takes so long that fire, disease or a change of the place matters more.
:::

::: answer chk:f5-12-two-islands
By the formula the plans are equal: $q^{10}$ on one island, and $q^5 \times q^5 = q^{10}$ on two. The formula leaves out the luck that all birds of an island share. A fire would end the first plan, but only half of the second. So two islands are safer, as long as five birds find mates.
:::

::: answer chk:f5-12-lab-visitor
The mean of the six is $40/6 = 6.7$. All beans had the same coin. The colonies without luck are no longer there to be counted.
:::

::: answer chk:f5-12-mean-of-jackpots
None of them. The counts are 0 to 6 or 35 and more, so the mean describes no single culture.
:::

::: answer chk:f5-12-recall
1. The change of a number by the luck of single births and deaths, when each individual has the same chances.
2. The chance is $k\,dt$ for a step up and $g\,n\,dt$ for a step down.
3. They are equal.
4. A share $e^{-m}$, where $m$ is the mean.
5. When the next step comes, and which step it is.
6. As $d/b$ to the power of the number at the start, if $b$ is larger than $d$.
7. Both colours change together when the whole cell differs, and each by itself when the single gene has luck.
8. An early mutant has time to double many times, and early mutations are rare.
9. Where the number made in one unit of time equals the number lost in it.
10. How fast a quantity changes, given what is there now.
11. The per-head growth rate falls, and at the upper limit it is zero.
:::

## Problems

::: answer exr:f5-12-one-row
3 messages; 1.6 in one minute; 0.375; 0.625 minutes.
:::

::: solution exr:f5-12-one-row
1. $m = k/g = 0.6/0.2 = 3$.
2. $a = 0.6 + 0.2 \times 5 = 1.6$ in one minute.
3. $0.6/1.6 = 0.375$. The count is above the mean, so a step down is more likely.
4. $1/1.6 = 0.625$ minutes, about 38 seconds.
:::

::: answer exr:f5-12-empty-cells
0.050; 0.224; about 50,000; it is true on average only.
:::

::: solution exr:f5-12-empty-cells
1. $e^{-3} = 0.050$.
2. $p(3) = 3^3/3! \times e^{-3} = 4.5 \times 0.0498 = 0.224$.
3. $0.0498 \times 1{,}000{,}000$ is about 50,000 cells.
4. It holds for most cells at one moment. Thousands of others have no repressor, and in these the gene is open.
:::

::: answer exr:f5-12-read-the-dots
The steady genes; 98 and 9.2; about 3.3.
:::

::: solution exr:f5-12-read-the-dots
1. The filled dots, *MDN1*, *PRP8* and *KAP104*, lie near 1.
2. The variance is $9.9^2 = 98$, and $98/10.6 = 9.2$.
3. The variance would be 10.6 and the standard deviation $\sqrt{10.6} = 3.3$, a third of the measured one.
:::

::: answer exr:f5-12-which-model
Smooth; chance; chance; smooth.
:::

::: solution exr:f5-12-which-model
1. A spoon of sugar has more than $10^{21}$ molecules, and their luck cancels.
2. With 7 animals each birth and death counts, and zero is near.
3. One traveller infects nobody, one person or several, and the chain may end by itself.
4. The number in the whole town is large. For one street it would still be chance.
:::

::: answer exr:f5-12-same-steps
Two histories are what the method should give. Test it on a case with a known answer.
:::

::: solution exr:f5-12-same-steps
The method draws one possible history each time. Equal runs would be the sign of a fault, unless the same random numbers were used again. For a test, run many cells with constant $k$ and $g$ until they are at rest. The mean and the variance must both come near $k/g$.
:::

::: answer exr:f5-12-play-three-rounds
Times 0.69, 3.91 and 4.14 years; counts 1, 2 and 1; share of births 0.6.
:::

::: solution exr:f5-12-play-three-rounds
1. The total rate is $0.3\,n + 0.2\,n = 0.5\,n$. The times are added before they are rounded.

| Females | Total rate | Wait (years) | Time (years) | Step |
| --- | --- | --- | --- | --- |
| 2 | 1.0 | 0.69 | 0.69 | death, to 1 |
| 1 | 0.5 | 3.22 | 3.91 | birth, to 2 |
| 2 | 1.0 | 0.22 | 4.14 | death, to 1 |

2. $0.3\,n/(0.5\,n) = 0.6$. The count cancels.
3. At 0 females. The method stops, and the flock is lost.
:::

::: answer exr:f5-12-founders-needed
0.67; 12 females; 67 females; bad luck that all birds share.
:::

::: solution exr:f5-12-founders-needed
1. $q = 0.20/0.30 = 0.67$.
2. We need $0.667^{n_0} < 0.01$, so $n_0 > \ln 0.01/\ln 0.667 = 11.4$. That is 12 females.
3. $q = 0.28/0.30 = 0.933$, and $\ln 0.01/\ln 0.933 = 66.7$. That is 67 females.
4. A storm or a disease that meets all birds at once. The formula also takes for granted that each female finds a mate.
:::

::: answer exr:f5-12-balance-of-noise
Totals 0.41 and 0.117; own part 0.36 and 0.29 of the square; 0.044 expected.
:::

::: solution exr:f5-12-balance-of-noise
1. $\sqrt{0.25^2 + 0.33^2} = 0.41$ and $\sqrt{0.063^2 + 0.098^2} = 0.117$.
2. $0.0625/0.1714 = 0.36$ and $0.0040/0.0136 = 0.29$.
3. $0.25/\sqrt{33} = 0.044$. The measured part fell less. The protein need not grow in step with the number of independent events, because each message is read many times and messages can come in bursts.
:::

::: answer exr:f5-12-wait-and-see
0.5, 0.83 and 0.96. In the end the chance is 1, while the mean stays level.
:::

::: solution exr:f5-12-wait-and-see
1. In the first short time $dt$ the individual dies with chance $b\,dt$. With chance $b\,dt$ there are two lines, and both end with the chance $q^2$. Otherwise the chance is still $q$. So the new chance is $b\,dt + b\,dt\,q^2 + (1 - 2b\,dt)\,q$, which differs from $q$ by $b\,dt\,(1 - 2q + q^2)$. Divide by $dt$.
2. At $t = 0$ it is 0. Its derivative is $b/(1 + bt)^2$. And $1 - q = 1/(1 + bt)$, so $b\,(1 - q)^2$ is the same.
3. $b t$ is 1, 5 and 25, so $q$ is $1/2 = 0.5$, $5/6 = 0.83$ and $25/26 = 0.96$.
4. The chance goes to 1, and the mean stays at 1. The few lines that are left are then large.
:::

::: answer exr:f5-12-judge-the-headline
The means of small schools scatter more and fill both ends of the list.
:::

::: solution exr:f5-12-judge-the-headline
1. The spread of a mean falls with the root of the number of pupils. So a small school is further from the middle by luck, in both directions.
2. Compare the mean over *all* small schools with the mean over all large ones. Or look whether the same small schools are at the top in the next year.
3. In the lab: whoever looks at the largest colony only will praise its beans.
:::

::: answer exr:f5-12-design-two-colours
Two colours behind copies of one promoter; dots on the sloping line; the same cell photographed twice.
:::

::: solution exr:f5-12-design-two-colours
1. Put the gene for each colour behind a copy of the promoter of the gene in question. Measure both colours in each of a few hundred cells of one leaf.
2. Both colours go up and down together, so the dots lie along the sloping line.
3. Photograph the same cells twice in the same colour. Any width of that cloud comes from the camera. A plant without the two genes shows how much the leaf glows by itself.
:::

::: answer exr:f5-12-samples-and-cultures
Table A: 4, 1.7 and 0.43. Table B: 4, 54 and 13.5, with bunches.
:::

::: solution exr:f5-12-samples-and-cultures
1. Both tables have the mean 4. The squares of the gaps add up to 12 and to 378, so the variances are $12/7 = 1.7$ and $378/7 = 54$. The ratios are 0.43 and 13.5.
2. Table A. With eight counts only, a ratio of 0.43 comes up by luck now and then.
3. A parent plant with one changed copy of a gene passes it to many of its seeds. The seedlings of one pod are not independent of each other.
:::

::: hint exr:f5-12-bursts
Bursts add $k B$ on average in one unit of time. For the square, multiply each change by its rate and take the mean.
:::

::: answer exr:f5-12-bursts
1. $d\langle n \rangle/dt = k B - g\langle n \rangle$, so at rest $\langle n \rangle = k B/g$.
2. $d\langle n^2 \rangle/dt = k\,(2 B \langle n \rangle + B^2) + g\,(\langle n \rangle - 2 \langle n^2 \rangle)$.
3. Set this to zero, with $M$ for the mean and $k B/g = M$. Then $\langle n^2 \rangle = M^2 + M B/2 + M/2$, so the variance is $M\,(B + 1)/2$. For $B = 1$ the ratio is 1, the Poisson case.
4. The ratio 40 gives $B = 79$. Real bursts differ in size, and the cells also differ as a whole. Both make the ratio larger.
:::

::: hint exr:f5-12-upper-limit
From 2 females the only step is a death, and its mean wait is one over its rate. From 1 female wait first for any step, then go on from where it leads.
:::

::: answer exr:f5-12-upper-limit
1. With 2 females the total rate is $2d$, so the mean wait is $1/(2d)$. After it there is 1 female.
2. $T_1 = 1/(b+d) + b\,T_2/(b+d)$. Put in $T_2$ and solve: $T_1 = 1/d + b/(2 d^2)$, and $T_2 = T_1 + 1/(2d)$.
3. $T_1 = 4.26 + 2.58 = 6.8$ years.
4. With a limit the flock ends for certain. For room for 100 the mean time is tens of millions of years with these rates, so a bad year for all birds is much more likely to be the end.
:::

::: hint exr:f5-12-project-program
Play one cell after the other, and take the count that is there when the clock passes 60 minutes.
:::

::: answer exr:f5-12-project-program
1. The bars form a hill with its top at 3 and 4.
2. The mean and the variance are both near 4, within about 0.2 and 0.4. The share of empty cells is near 0.018.
3. No. The variance falls to about half of the mean, near 2.0 with a mean near 3.7. The loss grows faster than the count and pulls high counts down sooner.
4. They name the program and its version, the rates with the start value and the time, and the number that starts the random numbers.
:::
