---
title: How much one eater eats
---

A ladybird walks over a mustard leaf and bumps into an aphid. It grips the aphid, eats it, cleans its mouth, stands for a while and walks on. On a leaf with twice as many aphids it should find the next one twice as fast. Does it eat twice as many?

Muhammad Usama Altaf and co-workers in Multan, Pakistan, put one seven-spot ladybird (*Coccinella septempunctata*) into a dish with 4, 8, 16, 32, 64 or 128 mustard aphids (*Lipaphis erysimi*). After one day they counted the aphids that were left. There were five replicates of each case [@altaf2025]. These are the means for adult ladybirds at 25 °C:

| Aphids in the dish | 4 | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- | --- |
| Eaten in one day | 4.0 | 6.1 | 14.9 | 30.3 | 47.4 | 73.5 |
| Share eaten | 1.00 | 0.76 | 0.93 | 0.95 | 0.74 | 0.57 |

The meals rise, but not in step with the aphids. From 16 to 32 aphids they double. From 64 to 128 they rise by about one half.

## Where the day goes

A day has one length, and each meal takes a part of it. This idea comes from C. S. Holling, who in 1959 let a person with a blindfold tap on a table for discs of sandpaper [@holling1959]. Volume F5 tells of the discs. Here a ladybird does the work.

The time that one meal costs, from the grip to the next step of the search, is the **handling time**. @fig:l1-09-time-for-meals shows what it does to a day.

::: mechanism mech:l1-09-time-for-meals (How a day fills up with meals)
1. Few aphids. Almost the whole day is search. Twice the aphids give nearly twice the meals.
2. More aphids. The search between two meals gets shorter, so there are more meals. Less time is left to search.
3. Many aphids. The ladybird finds an aphid soon after each meal. Most of the day is handling.
4. A crowd of aphids. There is nearly no search left. More aphids change little.

::: figure fig:l1-09-time-for-meals {fig=l1-09-time-for-meals width=1 alt="Four panels with the same plant and one ladybird. Under each plant a bar stands for one day of 660 minutes, with the part for meals filled. Panel a: 1 aphid, 6 meals, 60 minutes filled. Panel b: 5 aphids, 22 meals, 220 minutes filled. Panel c: 20 aphids, 44 meals, 440 minutes filled. Panel d: 50 aphids, 55 meals, 550 minutes filled."}
The bar is one day. The dark part is time for meals, and the white part is time for search. The numbers are made up and belong to the table below.
:::
:::

Fill in a table by hand, with made-up numbers. A ladybird is active for 660 minutes. In one minute it searches one hundredth of a plant. Each aphid costs 10 minutes of handling, and a new aphid comes in the place of each eaten one. Start with one aphid on the plant and guess 6 meals. They take $6 \times 10 = 60$ minutes, so 600 are left for search. In 600 minutes the ladybird searches the plant $600/100 = 6$ times, and it finds the one aphid 6 times. The guess was right.

| Aphids on the plant | Meals | Minutes for meals | Minutes for search | Found: search × aphids / 100 | Meals for each aphid on the plant |
| --- | --- | --- | --- | --- | --- |
| 1 | 6 | 60 | 600 | 6 | 6.0 |
| 2 | 11 | 110 | 550 | 11 | 5.5 |
| 5 | 22 | 220 | 440 | 22 | 4.4 |
| 10 | 33 | 330 | 330 | 33 | 3.3 |
| 20 | 44 | 440 | 220 | 44 | 2.2 |
| 50 | 55 | 550 | 110 | 55 | 1.1 |

Check two rows yourself. Then read the last column: the more aphids there are, the smaller is the danger for each.

## The formula behind the table

Now let letters stand for the numbers. There are $N$ prey within reach. The eater searches the share $a$ of the place in each unit of time, the *search rate*. One meal costs the handling time $h$. In the time $t$ the eater takes $E$ prey.

