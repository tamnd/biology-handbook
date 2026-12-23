---
title: Solutions
---

## Are you ready?

::: answer chk:f1-03-ready
1. An order of magnitude is a factor of ten, a step from one power of ten to the next. $100 = 10^{2}$ and $100000 = 10^{5}$, so they are three orders of magnitude apart.
2. For example, the cells in a body: about $2 \times 10^{13}$ to $4 \times 10^{13}$. The range is the honest report because every measurement and estimate has a width, and a bare point hides it.
3. $2 \times 10^{2} \times 3 \times 10^{3} = 6 \times 10^{5}$.
4. $\sqrt{4 \times 9} = \sqrt{36} = 6$, while $(4 + 9)/2 = 6.5$. The ordinary average is the larger.
5. $1 \times 10^{5}$. It claims one significant figure.
:::

## Check yourself

::: answer chk:f1-03-why-not-look-up
First, the estimate checks the looked-up figure: if a table says three piano tuners, or three thousand, the estimate catches the error. Second, most quantities in science cannot be looked up at all, so the skill of reaching them by estimate is the one that matters, and the pianos are only practice.
:::

::: answer chk:f1-03-piano-sanity
"About three thousand" is a hundred times too many, so one factor is wrong by about a hundred. The most likely culprits are the share of households with a piano, where one in thirty could have been slipped to nearly all, or the pianos one tuner keeps up with, where a thousand could have become ten. Check the latter against a day's work: a tuner doing four pianos a day over two hundred days does about eight hundred, near a thousand, so a figure of ten would be the error to find.
:::

::: answer chk:f1-03-name-factors
A clean split is blades per tuft, times tufts per square metre, times square metres per pitch. The units chain: $\dfrac{\text{blades}}{\text{tuft}} \times \dfrac{\text{tufts}}{\text{m}^2} \times \dfrac{\text{m}^2}{\text{pitch}} = \dfrac{\text{blades}}{\text{pitch}}$. A pitch is about $\qty{7000}{m^2}$, so with a few hundred blades in each square metre the count is a few million.
:::

::: answer chk:f1-03-bad-split
You have a real feel for both factors of "cells per kilogram, times kilograms of body": a body is about \qty{70}{kg}, and a cell's mass you met in Chapter 2. You have no feel for "cells per organ", which runs from a few in a small gland to trillions in the blood, so that split only hides the difficulty inside a factor you cannot guess.
:::

::: answer chk:f1-03-set-limits
A cat has, say, a low of $1 \times 10^{7}$ hairs and a high of $2 \times 10^{8}$. The low rests on the fur looking at least as dense as human scalp over a far larger skin area; the high rests on fur being dense but not unbroken, and the cat being much smaller than a person head to tail.
:::

::: answer chk:f1-03-ratio-not-difference
You cannot know a twig to within four leaves without counting it, so a bracket of 48 to 52 is false confidence, not knowledge. Carried through the estimate, such a narrow bracket makes the final range look far tighter than the guesses earn, and if the true twig holds thirty leaves the answer misses it entirely. An honest bracket is a factor of a few wide.
:::

::: answer chk:f1-03-gmean-vs-mean
The ordinary average is $(2 + 200)/2 = 101$. The geometric mean is $\sqrt{2 \times 200} = \sqrt{400} = 20$. The geometric mean lies a factor of ten from each end, $20/2 = 10$ and $200/20 = 10$, so it is the true middle by ratio. The average, 101, sits a factor of about fifty above the low but only about two below the high.
:::

::: answer chk:f1-03-log-midpoint
On the ladder of sizes each rung is a factor of ten, so a number's place on the ladder is its logarithm. The geometric mean has for its logarithm the ordinary average of the two logarithms, $\log g = \tfrac{1}{2}(\log a + \log b)$, which is the plain midpoint of the two places. So taking the geometric mean is standing halfway between the low and the high on the ladder.
:::

::: answer chk:f1-03-carry-range
Every one of the four brackets spans a factor of four (20 to 80, 10 to 40, 10 to 40, 3 to 12), so none is widest; they share the blame equally. The final range is a factor of $4^{4} = 256$ wide, which is the span from $6 \times 10^{3}$ to $1.5 \times 10^{6}$. Tightening one factor's bracket from a factor of four to a factor of two would cut the final range to $2 \times 4 \times 4 \times 4 = 128$, half as wide.
:::

