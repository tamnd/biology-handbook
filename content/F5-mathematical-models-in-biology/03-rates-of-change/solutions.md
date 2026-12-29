---
title: Solutions
---

## Are you ready?

::: answer chk:f5-03-ready
1. A state variable changes in time inside the model, such as the number of fish. A parameter stays fixed while the model runs, such as the share of fish that die in each week.
2. $200 \times 1.1 \times 1.1 = 242$ beetles.
3. Fifteen days are three doublings, so there are $2^3 = 8$ times as many plants.
4. It is the time in which the amount falls to half. In a first-order reaction it does not depend on the start.
5. The derivative of $e^{3t}$ is $3\,e^{3t}$. The natural logarithm $\ln x$ has the derivative $1/x$.
:::

## Check yourself

::: answer chk:f5-03-rate-now
The rate of 10 per day holds at noon today. As the patch grows, the rate grows with it, so the true number is larger: about 10.5 new plants.
:::

::: answer chk:f5-03-read-aloud
In each week five snails come in from outside, each snail that is there adds 0.2 young snails, and each snail is lost at the rate 0.3. The flows are arrival, birth and loss.
:::

::: answer chk:f5-03-two-half-lives
25 percent, 12.5 percent and 71 percent. Two times three hours must give one half, so the share after three hours is $1/\sqrt{2} = 0.707$. More is lost in the first three hours than in the second three, because more is there.
:::

::: answer chk:f5-03-which-paper
By equal amounts. On logarithmic paper the line bends down, more and more steeply.
:::

::: answer chk:f5-03-rest-by-hand
The mean stay is two thirds of an hour, so there are $30 \times 2/3 = 20$ people.
:::

::: answer chk:f5-03-gap-not-temperature
The gap is $5 - 25 = -20$ degrees. With a negative gap the right side is positive, so the water becomes warmer, fast at first and then slowly. The gap goes to zero from below.
:::

::: answer chk:f5-03-find-the-fault
Only (b): $k/g$ has the unit birds, and $g\,t$ is a pure number. In (a) "per hour" would be taken from "birds per hour". In (c) the exponent is a time.
:::

::: answer chk:f5-03-follow-fast
The share $2^{-10/43} = 0.85$ is left, although the making has stopped completely. The cell would need a protein with a half-life of at most 10 minutes, or a way to break this one down on a signal.
:::

::: answer chk:f5-03-which-idea
It is the idea that after two half-lives everything is gone. The right sentence is: "After four days a quarter of the substance is still in the river, if it is lost by equal shares and none comes in."
:::

::: answer chk:f5-03-recall
1. In each unit of time $k$ things come in, and those that are there leave at the rate $g$ for each one.
2. The ratio of the change to the time of the step settles at one value.
3. The derivative of $\ln(c/c_0)$ is $-g$, a constant.
4. By $g$. A larger $k$ lifts the level and leaves the time as it is.
5. The gap between its temperature and that of the room.
6. A missing factor without a unit, a wrong sign, and a wrong story.
7. The mean stay, by a factor of 1.44.
8. What goes into it, what it leaves out, and which question it answers.
9. Multiply the number before by the factor of growth.
10. The rule treats all births of a year as one event, and with one brood in a year this is what happens.
:::

## Problems

::: answer exr:f5-03-words-to-terms
1. $dx/dt = 40 - x/3$. 2. $dN/dt = r N - g N$. 3. $dx/dt = -25$.
:::

::: solution exr:f5-03-words-to-terms
1. Here $x$ is the number of loaves and $t$ is in hours.
2. $N$ is the number of bacteria, $r$ the rate of division and $g$ the rate of death, each for each one.
3. Here $x$ is the number of boxes and $t$ is in days. The equation holds as long as boxes are there.
:::

::: answer exr:f5-03-read-half-life
Yes. The half-life is about 6 hours. The law gives 9.5 mg/L for hour 0.
:::

