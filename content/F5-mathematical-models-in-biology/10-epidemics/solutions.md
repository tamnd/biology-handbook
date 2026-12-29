---
title: Solutions
---

## Are you ready?

::: answer chk:f5-10-ready
1. $\ln 2/0.25 = 2.8$ days.
2. A box is a state variable, a number that the model follows. An arrow is a flow that takes from one box and gives to the next.
3. Four days: the mean stay is one divided by the share per day.
4. The function has its largest value on that day.
5. $x = e^{-2} = 0.135$.
:::

## Check yourself

::: answer chk:f5-10-next-row
New cases: $0.5 \times 950.6 \times 29.2/1000 = 13.9$. Recovered: $0.25 \times 29.2 = 7.3$. So $S = 936.7$, $I = 35.8$ and $R = 27.5$. The sum is 1,000.
:::

::: answer chk:f5-10-missing-arrow
An arrow from $R$ to $S$. It leaves the recovered and enters the susceptible.
:::

::: answer chk:f5-10-which-grows
$R_0 = 0.3/0.1 = 3$, and the threshold is $600/3 = 200$. With 250 susceptible people the number of ill people grows. With 150 it falls.
:::

::: answer chk:f5-10-two-ways
Fewer meetings, for example smaller groups or closed classes, make $\beta$ smaller. Ill people who stay at home sooner make the time shorter in which they infect others, so $\gamma$ becomes larger. Either can take $\beta/\gamma$ below 1.
:::

::: answer chk:f5-10-after-the-peak
$10000/4 = 2500$ are susceptible at the peak. The other 7,500 are infected or were infected. In the end $z = 0.98$, so 9,800 will have been infected, and about three quarters of all infections are over at the peak. For $R_0 = 2$ it is less than two thirds.
:::

::: answer chk:f5-10-read-the-plane
At the top of a path $I$ does not change, so $\mathrm{d}I/\mathrm{d}t = 0$. With $I$ above 0 this needs $\beta S/N = \gamma$, and so $S = N/R_0$. That is the dashed line.
:::

::: answer chk:f5-10-why-left
In the model all people are alike. The 200 were as easy to infect as the others. They are left because the ill people recovered before they met them. *Who* is left is a matter of luck.
:::

::: answer chk:f5-10-lab-days
Step 2: $1559/512 = 3.0$ days in bed for each boy. Step 3: 0.68, 0.53, 0.43, 0.48, 0.29. The factors get smaller, and four of the five are below 0.63. Even without one new case the model could not empty the beds so fast. So step 3 speaks against the rule that a fixed share recovers each day: most boys were in bed for about the same time.
:::

::: answer chk:f5-10-second-number
One more day lies on the same curve, and two rates were chosen to fit that curve. The count of 512 was not used in the fit, and it counts something else. A test must be able to fail.
:::

::: answer chk:f5-10-share-needed
$1 - 1/4 = 0.75$ must be immune. $0.75/0.9 = 0.83$ must be vaccinated.
:::

::: answer chk:f5-10-not-wasted
No. At 0.4 the solid curve is at 0.19, so about 19 percent of the town are infected in place of 80. Below the threshold each part of the way counts.
:::

::: answer chk:f5-10-mouse-or-tiger
Two examples. "Infects at once" is a mouse here: a silent stage leaves the final size as it is. "Nobody changes what they do" is a tiger: if ill pupils stay at home, $R_0$ falls and the final size with it.
:::

## Recall

::: answer chk:f5-10-recall
1. $\mathrm{d}S/\mathrm{d}t = -\beta S I/N$: the susceptible lose the new cases. $\mathrm{d}I/\mathrm{d}t = \beta S I/N - \gamma I$: the infected gain them and lose the recovered. $\mathrm{d}R/\mathrm{d}t = \gamma I$: the recovered gain them.
2. $N/R_0$ susceptible people. Take $I$ out of the two terms and ask when the bracket is above 0.
3. Each makes one new case on average.
4. $S$ is its start value times $e^{-R_0 R/N}$, and $R$ is never more than $N$.
5. Put a guess into $1 - e^{-R_0 z}$, use the result as the next guess, and stop when it settles.
6. The quick rise and fall of the boys in bed, which needs $R_0$ near 4, and the 512 boys ever ill, which needs 1.66.
7. $1 - 1/5 = 0.8$.
8. Ten doublings: a factor of 1,024.
9. A statement that the model takes as true without a test. A missing arrow says that nobody makes this move.
10. $e^{-1} = 0.37$.
:::

## Problems

::: answer exr:f5-10-read-boxes
1. The silent stage. 2. No. 3. It gains from $E$ and loses to $R$.
:::

::: solution exr:f5-10-read-boxes
$E$ holds people who have caught the disease and cannot pass it on yet. The dashed arrow, the influence on new cases, comes from $I$ only, so nobody in $E$ infects others.
:::

::: answer exr:f5-10-first-numbers
Five days; $R_0 = 3$; 400 people; 1.7 days.
:::

::: solution exr:f5-10-first-numbers
$1/0.2 = 5$ and $0.6/0.2 = 3$. The threshold is $1200/3 = 400$. The rate at the start is $0.6 - 0.2 = 0.4$ per day, and $0.693/0.4 = 1.7$.
:::

::: answer exr:f5-10-one-step
$S = 752$, $I = 138$, $R = 110$.
:::

