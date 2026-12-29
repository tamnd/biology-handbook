---
title: Solutions
---

## Are you ready?

::: answer chk:f5-09-ready
1. $0.5 \times 40 = 20$ hares per year.
2. For small $N$ it is nearly $r$, and at $N = K$ it is zero.
3. A nullcline is a line in the phase plane on which one of the variables does not change. Where two of them cross, neither changes: a fixed point.
4. $1/x$, and $\ln 1 = 0$.
5. After a small push, a run goes back to a stable fixed point and away from an unstable one.
:::

## Check yourself

::: answer chk:f5-09-count-meetings
$3 \times 0.5 = 1.5$. There are one and a half times as many meetings.
:::

::: answer chk:f5-09-share-or-number
The sharks can be more while the other fish stay the same. Or the sharks stay the same and the other fish are fewer, less than half as many. A share does not tell the two apart.
:::

::: answer chk:f5-09-which-quarter
Few hares and many lynx, the third quarter. $dx/dt = 0.8 \times 30 - 0.04 \times 30 \times 35 = 24 - 42 = -18$ hares per square kilometre and year. $dy/dt = 0.01 \times 30 \times 35 - 0.5 \times 35 = 10.5 - 17.5 = -7$. Both fall, as the quarter says.
:::

::: answer chk:f5-09-better-hares
Only the lynx: $y^* = a/b = 1.0/0.04 = 25$. The hares rest at 50 as before. In this model better food for the prey feeds the hunters.
:::

::: answer chk:f5-09-same-ring
No. At (100, 20) $V = -2.90$, and at (50, 15) it is $0.5 - 1.956 + 0.6 - 2.166 = -3.02$. A run keeps its $V$.
:::

::: answer chk:f5-09-which-period
$2\pi/\sqrt{0.9 \times 0.4} = 2\pi/0.6 = 10.5$ days, for a small loop.
:::

::: answer chk:f5-09-more-boats
The prey: $(0.5 + 0.5)/0.05 = 20$ tonnes per square kilometre. The hunters: $(1.0 - 0.5)/0.2 = 2.5$. At $f = 1.0$ the formula gives zero hunters. The prey no longer have more births than the net takes, so nothing is left to feed a hunter.
:::

::: answer chk:f5-09-what-a-pelt-counts
More trappers go out for lynx, so the books show more lynx pelts. The dots move up in the plane, although nothing changed in the forest.
:::

::: answer chk:f5-09-why-an-island
The island takes one part away and lets the rest go on. If lynx made the cycle, it would stop there, and it does not. Another hundred years of furs would again show two numbers side by side.
:::

::: answer chk:f5-09-meal-time
Half of the ceiling means $bhx = 1$, so $x = 1/(0.04 \times 0.25) = 100$ hares per square kilometre.
:::

::: answer chk:f5-09-three-pushes
The first fits a spiral to rest: prey with a limit, or a full hunter with a low $K$. The second fits a limit cycle: a full hunter with a high $K$. The third fits the neutral rings of the simplest pair.
:::

::: answer chk:f5-09-both-stay
The first feels $0.5 \times 80 = 40$, below 100, and can come in. The second feels $0.5 \times 100 = 50$, below 80, and can come in too. So both stay. (They rest at 80 and 40.)
:::

::: answer chk:f5-09-plus-and-minus
Minus and minus. The more there are of one, the less room for the other. Nothing pushes back with a delay, so these equations do not swing: they go to one winner or to a shared rest.
:::

::: answer chk:f5-09-scale-of-time
The pond: $2\pi/\sqrt{0.05} = 28$ days. On land both rates are 100 times smaller, so the root is too, and the turn takes 100 times as long: 2,810 days, or 7.7 years.
:::

::: answer chk:f5-09-recall
1. $dx/dt = ax - bxy$ is births less those eaten. $dy/dt = dxy - cy$ is young from meals less deaths.
2. That meetings grow as the product of both numbers, for kinds that are well mixed.
3. $x^* = c/d$ and $y^* = a/b$.
4. Anticlockwise. The prey peak first.
5. $V = dx - c \ln x + by - a \ln y$. It is constant along a run with both numbers above zero.
6. It goes round on another ring, for ever.
7. The mean of the prey rises to $(c + f)/d$, and the mean of the hunters falls to $(a - f)/b$.
8. The run spirals in to rest, because $V$ goes downhill.
9. $dN/dt = -kN$. The time until half is left is $\ln 2 / k$.
10. Each run near a limit cycle goes to it. Neutral rings lie side by side, and each run stays on its own.
:::

