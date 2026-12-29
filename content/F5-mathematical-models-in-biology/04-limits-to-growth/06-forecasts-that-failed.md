---
title: Forecasts that failed
---

In 1845 a teacher of mathematics in Brussels wrote down the largest number of people that Belgium could ever hold: 6.6 million. Today nearly twice as many live there.

## Three ceilings for one country

The teacher was Pierre-François Verhulst. Verhulst had read Malthus, who feared a population that doubles while its food does not [@malthus1798]. In a short paper of 1838 came the answer: growth meets a resistance that rises with the crowd [@verhulst1838]. It is the first print of our equation. The second paper gave the curve its name, *logistique*, and used three counts to work out the ceiling [@verhulst1845]. Two years later Verhulst changed the resistance term and did it again [@verhulst1847].

| Year of the paper | Rule | Ceiling for Belgium |
|---|---|---|
| 1838 | logistic | 8.4 million (worked out from its table by Nicolas Bacaër) |
| 1845 | logistic | 6.6 million |
| 1847 | another rule | 9.4 million |

The three numbers come from one country and nearly the same counts [@bacaer2011]. Belgium had 4.8 million people then. All the data lay far before the bend, and you know from the last section what this does to a ceiling. In 2024 the country had 11.85 million people [@worldbankbel]. No ceiling of the three has held.

## The curve of 1920

Then the equation was forgotten for most of a century. In 1920 Raymond Pearl and Lowell Reed found it again, without knowing of Verhulst [@pearlreed1920]. They drew the curve through three counts of the people of the United States, those of 1790, 1850 and 1910. It also passed close to the ten counts between. The ceiling came out at 197 million (@fig:f5-04-census). The turning point fell in 1914, so the country seemed to have passed its fastest growth.

::: figure fig:f5-04-census {fig=f5-04-census width=1 alt="A graph of people in the United States in millions, from 0 to 350, against the years 1780 to 2030. Thirteen filled dots, from 3.9 in 1790 to 92 in 1910, lie on an S-shaped curve. The curve goes on as a dashed line and levels off below a thin line at 197 million, the ceiling of 1920. Hollow dots after 1910 lie on the dashed line until 1950, at 151 million, and then rise above it to 329 million in 2020."}
The people of the United States (48 states and the capital) and the curve of 1920. Filled dots are the counts that Pearl and Reed had, hollow dots came later. Up to 1950 the forecast holds. Then the count goes through the ceiling.
:::

In 1930 the forecast was 122.4 million, and the census found 122.8. In 1950 it was 148.7 against 150.7. For thirty years the forecast stayed within 4 percent. In 1960 the count lay 12 percent above the curve. In 1970 it passed the ceiling. In 2020 it stood at 329 million, 73 percent above the forecast [@wikistates].

::: example ex:f5-04-turning-year (The turning point of 1914)
Count in millions and in years from 1790. The curve has $r = \qty{0.0313}{yr^{-1}}$, $K = 197.3$ and $N_0 = 3.93$. By @eq:f5-04-half-time half the ceiling comes after
$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0} = \qty{124}{yr}. $$
So the model puts the turn in $1790 + 124 = 1914$, as the paper says. The free places for each person were 49 in 1790 and 1.1 in 1910. The counts had reached the middle of the curve, no further.
:::

## What went wrong

The arithmetic was right, and so was the fit. The trouble is in one small letter. The equation takes $K$ as a constant. But $K$ is made of births, deaths and what crowding does to them. These depend on farming, medicine, law and what people want from their lives, and all of that changed after 1920.

Pearl and Reed knew it. They called their curve "a rough first approximation". In a note they said that it holds only if ways of living and of farming do not change [@pearlreed1920]. Later the curve was praised as a law of growth, and the debate about it helped to make the science of populations [@kingsland1982].

For thirty years after 1920 each census seemed to confirm the law. But a forecast that holds so far is a fit with more dots. It is not a proof either.

## Three questions for each ceiling

When you meet an S-shaped curve with a ceiling, for a fish stock, a city or a new gadget, ask:

1. Do the data go past the bend? If not, the ceiling is a guess.
2. What is the crowding, and did anybody test it by changing the conditions?
3. Will $r$ and $K$ stay the same for as long as the forecast runs?

For the yeast you can answer yes to all three. The run is complete, the liquid was changed in an experiment, and a day in the same flask is short. For the country of 1920 you can answer yes to none. So the same equation is a good model of the one and a poor prophet of the other. A model is right or wrong for a purpose, as Chapter 1 said.

::: check chk:f5-04-belgium
Verhulst used counts of 3.6, 4.2 and 4.8 million. By how much did Belgium grow in each fifteen years? Why do such numbers hardly tell where growth will end?
:::