::: solution exr:f5-03-read-half-life
From each value to the next the factor is 0.80, 0.79, 0.82 and 0.77, the same within the rounding. The rate is $g = \ln(6.0/2.4)/8 = 0.115$ per hour, and the half-life $0.693/0.115 = 6.0$ hours. Going back four hours gives $6.0 \times e^{0.115 \times 4} = 9.5$ mg/L. Do not trust it: in the first hours the substance may still pass from the gut into the blood.
:::

::: answer exr:f5-03-spot-the-unit
$r$ is per week and $m$ is fish per week. The right value is 0.14 per week.
:::

::: solution exr:f5-03-spot-the-unit
Each term must be fish per week. The term $r N$ is $r$ times fish, so $r$ is per week, and $0.02 \times 7 = 0.14$. With 0.02 the pond of the model would grow seven times too slowly.
:::

::: answer exr:f5-03-reading-room
About 3 hours, if the number of readers is at rest.
:::

::: solution exr:f5-03-reading-room
The number at rest is what comes in per hour times the mean stay, so the mean stay is $90/30 = 3$ hours. Shortly after opening the number is not at rest.
:::

::: answer exr:f5-03-shrinking-steps
1. 0, 25 and 32.8 units, against 36.8 from the equation. 2. It gives $-100$ units.
:::

::: solution exr:f5-03-shrinking-steps
1. One step takes away the share $0.2 \times 5 = 1$, so nothing is left. Two steps give $100 \times 0.5^2 = 25$, and five give $100 \times 0.8^5 = 32.8$. The solution is $100\,e^{-1} = 36.8$. A step takes the loss of its first moment for the whole step, so it takes too much.
2. The share would be $0.2 \times 10 = 2$, so the rule takes 200 from 100. The equation cannot go below zero, but a rule with long steps can. A step should be much shorter than $1/g$, here 5 hours.
:::

::: answer exr:f5-03-two-people
1. 9.3 percent and 25 percent, a factor of 2.7. 2. The factor grows with time and is 7.2 after 24 hours.
:::

::: solution exr:f5-03-two-people
1. Twelve hours are 3.43 half-lives of the first person and 2 of the second. The shares are $2^{-3.43} = 0.093$ and $2^{-2} = 0.25$.
2. The half-life stands in the exponent. The ratio of the two shares is $e^{(g_1 - g_2)\,t}$, and it grows as long as you wait. After twice the time it is 2.7 times 2.7.
:::

::: answer exr:f5-03-outer-eggs
1. $g = 0.041$ per minute, and the gap halves in 17 minutes. 2. 0.035, 0.050, 0.045 and 0.035 per minute. They jump about.
:::

::: solution exr:f5-03-outer-eggs
1. The gaps are 21.39, 16.30, 10.69, 7.76 and 5.55 degrees. So $g = \ln(21.39/5.55)/32.9 = 0.0410$ per minute, and $0.693/0.0410 = 16.9$ minutes.
2. The logarithms of the four ratios are 0.272, 0.422, 0.320 and 0.335, over 7.8, 8.5, 7.1 and 9.5 minutes. The rates go up and come down again, so one $g$ with some scatter describes the group well enough.
:::

::: answer exr:f5-03-design-milk
Change the milk only, and compare the share of the gap that is lost per minute.
:::

::: solution exr:f5-03-design-milk
One good plan: two equal cups, one with tea and milk, the other with tea and as much water in place of the milk. The volume, the temperature at the start and the table are the same. Read each two minutes for 40 minutes and find $g$ from the slope of the logarithm of the gap. Repeat five times and change the places of the cups. Your friend is wrong if $g$ with milk is as large as without it, or larger, in most runs.
:::

::: answer exr:f5-03-judge-page
Both are wrong. After 11.4 hours a quarter is left, and a half-life above the mean is not a sign of illness.
:::

::: solution exr:f5-03-judge-page
The time 11.4 hours is two half-lives, so 25 percent stays. The second sentence turns a mean into a limit. In a group many healthy people lie above the mean and many below. Smoking and a contraceptive pill also change the time.
:::