::: answer chk:f1-03-score-ratio
The score ratio is $4 \times 10^{4}$ divided by $7 \times 10^{4}$, about $0.57$. It lies between one third and three, so the estimate landed within a factor of three of the count. That is a good Fermi estimate: it found the right order of magnitude, tens of thousands.
:::

::: answer chk:f1-03-second-route
Estimate by volume or by mass. By volume: the volume of the jar divided by the volume of one grain, with factors "cubic centimetres in the jar" and "grains in a cubic centimetre". By mass: the total mass of the rice divided by the mass of one grain, with factors "grams in the jar" and "grams in one grain". Neither shares the "grains per spoon" or "spoons per jar" factors.
:::

::: answer chk:f1-03-agree
No. The two differ by a factor of about 250, far more than ten, so they do not agree in the sense of this section. The students should redo both estimates and find the factor where they parted, because one of the two splits hides a bad guess, and the gap points straight at the step to examine.
:::

::: answer chk:f1-03-which-check
Coins in a piggy bank: a full count, since you can tip them out and count them. Hairs on a head: a second estimate, since you cannot count them all but can reach the number two ways. Bacteria in all the oceans: neither a count nor a strong armchair second estimate, only a sampled survey of a tiny part of the sea scaled up, good to about a factor of ten.
:::

::: answer chk:f1-03-scale-rule
Mammals of every size beat their hearts about a billion times in a life. Take an elephant's life as about sixty years, which is about $3 \times 10^{7}$ minutes, so a billion beats over that time is about $10^{9} / (3 \times 10^{7}) \approx 30$ beats a minute. This second route, through the lifespan, lands on the same figure as the scaling rule, so both are trustworthy.
:::

::: answer chk:f1-03-recall
1. A Fermi estimate is a rough value for an unmeasured quantity, reached by splitting it into guessable factors and multiplying them; it fixes the order of magnitude, not the digits.
2. Because you can set an honest low and high for a factor far more easily than you can name a single point, and the two limits bracket your ignorance truthfully.
3. The geometric mean of a low $a$ and a high $b$ is $\sqrt{a \times b}$, the value the same factor above the low as below the high.
4. Because a guess is judged by ratio, and the geometric mean sits in the middle by ratio while the ordinary average is pulled towards the high.
5. Multiply the factors' geometric means for the best estimate, and multiply all the lows and all the highs for the low and high of the answer.
6. Estimate the same quantity a second way, through a split that shares no factor, and trust the order of magnitude as far as the two routes agree.
7. Score it by the ratio of estimate to a real count; a ratio between one third and three means it landed within a factor of three.
8. Because every factor adds its own width and the widths compound, so a four-factor estimate carries a range of a factor of ten or more each way.
9. $10^{2} = 100$, $10^{5} = 100000$, so three orders of magnitude. (Volume F1, Chapter 1.)
10. The honest range is a low and a high in place of a false point; the count of cells in a body is about $2 \times 10^{13}$ to $4 \times 10^{13}$. (Volume F1, Chapter 2.)
:::

## Problems

::: answer exr:f1-03-what-is-it
A Fermi estimate reaches an unmeasured quantity by splitting it into factors you can each guess and multiplying them, using the geometric mean of a low and a high for each factor. It aims only at the order of magnitude, because rough factors can fix the power of ten but never the exact digits.
:::

::: solution exr:f1-03-what-is-it
The point is that several factors, each known only to a factor of a few, multiply to an answer known to a factor of several, which is one rung of the ladder of sizes. The digits beyond the first are not earned by rough guesses, so the estimate claims only the power of ten and a loose leading digit, exactly the honest knowledge of Chapter 2 reached by guessing rather than measuring.
:::

::: answer exr:f1-03-geometric-means
1. Average $6.5$, geometric mean $6$, a factor of $1.5$ from each end.
2. Average $505$, geometric mean $100$, a factor of $10$ from each end.
3. Average $101$, geometric mean $20$, a factor of $10$ from each end.
:::

::: solution exr:f1-03-geometric-means
In each case the geometric mean is $\sqrt{a \times b}$: $\sqrt{36} = 6$, $\sqrt{10000} = 100$, $\sqrt{400} = 20$. Divide the geometric mean by the low and the high by the geometric mean to see the equal factors: $6/4 = 9/6 = 1.5$; $100/10 = 1000/100 = 10$; $20/2 = 200/20 = 10$. The ordinary average is always the larger and is pulled towards the high end.
:::

::: answer exr:f1-03-split-heartbeats
Beats per minute, times minutes per hour, times hours per day, times days per year, times years per life. The units chain to beats per life.
:::