::: solution exr:f5-10-one-step
New cases: $0.5 \times 800 \times 120/1000 = 48$. Recovered: $0.25 \times 120 = 30$. The new row adds to 1,000.
:::

::: answer exr:f5-10-true-false
1. False. 2. True. 3. False. 4. False.
:::

::: solution exr:f5-10-true-false
1. $S$ is $N/R_0$ there, and that is above 0.
2. $I$ stands still when gain and loss are equal.
3. The people left are fewer than $N/R_0$.
4. Each case makes 0.9 new ones, so a few people fall ill, but the chain dies away.
:::

::: answer exr:f5-10-units-limit
2. $I(t) = I(0)\, e^{(\beta - \gamma) t}$. It is decay when $\gamma$ is above $\beta$.
:::

::: solution exr:f5-10-units-limit
1. Both rates have the unit $\mathrm{d}^{-1}$, so in $\beta/\gamma$ they cancel. One divided by $\mathrm{d}^{-1}$ is a time in days.
2. The equation becomes $\mathrm{d}I/\mathrm{d}t = (\beta - \gamma) I$, the equation of exponential growth. When $\gamma$ is above $\beta$ the exponent is below 0, and $R_0$ is below 1.
:::

::: answer exr:f5-10-iterate
$z = 0.58$, and about 8,300 people are left over.
:::

::: solution exr:f5-10-iterate
0.6, 0.593, 0.589, 0.587, 0.585, and on to 0.583. Left over: $0.417 \times 20000 = 8340$. The steps are small, because the curve and the line cross at a small angle when $R_0$ is near 1.
:::

::: answer exr:f5-10-r-from-size
1. $R_0 = 1.28$. 2. No.
:::

::: solution exr:f5-10-r-from-size
1. $z = 200/500 = 0.4$, and $-\ln(0.6)/0.4 = 0.511/0.4 = 1.28$.
2. Each of the 200 cases except the first was infected by one of the 200. So over the whole outbreak a case made a little less than one new case on average. $R_0$ holds at the start, before people are used up.
:::

::: answer exr:f5-10-school-start
1. 1.08 per day, and 0.64 days, about 15 hours. 2. The fit starts faster.
:::

::: solution exr:f5-10-school-start
1. The factor is $225/3 = 75$, and $\ln 75/4 = 1.08$. Then $0.693/1.08 = 0.64$.
2. The rate $\beta - \gamma$ holds only while nearly all are susceptible. By day 4 many boys were used up, so the mean over four days is lower. Also, three boys on day 0 is a small number, and one boy more or less changes the result.
:::

::: answer exr:f5-10-measles-years
1. 606 and 265 thousand. 2. The mean of all ten, 435 thousand. 3. About six in ten.
:::

::: solution exr:f5-10-measles-years
Births come each year, and the wave of an odd year takes the children of two years, so only the mean over both kinds of year follows the births. Then $435/700 = 0.62$. The 700 is a round figure for the problem and not a source.
:::

::: answer exr:f5-10-half-speed
Day 35, 158 people, 200 people.
:::

::: solution exr:f5-10-half-speed
Both rates have half their size, so everything takes twice as long and nothing else changes. The path in the plane of $S$ and $I$ is the same path. A run confirms the three numbers.
:::

::: answer exr:f5-10-design-blood
Test the same pupils before and after. A: a third positive before, nearly all after. B: nearly none before, two thirds after.
:::

::: solution exr:f5-10-design-blood
If you can test only afterwards, look at the pupils who were not ill: A says positive, B says negative. A result against both is nearly nobody positive before and nearly everybody after. Then a third was infected without feeling ill.
:::

::: answer exr:f5-10-judge-news
The claim is unfair: the condition of the forecast was gone after one week.
:::

::: solution exr:f5-10-judge-news
The forecast said what happens when nothing changes, and then the town changed $\beta$. A share of 45 percent fits a smaller $R_0$, but it does not show that the closing was the cause: some people may have been immune. The model would be in trouble if nothing had changed, nobody had been immune, and still only 45 percent had fallen ill.
:::

::: answer exr:f5-10-luck
$q = 1/R_0$, so one half for $R_0 = 2$.
:::

::: hint exr:f5-10-luck
Two ill people start two separate outbreaks, and both must die out: $q \times q$. Multiply by $\beta + \gamma$ and divide by $\gamma$. One root is $q = 1$; divide it out. For the game, a new case has the chance 2/3: four faces of a die.
:::

::: answer exr:f5-10-small-outbreaks
$z \approx 2(R_0 - 1)/R_0^2$: 0.165 at 1.1 against 0.176, and 0.5 at 2 against 0.80.
:::

::: hint exr:f5-10-small-outbreaks
Put $x = R_0 z$ in, and divide by $z$, which you may do because $z$ is not 0. How large is $x$ at $R_0 = 2$, and is it still small?
:::

::: answer exr:f5-10-births
$S = N(\gamma + b/N)/\beta$, which is close to $N/R_0$.
:::

::: hint exr:f5-10-births
Write the loss of a box as $bS/N$, $bI/N$ and $bR/N$. In the equation for $I$ take $I$ out and set the bracket to 0. Compare $b/N$, one divided by a lifetime, with $\gamma$, one divided by the time ill. Then ask what the births do to $S$ when it lies below this level.
:::
