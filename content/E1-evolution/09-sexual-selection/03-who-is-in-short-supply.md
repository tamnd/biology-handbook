---
title: Who is in short supply?
---

A female fruit fly stores the sperm of a mate, and she can lay eggs for days without a second one. Each egg is a large cell full of yolk. A male makes cells that are little more than a nucleus and a tail, and he leaves after the mating. Does it follow that a male gains more from many mates than a female does? This was long told as a simple truth. The way to it leads through one line of arithmetic, one famous experiment with a fault, and one insect that turned the question round.

## Each young has one mother and one father

::: proposition prop:e1-09-same-total (Both sexes have the same total) {lean="none: a count of parents, one line of arithmetic"}
Let each young of a population have exactly one mother and one father in the population. Then all males together have as many young as all females together. If there are as many males as females, the mean number of young for each male equals the mean number for each female.
:::

::: proof
Count the young once by their mothers and once by their fathers. Both counts reach each young once, so both give the number of all young. Divide each count by the same number of adults, and the two means are equal.
:::

So "males have more young than females" cannot be true in a population with equal numbers. What can differ is the *spread* around the mean.

::: example ex:e1-09-seal-spread (Few fathers, many mothers)
Take 100 male and 100 female elephant seals and let each female have one pup. The means are $100/100 = 1$ pup for a male and 1 pup for a female.

Now let 4 males father 85 of the pups, as in @fig:e1-09-few-males. Each of the four has on average $85/4 = 21.25$ pups. The other 96 males share 15 pups, which is $15/96 = 0.156$ for each.

Every female has 1. Among males the numbers run from 0 to more than 20. A trait that moves a male from the second group to the first multiplies his young by more than a hundred: $21.25/0.156 = 136$. No trait can do this for a female here.
:::

A large spread does not by itself show sexual selection, because luck also makes a spread. But without a spread there is nothing to select. The spread is an upper limit on how strongly selection can act.

## Bateman's flies

In 1948 Angus Bateman in London asked whether the spread is larger in males of the fruit fly *Drosophila melanogaster*. He could not watch the flies day and night. So he let their young tell him who the parents were.

::: evidence ev:e1-09-bateman (Does a male fly gain more from a second mate?)
*Question.* Does the number of young differ more among males than among females, and does it rise faster with the number of mates?

*Method.* Bateman put three males with three females, or five with five, into a bottle for some days. Each fly carried a different dominant mutation, such as a curled wing or an odd eye. A young fly that showed the marks of two of the adults had to be their child. In all he counted the young of 215 males and 215 females [@bateman1948].

*Control.* Both sexes lived in the same bottles, in equal numbers. A bad bottle would harm both sexes in the same way.

*Result.* Of the males, 21 in 100 had no young at all, and of the females 4 in 100. In the last two of his six series, males with more mates had more young, and females gained almost nothing after the first mate.

*Rules out.* The spread between males was too large to come from poor bottles, because females in the same bottles differed less.

*Open.* The young were counted only if they carried two marks, and the other four series gave a different picture. Both points turned out to matter.
:::

@fig:e1-09-bateman-lines shows the famous graph on the left. This is the panel that textbooks printed for decades. Panel (b) shows what happens when all six series are used, as Brian Snyder and Patricia Gowaty did in 2007 [@snyder2007].

::: figure fig:e1-09-bateman-lines {fig=e1-09-bateman-lines width=1 alt="Two graphs of the number of young against the number of mates, 0 to 3. Panel a, the last two series: the points of the males climb from 0 to 45, 77 and 125 along a steep line, and the points of the females are 0, 71, 65 and 78 along an almost flat line. Panel b, all six series: two lines without points, both climbing, that of the males a little steeper than that of the females; bands around the lines are not drawn."}
Young against mates in Bateman's flies. (a) The means and lines of the last two series, as tabled later [@jones2000]. (b) The lines from all six series together [@snyder2007]. Solid lines and filled dots are males, dashed lines and open dots are females.
:::

Read the slope of a line as "how many more young for one more mate". In panel (a) it is 39.5 for males and 2.4 for females. In panel (b) it is 28.5 for males and 20.8 for females. The ranges of error of these last two overlap, from about 21 to 36 and from about 13 to 29. So a female fly also gains from a second mate, and the claim that she gains nothing came from two of the six series.

::: remark rem:e1-09-bateman-means
The flies of panel (a) also obey @prop:e1-09-same-total. The mean over all 72 males was 67.7 young, and over all 72 females it was 67.4. @exr:e1-09-bateman-means asks you to find both numbers.
:::

## What the critics found

The next fault was in the method itself. A young fly with two mutations is often weak. Some of these flies died before they could be counted, and with them the proof that two parents had mated.

In 2012 Gowaty, Yong-Kyu Kim and Wyatt Anderson repeated the experiment with the same kind of mutations. Young with two marks were too rare, so matings had been missed, and the count of mates was biased [@gowaty2012]. In 2020 the notebooks of Bateman were read again. Only 38 of the 65 bottles fitted the shares that Mendel's rules predict [@hoquet2020]. A method that loses young in this way cannot measure what Bateman wanted to know.