::: solution exr:f1-03-split-heartbeats
$\dfrac{\text{beats}}{\text{min}} \times \dfrac{\text{min}}{\text{hour}} \times \dfrac{\text{hours}}{\text{day}} \times \dfrac{\text{days}}{\text{year}} \times \dfrac{\text{years}}{\text{life}} = \dfrac{\text{beats}}{\text{life}}$. Three of the factors are exact unit conversions, 60, 24 and 365, so only the heart rate and the lifespan are real guesses, which makes this an easy estimate to carry out.
:::

::: answer exr:f1-03-piano-smaller
About 3 tuners; a factor of 10 fewer than Chicago's 30; the town supports a few tuners.
:::

::: solution exr:f1-03-piano-smaller
1. The only factor that changed is the people, from $3 \times 10^{6}$ to $3 \times 10^{5}$, a tenth. Every later factor is the same, so the number of tuners is a tenth of 30, about 3.
2. A factor of 10, the same factor by which the population fell. The tuners scale in proportion to the people, because the chain multiplies the population by fixed ratios.
3. Three tuners is a few full-time jobs, so the town supports them. A town ten times smaller again, 30000 people, would reach well under one, so a tuner there would travel between towns or work part-time.
:::

::: answer exr:f1-03-heartbeats
About $3 \times 10^{9}$ heartbeats in a life, honestly between about $2 \times 10^{9}$ and $5 \times 10^{9}$.
:::

::: solution exr:f1-03-heartbeats
1. The heart rate is a guess, say a low of 50 and a high of 100 beats a minute, geometric mean about 70. The lifespan is a guess, a low of 60 and a high of 100 years, geometric mean about 77. The other three factors, 60, 24 and 365, are exact.
2. The best estimate is $70 \times 60 \times 24 \times 365 \times 77 \approx 3 \times 10^{9}$.
3. The lows give $50 \times 60 \times 24 \times 365 \times 60 \approx 1.6 \times 10^{9}$ and the highs $100 \times 60 \times 24 \times 365 \times 100 \approx 5 \times 10^{9}$, so a few billion beats, which matches the rule of thumb that a mammal beats its heart about a billion times in a life.
:::

::: answer exr:f1-03-hairs
About $2 \times 10^{5}$ hairs on a head.
:::

::: solution exr:f1-03-hairs
1. The scalp area is a low of about $\qty{500}{cm^2}$ and a high of about $\qty{1500}{cm^2}$, geometric mean about $\qty{870}{cm^2}$. The hairs in a square centimetre are a low of about 100 and a high of about 400, geometric mean about 200.
2. The number of hairs is about $870 \times 200 \approx 1.7 \times 10^{5}$, or $2 \times 10^{5}$ to one figure.
3. The hairs per square centimetre is the shakier factor, spanning a factor of four. Tighten it by counting the hairs in a measured square centimetre of scalp and scaling, which turns a guess into a small measurement.
:::

::: answer exr:f1-03-carry-range
Best estimate $1.6 \times 10^{3}$; low product 200, high product $1.28 \times 10^{4}$; the best estimate is their geometric mean.
:::

::: solution exr:f1-03-carry-range
1. The geometric means are $\sqrt{5 \times 20} = 10$, $\sqrt{20 \times 80} = 40$ and $\sqrt{2 \times 8} = 4$, and their product is $10 \times 40 \times 4 = 1600$.
2. The lows multiply to $5 \times 20 \times 2 = 200$ and the highs to $20 \times 80 \times 8 = 12800$.
3. The geometric mean of the products is $\sqrt{200 \times 12800} = \sqrt{2.56 \times 10^{6}} = 1600$, equal to the product of the per-factor geometric means, as it must be.
:::

::: answer exr:f1-03-leaves-by-mass
About $8 \times 10^{4}$ leaves, agreeing with the other two routes.
:::

::: solution exr:f1-03-leaves-by-mass
1. The fresh mass of all the leaves is a low of about \qty{20}{kg} and a high of about \qty{200}{kg}, geometric mean about \qty{63}{kg}. One fresh leaf is a low of about \qty{0.3}{g} and a high of about \qty{2}{g}, geometric mean about \qty{0.8}{g}.
2. The number of leaves is about $\qty{63}{kg} / \qty{0.8}{g} = \qty{63000}{g} / \qty{0.8}{g} \approx 8 \times 10^{4}$.
3. It agrees with the $1 \times 10^{5}$ of the branch count and the $6 \times 10^{4}$ of the area count, all within a factor of less than two. Three independent routes meeting on the same rung is strong evidence that a large tree carries about $10^{5}$ leaves.
:::