::: derivation der:l1-09-disc-equation (Meals from two kinds of time) {lean="none: a step in a model of one eater"}
The meals take the time $hE$, so $t - hE$ is left for search. In this time the eater finds
$$ E = aN\,(t - hE). $$
Bring the two terms with $E$ to one side, $E + ahNE = aNt$, and divide by $1 + ahN$:
$$ E = \frac{aNt}{1 + ahN}. $$ {#eq:l1-09-disc}
:::

::: model mod:l1-09-functional-response (The disc equation of Holling) {lean="none: a model of one eater, not a statement of mathematics"}
One eater searches at a steady rate $a$ and spends the time $h$ on each prey. It does nothing else, and the number $N$ of prey does not fall. Then it takes $E = aNt/(1 + ahN)$ prey in the time $t$. The model fails when the prey runs out, when the eater rests or is full, and when it learns to look for one kind of prey.
:::

For the row with 20 aphids it gives $0.01 \times 20 \times 660/(1 + 0.01 \times 10 \times 20) = 132/3 = 44$ meals, as in the table. Look at two limits. When $N$ is small, $ahN$ is much smaller than 1, and $E$ is about $aNt$: twice the prey gives twice the meals. When $N$ is large, the 1 no longer counts, and $E$ comes close to $t/h$. In the table that is $660/10 = 66$ meals.

The relation between the number of prey and the number that one eater takes in a given time is its **functional response**. The curve of @eq:l1-09-disc bends from the start, and ecologists call it type II. In type I the meals rise along a straight line up to a sudden limit, as in an animal that filters water while it eats. In type III the curve is shaped like an S, for example because the last few prey sit in good hiding places.

## The ladybirds again

@fig:l1-09-ladybird-meals shows the data at two temperatures, with the formula as lines. We chose $a$ and $h$ so that the sum of the squared distances to the six means is as small as possible.

::: figure fig:l1-09-ladybird-meals {fig=l1-09-ladybird-meals width=1 alt="Two graphs side by side. Left: aphids eaten in one day against aphids in the dish, from 0 to 128. At 25 degrees the dots rise from 4 to 73.5 along a line that bends. At 15 degrees they rise from 3.4 to 19.7 along a line that becomes nearly flat. Right: the share eaten against the same axis. At 25 degrees it stays near 0.9 up to 32 aphids and falls to 0.57 at 128. At 15 degrees it falls from 0.84 to 0.15."}
Meals of one adult ladybird in one day. Each dot is the mean of five replicates, and each bar is one standard error to both sides. The lines are @eq:l1-09-disc fitted to the means. Data set `ladybird-meals`, from Altaf and others [@altaf2025].
:::

At 15 °C the fit gives a search rate of 0.95 per day and a handling time of 0.041 day.

::: example ex:l1-09-cold-ladybird (Thirty-two aphids at 15 °C)
With $a = \qty{0.95}{1/d}$, $h = \qty{0.041}{d}$, $t = \qty{1}{d}$ and $N = 32$ the formula gives
$$ E = \frac{aNt}{1 + ahN} = \qty{13.5}{}. $$
The mean in the dishes was 13.2. The limit is $t/h = 24$ aphids a day.
:::

At 25 °C the fit gives nearly the same search rate, 1.08 per day, and a handling time of 0.0064 day. In minutes this is 9 against 59. In this model the warm ladybird does not find aphids much faster. It is ready for the next one much sooner.

Be careful with these numbers. Nobody held a stopwatch, so $h$ holds all that makes a meal long, such as digestion and rest. The aphids in the dish were not replaced, and a formula that allows for this gives a search rate one and a half to two and a half times as high. This is also why the upper line on the right of the figure starts a little above 1, which no real share can do. At 25 °C the limit would be about 157 aphids a day, beyond the 128 that were tested, so do not trust it. The paper prints other values, and the README of the data set compares them.

## What follows for the eaten

A share that falls means safety in numbers. With 16 aphids at 15 °C each aphid had a chance of 0.59 to be eaten that day. With 128 it had 0.15. The one eater was busy.

So one eater cannot hold down an outbreak. Its meals level off while the prey still grows. More eaters must come from elsewhere or breed, and a ladybird needs weeks for that where an aphid needs days. This delay is one road to the outbreaks of Chapter 7, Limits on numbers. For a farmer it means that enemies should be in the field before the aphids are many.

::: check chk:l1-09-half-the-limit
In the made-up table, at how many aphids does the ladybird reach half of the limit of 66 meals? What share of its day is then search?
:::

::: check chk:l1-09-read-the-curves
Look at @fig:l1-09-ladybird-meals. At which number of aphids do the two temperatures differ least, and why does the handling time matter so little there?
:::

An eater has a limit, and many aphids live through its day. A plant that was bitten also lives on. What does it do next?
