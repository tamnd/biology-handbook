---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:b1-08-count-the-tenths {level=1 kind=computation}
A made-up soup holds 50,000 living cells of one kind in each gram. At a certain heat their $D$ is \qty{2}{min}.

1. How many are left in a gram after \qty{8}{min}?
2. A pot holds \qty{1}{kg} of the soup. How long until about one living cell is left in the whole pot?
:::

::: exercise exr:b1-08-pass-or-stay {level=1 kind=data}
Say for each whether it passes a filter with gaps of 0.22 µm.

| Thing | Length | Width |
| --- | --- | --- |
| a cell of baker's yeast | 5 µm | 5 µm |
| *E. coli* | 3.0 µm | 1.3 µm |
| a coronavirus | 0.09 µm | 0.09 µm |
| tobacco mosaic virus | 0.3 µm | 0.018 µm |
| a made-up thin bacterium of a river | 1.5 µm | 0.15 µm |
| salt in water | below 0.001 µm | below 0.001 µm |

Which number decides, the length or the width?
:::

::: exercise exr:b1-08-nectar-at-seventy {level=2 kind=data}
In the nectar at \qty{70}{°C} the counts were 30,000,000 living cells in a millilitre at the start, 1,800 after half a minute, and 10 after one minute. After two minutes no colony was found.

1. How many tenfold steps happened in the first half minute, and how many in the second?
2. Give $D$ for each half. Did the killing slow down?
3. What would the rule predict for two minutes, if you go on with the second half? Is "no colony found" in agreement with it?
4. Give two different reasons for a slower second half.
:::

::: exercise exr:b1-08-high-camp {level=2 kind=estimation}
At a camp at 4,000 metres water boils at about \qty{87}{°C}. Use the two lines of @fig:b1-08-heat-lines.

1. Growing cells of K-12 have a $D$ of \qty{5.67}{min} at \qty{56.3}{°C}, and a tenth of it for each \qty{4.11}{°C} more. What do you get for \qty{87}{°C}? How far can you trust it?
2. Spores of *Geobacillus* have a $D$ of \qty{0.90}{min} at \qty{125}{°C}, and ten times more for each \qty{8.66}{°C} less. What do you get for \qty{87}{°C}?
3. Is boiled water at the camp safe to drink? Can the doctor of the camp sterilise a needle in the pot?
:::

::: exercise exr:b1-08-tough-few {level=2 kind=computation}
In a made-up liquid there are 1,000,000 cells. Of these, 1,000 are tough. The tough ones have a $D$ of \qty{5}{min} and all others a $D$ of \qty{0.5}{min}.

1. How many of each kind live after 2, 5 and 10 minutes?
2. Sketch the logarithm of the total against time.
3. A student has measured only during the first two minutes and draws the line on. What will the student say about ten minutes, and how wrong is it?
:::

::: exercise exr:b1-08-silent-strip {level=2 kind=context}
A clinic puts a strip with spores of *Geobacillus* into its steam oven with each load. A second strip from the same bag is never heated. Both go into broth in a warm room. What do you conclude in each case?

| Case | Strip from the oven | Strip that was not heated |
| --- | --- | --- |
| A | nothing grows | grows |
| B | grows | grows |
| C | nothing grows | nothing grows |
:::

::: exercise exr:b1-08-daylight-repair {level=2 kind=context}
You suspect that daylight helps bacteria to recover after ultraviolet light. A recognised laboratory will do the trial for you with a harmless strain. Plan it. Name the groups, what each is for, what you keep the same, and which result would speak against your idea.
:::

::: exercise exr:b1-08-two-ways-of-milk {level=3 kind=derivation}
The rules name two ways to pasteurise milk: \qty{63}{°C} for 30 minutes and \qty{72}{°C} for 15 seconds. Suppose that $D$ gets ten times shorter for each $z$ degrees more.

1. Show that two treatments with the times $t_1$ and $t_2$ at the temperatures $T_1$ and $T_2$ kill the same number of tenths when $t_1/t_2 = 10^{(T_2 - T_1)/z}$.
2. For which $z$ do the two ways kill the same?
3. Compare with $z$ for the cells of K-12. Why is it bold to use this number for each microbe in milk?
4. Now take a spore with $z = \qty{8.66}{°C}$. Which of the two ways is harder on it?
:::

::: exercise exr:b1-08-clear-by-luck {level=3 kind=data}
In Tyndall's first trial with short heatings 12 of 24 vessels stayed clear. In a later one 9 of 10 did.

1. Suppose that living spores that are left are spread over the vessels by chance. One is enough to make the tea cloudy. Which mean number of living spores for each vessel fits the first trial? Use the Poisson rule of Volume F4 for zero events.
2. Do the same for the second.
3. Four vessels were boiled for ten minutes, and all went cloudy. If their mean had been 0.1 spores as well, how likely would that be?
4. Tyndall used many vessels for each trial and not one. Say in two sentences what one vessel would have told.
:::

::: exercise exr:b1-08-doubt-the-street {level=3 kind=context}
A critic of Koch says: "Perhaps the people on the Hamburg side of the street were poorer, and poor people fall ill more easily."

1. Which of the observations in the text speaks most strongly against this, and why?
2. Which further numbers would you look for in the old records? Name three.
3. The outbreak in Altona in the winter came after its filter had been disturbed. What does this add that the street does not show?
4. Today nobody may leave a city without a filter to see what happens. How could you still test a new way of cleaning water in a fair way?
:::