## Problems

::: solution exr:f5-09-aphids-in-words
$0.3x$: aphids born per day, less those that die of other things. $0.1xy$: aphids eaten per day. $0.002xy$: ladybirds that come from the food. $0.1y$: ladybirds that die or leave. The arrow from ladybirds to aphids has a minus, the one from aphids to ladybirds a plus. The equations leave out, for example, that the plant has little room, that ants guard aphids, that ladybirds fly in from outside, and that summer ends.
:::

::: answer exr:f5-09-aphids-in-words
Births, eaten, young from food, deaths; signs minus and plus; the plant's limit and visitors are missing.
:::

::: solution exr:f5-09-two-steps
First half year: born $0.5 \times 0.8 \times 60 = 24$, eaten $0.5 \times 0.04 \times 60 \times 25 = 30$, so 54 hares. Lynx born $0.5 \times 0.01 \times 1500 = 7.5$, dead $0.5 \times 0.5 \times 25 = 6.25$, so 26.25. Second half year: born 21.6, eaten 28.35, so 47.25 hares. Lynx born 7.09, dead 6.56, so 26.8.
:::

::: answer exr:f5-09-two-steps
After half a year 54 hares and 26.2 lynx, after a year 47.2 and 26.8.
:::

::: solution exr:f5-09-aphid-rest
$x^* = c/d = 0.1/0.002 = 50$ aphids and $y^* = a/b = 0.3/0.1 = 3$ ladybirds. The small turn takes $2\pi/\sqrt{0.3 \times 0.1} = 36.3$ days.
:::

::: answer exr:f5-09-aphid-rest
50 aphids and 3 ladybirds per plant; 36 days.
:::

::: solution exr:f5-09-read-the-plane
Hares rise when there are fewer than 20 lynx. Lynx rise when there are more than 50 hares. So (a) both rise; (b) hares fall, lynx rise; (c) both fall; (d) hares fall, and the lynx stand still for a moment: the loop has its top there.
:::

::: answer exr:f5-09-read-the-plane
(a) up, up; (b) down, up; (c) down, down; (d) down, still.
:::

::: solution exr:f5-09-fiume-means
The means are $101.1/4 = 25.3$ and $57.4/4 = 14.4$ percent, with the ratio 1.76. Without 1918 the first is $64.7/3 = 21.6$, still well above 14.4. In war small boats may fish near the shore, where the mix of fish is another one. Nets with another mesh would do it too.
:::

::: answer exr:f5-09-fiume-means
25.3 and 14.4 percent, ratio 1.76; 21.6 without 1918; other boats, nets or places.
:::

::: solution exr:f5-09-lynx-peaks
The distances are 9, 11, 9, 10, 9, 10, 9 and 12 years. Their sum is $1926 - 1847 = 79$, so the mean is 9.9. In the simplest model one run repeats itself, so all distances are equal. Here they run from 9 to 12.
:::

::: answer exr:f5-09-lynx-peaks
Mean 9.9 years, shortest 9, longest 12; turns of unequal length.
:::

::: solution exr:f5-09-spray
By @eq:f5-09-fished-means the aphids rise to $(0.1 + 0.1)/0.002 = 100$ from 50, and the ladybirds fall to $(0.3 - 0.1)/0.1 = 2$ from 3. The spray doubles the pest on average. On the first day both kinds are fewer, that is true. The averages speak of a whole turn, 36 days or so, during which the aphids recover first because few ladybirds are left.
:::

::: answer exr:f5-09-spray
Aphids from 50 to 100, ladybirds from 3 to 2.
:::

::: solution exr:f5-09-same-loop
(100, 20): $1 - 2.3026 + 0.8 - 2.3966 = -2.899$. (50, 35.1): $0.5 - 1.956 + 1.404 - 2.847 = -2.899$. (50, 15): $-3.022$. (20.3, 20): $0.203 - 1.505 + 0.8 - 2.397 = -2.899$. The lowest value is $-3.05$, at rest. The state (50, 15) lies lower in the bowl, so on a smaller loop.
:::

::: answer exr:f5-09-same-loop
$-2.899$, $-2.899$, $-3.022$, $-2.899$; (50, 15) lies on a smaller loop.
:::

