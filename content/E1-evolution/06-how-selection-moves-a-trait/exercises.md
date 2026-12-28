---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write a table of copies before you use a formula, and give each answer a sentence about the animals or plants. Numbers without a source are made up for the exercise.

::: exercise exr:e1-06-snails-by-hand {level=1 kind=computation}
Of 1,000 newborn snails, 250 are $AA$, 500 are $Aa$ and 250 are $aa$. Thrushes leave 80, 60 and 40 of each hundred alive. Make the table of one generation. What is the share of $A$ among the survivors, and by how much did it change?
:::

::: exercise exr:e1-06-kinder-year {level=1 kind=context}
In the next year there are few thrushes, and the three survivals of the snails are 0.96, 0.72 and 0.48. Predict, before you calculate, whether the share of $A$ changes more, less or as much as with 0.80, 0.60 and 0.40. Give the reason.
:::

::: exercise exr:e1-06-read-the-shape {level=1 kind=data}
The table gives the part of each class of a fish that lived through one summer. Name the shape of selection in each lake.

| Length | 4 cm | 6 cm | 8 cm | 10 cm | 12 cm |
| --- | --- | --- | --- | --- | --- |
| Lake 1 | 0.20 | 0.35 | 0.50 | 0.55 | 0.70 |
| Lake 2 | 0.60 | 0.35 | 0.20 | 0.40 | 0.65 |
| Lake 3 | 0.25 | 0.50 | 0.60 | 0.45 | 0.20 |
:::

::: exercise exr:e1-06-early-and-late {level=2 kind=computation}
An allele $A$ is dominant and helpful: $w_{11} = w_{12} = 1$ and $w_{22} = 0.5$.

1. Find $\Delta p$ when $p = 0.2$.
2. Find $\Delta p$ when $p = 0.8$.
3. The factor $pq$ is the same in both cases. Why are the two changes so different?
:::

::: exercise exr:e1-06-find-balance {level=2 kind=computation}
The relative fitness values of three genotypes are $w_{11} = 0.8$, $w_{12} = 1$ and $w_{22} = 0.4$.

1. Find the balance $p_\mathrm{e}$.
2. Show that $\Delta p = 0$ there.
3. Find the shares of the three genotypes among the newborn, and the mean fitness. Could the population reach a mean fitness of 1?
:::

::: exercise exr:e1-06-three-harvests {level=2 kind=data}
A breeder selects tomatoes for sweetness over three generations and notes, in the same unit, the selection differential and the response.

| Generation | $S$ | $R$ |
| --- | --- | --- |
| 1 | 4.0 | 1.3 |
| 2 | 3.8 | 1.0 |
| 3 | 4.2 | 1.3 |

Estimate the heritability from all three generations together. Why is this better than to use the first one only? What would you suspect if the fourth generation gave $S = 4.0$ and $R = 0.1$?
:::

::: exercise exr:e1-06-birth-classes {level=2 kind=data}
Four classes from the London hospital [@karn1951; @coop2020]:

| Weight at birth | 1.4 kg | 2.3 kg | 3.4 kg | 4.5 kg |
| --- | --- | --- | --- | --- |
| Babies | 69 | 372 | 2,103 | 96 |
| Deaths | 47 | 27 | 42 | 7 |

1. Find the deaths in each hundred for each class.
2. Set the best of the four classes to the fitness 1 and find the relative fitness of the others.
3. One death more or less in the heaviest class would change its value by how much? What does this say about the right end of the curve?
:::

::: exercise exr:e1-06-price-table {level=2 kind=computation}
Three birds have the wing marks $z = 1$, $3$ and $5$. They leave $w = 1$, $2$ and $3$ young, whose mean values are 1, 3 and 4. Find both parts of Price's equation and their sum. Check the sum by finding the mean of the six young directly.
:::

::: exercise exr:e1-06-chicks-and-food {level=2 kind=context}
Swallows with long wings have chicks with long wings. One person says "alleles", and another says "good feeding places". Design a study on wild nests that can decide between them. State the comparison, the control, and the result that each person expects.
:::

::: exercise exr:e1-06-milk {level=2 kind=estimation}
A herd gives about 6,000 kg of milk a year for each cow. Breeding from the best cows and from the sires of good cows gives a selection differential of about 500 kg. The heritability is near 0.3, and a generation of cattle takes about 5 years. Estimate how many years it takes to add 1,500 kg. Name one reason why the true time could be longer.
:::

::: exercise exr:e1-06-lethal-rule {level=3 kind=derivation}
Derive @eq:e1-06-lethal-share from @prop:e1-06-allele-change.

1. Put $w_{11} = w_{12} = 1$ and $w_{22} = 0$ into the formula, and show that the new share of $a$ is $q/(1 + q)$.
2. Show that one divided by the share grows by 1 in each generation.
3. Use step 2 to write the share after $t$ generations.
:::

::: exercise exr:e1-06-worst-in-the-middle {level=3 kind=derivation}
Now let the heterozygote do *worst*: $w_{11} = w_{22} = 1$ and $w_{12} = 0.8$.

1. Show that the bracket of the formula is $0.2\,(p - q)$.
2. What happens to a population that starts at $p = 0.45$, and to one that starts at $p = 0.55$?
3. There is a balance at one half. How does it differ from the balance of the flies?
:::

::: exercise exr:e1-06-harder-choice {level=3 kind=computation sim=breeder}
Use the simulation `breeder`, or the table in its folder `out`.

1. Predict the response for the heritability 0.5 when the breeder keeps one half, one fifth and one twentieth of the animals. The selection differentials of a bell-shaped trait are about 0.80, 1.40 and 2.06 standard deviations.
2. Run the program with `-keep 0.5` and `-keep 0.05` and compare.
3. A breeder with 500 animals keeps the best 5 each year. The first response is large. Give two reasons why this can be a poor plan over 20 generations.
:::

::: exercise exr:e1-06-two-lines {level=3 kind=context}
Plan an experiment that selects a fast-growing plant, such as a mustard, for the height at flowering over five generations. Say how many lines you keep, which plants become parents in each, what your control is, and what you hold constant. Then say what you conclude if (a) the tall line rises and the control stays, (b) both rise by the same amount, (c) neither moves.
:::

::: exercise exr:e1-06-stags {level=3 kind=context}
On the island of Rum, antler size is heritable, and stags with large antlers leave more young, but antlers did not grow in nearly 30 years [@kruuk2002]. A friend concludes: "So the breeder's equation is wrong." Judge the claim. Say which condition of @prop:e1-06-breeders-equation may have failed, and propose one measurement that would test the explanation with food.
:::