::: answer exr:f1-03-score
Score ratio about $2.7$; a good estimate, just inside a factor of three; the overestimate points to too many scoops counted.
:::

::: solution exr:f1-03-score
1. The ratio is $8 \times 10^{4}$ divided by $3 \times 10^{4}$, about $2.7$.
2. It lies below three, so the estimate is within a factor of three of the count: a good Fermi estimate, though near the edge.
3. A ratio above one is an overestimate. Since the beans per scoop were guessed well, the extra came from the other factor, the scoops per jar, which must have been guessed too high.
:::

::: answer exr:f1-03-red-cells
About $2 \times 10^{8}$ red cells in a drop, agreeing with the Chapter 2 figure.
:::

::: solution exr:f1-03-red-cells
1. A drop is a low of about \qty{0.02}{mL} and a high of about \qty{0.1}{mL}, geometric mean about \qty{0.045}{mL}. At $5 \times 10^{9}$ red cells per millilitre, a drop holds about $5 \times 10^{9} \times 0.045 \approx 2 \times 10^{8}$.
2. The estimate uses the Chapter 2 figure as its "cells per millilitre" factor, so the two agree by construction; the point is that a single drop holds hundreds of millions of red cells, a count you could never reach by eye but can estimate at once.
:::

::: answer exr:f1-03-why-geometric
1. The condition is $g / a = b / g$, which gives $g^{2} = a \times b$ and so $g = \sqrt{a \times b}$.
2. Taking logarithms, $\log g = \tfrac{1}{2}(\log a + \log b)$, the ordinary average of the two logarithms, so $g$ is the midpoint on a logarithmic scale.
:::

::: solution exr:f1-03-why-geometric
1. "The same factor above the low as below the high" means the ratio up from $a$ to $g$ equals the ratio up from $g$ to $b$: $g / a = b / g$. Cross-multiplying gives $g^{2} = ab$, and since the numbers are positive, $g = \sqrt{ab}$.
2. The logarithm of a square root is half the logarithm, and the logarithm of a product is the sum of the logarithms, so $\log g = \tfrac{1}{2} \log(ab) = \tfrac{1}{2}(\log a + \log b)$. That is the plain average of the positions of $a$ and $b$ on a logarithmic scale, so $g$ sits halfway between them on the ladder of sizes.
:::

::: answer exr:f1-03-two-directions
The first pair agrees; the second does not; for the second, redo both routes to find the bad factor.
:::

::: solution exr:f1-03-two-directions
1. The first pair, $4 \times 10^{7}$ and $9 \times 10^{7}$, differ by a factor of about two, so they agree in the sense of the section. The second pair, $4 \times 10^{7}$ and $2 \times 10^{10}$, differ by a factor of about five hundred, so they do not.
2. For the disagreeing pair, go back through both splits and compare them factor by factor until you find the step where they part. That step holds a bad guess in one of the routes, and finding it is the real gain: a disagreement of a factor of five hundred is a signpost to an error, not a dead end.
:::

::: hint exr:f1-03-jar-lab
Level every spoon with a knife, and stir the jar before each scoop so the grains do not pack. The score ratio is your estimate divided by your count; a value between one third and three is a success.
:::

::: answer exr:f1-03-jar-lab
A typical result: an armchair guess of about $5 \times 10^{4}$ grains, a factor estimate of about $4 \times 10^{4}$, and a count of about $6 \times 10^{4}$, giving a score ratio of about $0.7$, well within a factor of three. The worst-guessed factor is usually the number of spoonfuls in the jar; measuring the jar's volume rather than counting spoonfuls tightens it.
:::

::: hint exr:f1-03-breaths
Only the breathing rate and the lifespan are guesses; the minutes, hours and days are exact conversions. A breath is about half a litre, which is $\qty{5e-4}{m^3}$.
:::

::: answer exr:f1-03-breaths
About $6 \times 10^{8}$ breaths in a life, and about $3 \times 10^{5}$ cubic metres of air. A breathing rate of about 15 a minute over about 77 years gives the breaths; multiplying by half a litre a breath gives the volume. Checked a second way, about 15 breaths a minute is roughly $\qty{11}{m^3}$ of air a day, which over a life of about 28000 days is again about $3 \times 10^{5}$ cubic metres, so the two routes agree.
:::
