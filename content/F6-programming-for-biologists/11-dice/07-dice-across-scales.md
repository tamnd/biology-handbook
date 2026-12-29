---
title: Dice across scales
---

Chance decides over a pea, and it decides over a letter of your DNA. What changes is how often it throws and how rare the hit is.

| Who throws | Throws | Chance of a hit | Hits expected |
| --- | --- | --- | --- |
| One pod of eight peas | 8 | $\frac{1}{4}$ | 2 wrinkled peas |
| Your lab with the real die | 120 | $\frac{1}{6}$ | 20 for each face |
| Our bootstrap, 10,000 rounds with ten birds | 100,000 | $\frac{1}{10}$ | 10,000 for each bird |
| Weldon's dice [@dimitriadis2016dice] | 315,672 | $\frac{1}{3}$ | 105,224 fives and sixes |
| The DNA that a child gets from two parents | about 6 billion letters | about 1 in 83 million | about 73 new changes |

The last row comes from two counts. One copy of the human genome has 3.055 billion letters [@nurk2022], and a child gets two copies. In families from Iceland, a letter was newly changed in a child with a chance of about $1.2 \times 10^{-8}$ [@kong2012]. The product is about 73.

The more throws there are, the closer the share of hits keeps to its middle value. A hundred times as many throws make it ten times steadier. In a single pod nearly anything can happen. In a field of a million peas the share of wrinkled ones is so near to a quarter that nobody would think of chance. Chance is still there in each pea.

The generator of Go could serve all these rows. And yet it follows a rule. When a plant forms a pod, there is no seed number that somebody could write down and use again. Do not take the picture for the plant.

::: check chk:f6-11-funnel
The share of wrinkled peas in pods of 8 strays by about 15 percentage points (one standard deviation). By how much does it stray in samples of 800 peas?
:::