::: answer exr:f5-03-lake
1. $dx/dt = -g\,x$ with $g = 0.025$ per day. 2. 28 days and 120 days. 3. For example, deep water that does not mix.
:::

::: solution exr:f5-03-lake
1. In each day the share $50{,}000/2{,}000{,}000 = 0.025$ of the water flows out and takes the same share of the salt with it.
2. $0.693/0.025 = 27.7$ days. From $e^{-0.025\,t} = 0.05$ follows $t = \ln 20/0.025 = 120$ days.
3. In summer warm water often lies on cold water, and the river passes over the top.
:::

::: answer exr:f5-03-straight-fall
1. Equal amounts, 14 in each hour. 2. 37 in place of 24. 3. Near the end the enzyme is no longer full.
:::

::: solution exr:f5-03-straight-fall
1. Each difference is 14, while the factors go down from 0.83 to 0.63.
2. The factor of the first hour is $66/80 = 0.825$, and $80 \times 0.825^4 = 37$. Two points cannot tell the two laws apart.
3. The rule would give 10. Below about 20 mg per 100 mL the loss goes over into equal shares, so a little more is left.
:::

::: answer exr:f5-03-two-ways-out
1. $dc/dt = -(g_1 + g_2)\,c$. 2. 2 hours, because the rates add up and the times do not.
:::

::: solution exr:f5-03-two-ways-out
1. Add the two flows out, $g_1 c$ and $g_2 c$.
2. The sum of the rates is $\ln 2 \times (1/6 + 1/3) = \ln 2/2$, so the half-life is 2 hours. With a mean of 4.5 hours, the kidneys would remove the substance faster without the liver than with it.
:::

::: hint exr:f5-03-mean-stay-proof
The mean is the sum of each stay times its share, $\int_0^\infty t\,g\,e^{-g t}\,dt$. Differentiate $-(t + 1/g)\,e^{-g t}$.
:::

::: answer exr:f5-03-mean-stay-proof
The derivative is $-e^{-g t} + (g t + 1)\,e^{-g t} = g\,t\,e^{-g t}$. The function is 0 at infinity, because the exponential falls faster than $t$ grows, and $-1/g$ at zero. The integral is the difference, $1/g$.

At the half-life, half have left. Some of the others stay for a long time. They move the mean up and leave the middle where it is.
:::

::: hint exr:f5-03-below-zero
Is there an $x$ on the right side of the equation? If not, what kind of curve has a constant slope?
:::

::: answer exr:f5-03-below-zero
1. $dx/dt = k - m$, so $x = x_0 + (k - m)\,t$, a straight line.
2. With $x_0 \ge 0$ the number never goes below zero exactly when $k \ge m$. If $k < m$, it reaches zero at the time $x_0/(m - k)$ and goes below it.
3. The proposition needs a loss of the form $g\,x$, which vanishes when nothing is there. One repair: the warden catches $m$ birds per hour as long as birds are there, and with an empty field at most the birds that arrive.
:::

::: hint exr:f5-03-gut-then-blood
The flow out of the gut is the flow into the blood. For part 3, the amount is largest when its rate of change is zero.
:::

::: answer exr:f5-03-gut-then-blood
1. An arrow marked $h a$ goes from the gut to the blood, and an arrow marked $g b$ goes out of the blood. So $da/dt = -h\,a$ and $db/dt = h\,a - g\,b$.
2. $a = a_0\,e^{-h t}$. Write $f = a_0 h/(h - g)$. Then $db/dt = f\left(h\,e^{-h t} - g\,e^{-g t}\right)$. And $h a - g b = (a_0 h + g f)\,e^{-h t} - g f\,e^{-g t}$. Both are the same, because $a_0 h + g f = f\,(h - g) + g f = f h$. At the start $b = 0$.
3. $h\,e^{-h t} = g\,e^{-g t}$ gives $t = \ln(h/g)/(h - g) = 1.5$ hours. Then the share is $1.064 \times (0.836 - 0.050) = 0.84$.
4. The slower one, $e^{-g t}$, because the other has died away. If the gut were slower than the liver, the late slope would tell about the gut.
:::
