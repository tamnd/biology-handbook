---
title: More are born than can live
---

On 20 August 1944 the United States Coast Guard put 29 reindeer, *Rangifer tarandus*, ashore on St Matthew Island, a treeless island of about \qty{330}{km^2} in the Bering Sea. There were 24 females and 5 males [@klein1968]. The island had a thick carpet of lichen, no wolves, and after the war no people. In 1957 there were 1,350 reindeer [@griffin2004]. In the summer of 1963 there were 6,000 [@klein1968]. Then came a winter with much snow. When David Klein returned in 1966 he counted 42 animals, and all but one were female [@klein1968]. @fig:e1-02-malthus-reindeer draws the four counts.

::: figure fig:e1-02-malthus-reindeer {fig=e1-02-malthus-reindeer width=1 alt="Two charts. The left chart shows Malthus's two series over six steps. Red dots for people go 1, 2, 4, 8, 16, 32, 64 and curve upward. Grey dots for food go 1, 2, 3, 4, 5, 6, 7 along a straight low line. The right chart shows the number of reindeer on St Matthew Island by year. Dots stand at 29 in 1944, 1350 in 1957, 6000 in 1963 and 42 in 1966. A line joins the dots, rises ever faster to the top in 1963 and then drops almost straight down."}
Growth by multiplying meets a limit. **(a)** The two series of Malthus: people multiply by two at each step, and food adds one. **(b)** The reindeer of St Matthew Island, with the four counts as dots [@klein1968; @griffin2004]. The lines between the dots are only a guide.
:::

The first nineteen years show the rule, and the last three show what every such rule must meet. Take the rule first.

## Adding and multiplying

A pair of animals that leaves two young has replaced itself. A pair that leaves more starts a growth that feeds on itself, because the young have young too. When each step multiplies the number by the same factor, the numbers form a geometric series.

::: definition def:e1-02-geometric-increase (Geometric increase) {lean="none: a name for a series, with nothing to prove"}
A **geometric increase** is a growth in which the number is multiplied by the same factor in each equal step of time. In words: the number after some steps is the first number times the factor, taken once for each step. In symbols, with the first number $N_0$, the factor $R$ and $n$ steps,
$$ N_n = N_0 R^n. $$ {#eq:e1-02-geometric}
:::

Volume F1, Chapter 12 calls the same rule [[exponential-growth>]] when time runs smoothly. The factor can be small and the end is the same.

::: example ex:e1-02-reindeer (The factor of the reindeer)
The herd went from 29 to 6,000 in 19 years. By which factor did it grow each year, if the factor was the same each year?

The whole growth is $6000/29 \approx 207$ times. The yearly factor, multiplied by itself 19 times, must give 207. So
$$ R = 207^{1/19} \approx 1.32. $$
That is a gain of about 32 percent each year. The herd doubled about every two and a half years.

Now let the same factor run on for 37 more years, to the year 2000. The herd would have $6000 \times 1.32^{37}$ animals, which is about 170 million, or half a million on each square kilometre. No island can hold them. The growth had to stop, and the only open question was how.
:::

Thomas Malthus made this point about people in 1798. "Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio" [@malthus1798]. Subsistence means food. In his numbers a people doubles every twenty-five years, as 1, 2, 4, 8, 16, while the food at best adds one equal part, as 1, 2, 3, 4, 5. After a century a land of 7 million people would have 112 million mouths and food for 35 million.

Malthus was wrong about some things. Food for people has grown faster than he thought, and in many countries people choose to have few children. But look at which part of his argument Darwin and Wallace took. Wild animals cannot sow more fields and cannot plan their families. For them the first half of the argument is enough: any population that multiplies must meet a limit of food, room or enemies.

::: example ex:e1-02-elephants (Darwin's slowest breeder)
Darwin chose the elephant, because he thought it the slowest breeder of all animals. He let a pair have three pairs of young between the ages of 30 and 90, and he wrote that after five hundred years there would be fifteen million elephants [@darwin1859]. Check him. Suppose that each pair has one pair of young at the age of 30, one at 60 and one at 90. Count the pairs born at each step of 30 years. Each new number is the sum of the three numbers before it:
$$ 1,\ 1,\ 2,\ 4,\ 7,\ 13,\ 24,\ 44,\ 81,\ \ldots $$
After sixteen steps, at year 480, this gives about 21,000 living pairs, or about 42,000 elephants. That is far from fifteen million. In the last edition he changed it to nearly nineteen million after about 750 years [@darwin1872], which does not follow from his rules either [@podani2018]. His conclusion stands, because it does not rest on the exact year. Any factor above one is enough.
:::

## Who fills the gap between born and living

In a population that stays about the same size, each pair leaves on average two young that live to breed. A pair that has hundreds of eggs loses almost all of them. Darwin watched it on a small piece of ground. He dug and cleared a plot three feet long and two wide and marked every wild seedling that came up. Of 357 seedlings, 295 were destroyed, "chiefly by slugs and insects" [@darwin1859]. Only 62 were left, about one in six.

::: definition def:e1-02-struggle (Struggle for existence) {lean="none: a term for what happens to living things, not a mathematical statement"}
The **struggle for existence** is the whole of the limits that keep most of the young of a species from living and breeding. Among them are hunger, cold, drought, illness, enemies, and others of the same species.
:::

The word "struggle" misleads. Darwin asked his readers to take it in a wide sense. A plant at the edge of a desert "is said to struggle for life against the drought" [@darwin1859], and it fights with nobody. The slug that eats one seedling and leaves the next is part of the struggle, and so is the snow on St Matthew Island. Most of the struggle has no fight in it.

::: evidence ev:e1-02-reindeer-crash (What stopped the reindeer?)
*Question.* Did the herd of St Matthew Island stop growing because it had reached a limit of food, or did an accident of the weather kill it?

*Method.* Klein studied the herd and its plants in 1957, 1963 and 1966. He counted the reindeer, weighed adults, and recorded how many females had young with them and how much lichen was left [@klein1968].

*Observation.* The herd was not an experiment and has no control island. The state of the animals before the winter stands in its place.

*Result.* Between 1957 and 1963 the mean body mass of adults fell by 38 percent in females and by 43 percent in males. The yearly gain of the herd fell from about 29 percent to 17 percent. The lichen, the food of the winter, was almost gone. In the winter of 1963 to 1964 almost the whole herd starved [@klein1968].

*Rules out.* It rules out that the winter was the whole cause. The adults were already lighter and had fewer young in the summer before the snow.

*Open.* Nobody was there in that winter. The months of the deaths and the share due to the snow are inferred from the remains and from weather records of other islands.
:::

So the wild has something in the place of the breeder. It is not a person and it holds no measure. It is the plain fact that most are lost. Now one question is left, and it is the question of Wallace in his fever: are the ones that live a random sample of the ones that were born?

::: check chk:e1-02-factor
A pair of sparrows founds a population on an island. The number is multiplied by 3 each year. How many birds are there after four years? After how many years are there more than a thousand?
:::

::: check chk:e1-02-any-factor
A friend says that Malthus's argument works for mice and flies, but not for whales, which have one calf every two or three years. What do you answer?
:::