::: solution exr:f5-09-one-species
$dx/dt = ax$ gives $x = x_0 e^{at}$, growth without end. $dy/dt = -cy$ gives $y = y_0 e^{-ct}$. Half are dead when $e^{-ct} = 1/2$, so $t = \ln 2/0.5 = 1.39$ years. At zero the logarithm does not exist, so $V$ has no value there.
:::

::: answer exr:f5-09-one-species
$x_0 e^{at}$ and $y_0 e^{-ct}$; 1.4 years; $\ln 0$ does not exist.
:::

::: solution exr:f5-09-long-lived
$T = 2\pi/\sqrt{ac}$, so half the $c$ gives a turn longer by $\sqrt{2} = 1.41$: 14.0 years in place of 9.9. The hares rest at $c/d = 25$ in place of 50, and the lynx at 20 as before. A hunter that lives longer needs less food per year to leave one young behind, so fewer prey are enough to keep the hunters going.
:::

::: answer exr:f5-09-long-lived
Longer by 1.41; hares 25 in place of 50, lynx unchanged.
:::

::: solution exr:f5-09-taps
Use $bx/(1 + bhx)$ with $bh = 0.002$. For 10 discs: $1/1.02 = 0.98$. For 100: $10/1.2 = 8.3$. For 1,000: $100/3 = 33$. The ceiling is $1/h = 50$ discs a minute. The share that is found falls: 9.8, 8.3 and 3.3 percent. A search with no time for laying aside would find the same share, 10 percent, each time.
:::

::: answer exr:f5-09-taps
0.98, 8.3 and 33 discs; ceiling 50; the share found falls.
:::

::: solution exr:f5-09-design-a-push
Let all tanks swing for some turns. By lot, take half of the hunters out of six of them at the same point of the turn. In the other six, take the same amount of water out and put it back. Count hunters and algae each day for at least five more turns. Measure the height of each swing. A neutral ring is refuted if the pushed tanks come back to the height of the control tanks. A limit cycle is refuted if they keep a new height, each its own, turn after turn.
:::

::: answer exr:f5-09-design-a-push
Push six of twelve tanks, chosen by lot, and compare the height of the swings some turns later: back to the old height means a limit cycle.
:::

::: hint exr:f5-09-full-rest
Set $dy/dt = 0$, divide by $y$ and multiply by $1 + bhx$. The largest number of young that a hunter can have in a year is $d/(bh)$. For part 2 set $dx/dt = 0$ and divide by $x$.
:::

::: answer exr:f5-09-full-rest
$dx^* = c(1 + bhx^*)$ gives $x^* = c/(d - cbh)$. The condition $d/(bh) > c$ says that a hunter with endless food must have more young than deaths. $y^* = \frac{a}{b}(1 - x^*/K)(1 + bhx^*)$. Here $x^* = 0.5/0.005 = 100$ and $y^* = 20 \times 0.5 \times 2 = 20$.
:::

::: hint exr:f5-09-mean-meals
Over one turn the sum of $dx/dt$ is the last $x$ less the first. For part 2 use $\bar{y} = a/b$. For part 3 look at the term $bxy$.
:::

::: answer exr:f5-09-mean-meals
The sum of $dx/dt$ is zero, so $a\bar{x} = b\,\overline{xy}$, and with $a = b\bar{y}$ you get $\overline{xy} = \bar{x}\,\bar{y}$. For other numbers this is false in general. The mean catch is $b\bar{x}\bar{y} = ac/d$, the same on each loop: 40 hares per square kilometre and year in the example.
:::

::: hint exr:f5-09-a-tie
Write $r x (1 - X/K) - m x$, where $X$ is the crowd that $x$ feels, and take $r - m$ out as a factor.
:::

::: answer exr:f5-09-a-tie
$1.64 \times 64 = 104.96$ against 105, and $0.61 \times 105 = 64.05$ against 64: a tie, as good as the numbers can tell. With the loss, $r(1 - X/K) - m = (r - m)(1 - X/K')$ with $K' = K(1 - m/r)$. So $K_1' = 95.7$ and $K_2' = 55.9$. Now $1.64 \times 55.9 = 91.7$ is below 95.7, and $0.61 \times 95.7 = 58.4$ is above 55.9: *P. aurelia* wins. The same loss costs a slow grower a larger part of its level.
:::