Does the idea fall with the experiment? Not necessarily. An idea needs better tests. In 2023 another team used flies without the harmful marks and *watched* the matings. The number of mates varied more among males, and the slope was steeper for males [@davies2023]. Females in that study seldom mated twice, so it says little about what a female gains. And a survey of 72 studies on 66 animal species, with Bateman's own study left out, found that sexual selection is on average stronger on males. There were many exceptions, and the strength of the difference went with the care for the young [@janicke2016].

So a fair summary has three parts. The famous graph cannot carry the weight that was put on it. The average pattern across animals is still there. And the pattern is no law: it has a cause, and where the cause is absent the pattern should be absent too.

## The cause: what each sex gives

In 1972 Robert Trivers proposed what that cause could be [@trivers1972].

::: definition def:e1-09-parental-investment (Parental investment) {lean="none: a term of biology, not a statement of mathematics"}
**Parental investment** is everything that a parent gives to one young that helps this young to live and that the parent then cannot give to other young. Yolk, milk, time on a nest and risk in its defence all count.
:::

A female that sits on eggs for a month is not ready to mate in that month. If the males do not sit, many ready males meet few ready females. Then females are in short supply, males compete, and females can choose. If the males do the sitting, the same argument runs the other way. What counts is not the size of the sperm by itself but the *time* that each sex spends away from mating.

::: definition def:e1-09-operational-sex-ratio (Operational sex ratio) {lean="none: a ratio of two counts, defined in words"}
The **operational sex ratio** is the number of males that are ready to mate for each female that is ready to mate, at one place and time. It can be far from 1 when the population has as many males as females.
:::

::: example ex:e1-09-who-is-ready (Ready to mate, with made-up numbers)
A population has 100 males and 100 females. After mating a female cares for eggs and young, and on a given day only 10 of 100 females are ready. Males recover fast, and 80 of 100 are ready.

There are $80/10 = 8$ ready males for each ready female. The males compete.

Now let the males take half of the care. Say that 30 females and 45 males are ready. The ratio falls to $45/30 = 1.5$. Nobody was added to the population or removed from it. Only the time for care moved from one sex to the other.
:::

Stephen Emlen and Lewis Oring made this ratio known in 1977 [@emlen1977]. It gives a prediction that a test can break: change the time or the food that each sex needs, and the *same species* should change its roles.

## An insect that changes its roles

In the west of Australia lives a small bush-cricket, *Kawanaphila nartee*, that feeds on pollen. The male gives the female a packet with his sperm and a rich, sticky meal, which she eats. The packet has about 20 percent of his body mass, and he needs five days or more to make the next one [@hare2022]. When flowers are poor in pollen, a male needs longer, and a hungry female wants the meal more. Then males are in short supply.

Darryl Gwynne and Leigh Simmons moved these insects from hunger to plenty in cages in 1990, and the roles turned round [@gwynne1990]. Robin Hare and Simmons did it again, and @fig:e1-09-bush-crickets draws their numbers.

::: evidence ev:e1-09-bush-crickets (Does food decide who competes?)
*Question.* Does the same species show different roles when only the food changes?

*Method.* Six cages of one cubic metre each got 20 males and 20 females. The lot decided which cages got much pollen and which got little. For 21 nights the team counted calling males and matings, and in one cage each night also the refusals [@hare2022].

*Control.* All cages had the same number of each sex, the same size and the same nights. Only the pollen differed, so the difference between cages is a difference of food.

*Result.* With much pollen, about 9.7 males called on a night, and in the watched cage males refused 0.19 ready females on average. With little pollen about 7.4 called, and 0.51 females were refused. There were 6.8 ready males for each ready female with much pollen and 4.3 with little. The authors think that both ratios are too high, because they counted some males as ready that were not.

*Rules out.* It rules out that the roles are a fixed property of the male and the female of this species.

*Open.* The slope of eggs on matings was above zero in males only. In females it was too flat and too uncertain to tell from zero, in both kinds of cage. So the test does not show that females gain from a second mate.
:::

::: figure fig:e1-09-bush-crickets {fig=e1-09-bush-crickets width=1 alt="Two bar charts, each with two bars. Panel a, calling males on a night: 9.65 with much pollen and 7.41 with little pollen. Panel b, ready females refused on a night: 0.19 with much pollen and 0.51 with little pollen. Each bar has a short error bar of one standard error."}
One species with two diets. (a) Males that call on a night, of 20 in a cage. (b) Ready females that were refused on a night in the watched cage. The error bars are one standard error, 0.05 in (a) and 0.01 in (b) [@hare2022].
:::

Compare the two panels. With little food, fewer males offer themselves, and those that do can afford to refuse. The roles did not turn completely in these cages. They moved in the direction that the idea predicts.

::: check chk:e1-09-slope
In a population of beetles the line for males is "4 plus 12 young for each mate", and for females "20 plus 3 young for each mate". How many young does each line predict for one mate and for three? Which sex gains more from a mate?
:::

::: check chk:e1-09-time-out
In a fish the male guards the eggs for two weeks and can mate with several females during that time. Does his care make males scarce? Compare with a male who can care for one clutch only.
:::
