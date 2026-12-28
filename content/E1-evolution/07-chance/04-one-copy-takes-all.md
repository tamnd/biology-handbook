---
title: One copy takes all
---

In a small village there are 20 families, and each has a different surname. A child takes the name of the father. Some fathers have only daughters, some have no children, and one has four sons. Nobody chooses a name because it is a better name. Come back after a hundred generations with no newcomers, and only a few names are left. Wait longer, and there is one.

The copies of a gene in a population do the same. One generation has $N$ copies, and some of them leave no copy in the next. The lines of the others go on, and some of these end later. The number of lines can only fall, because no old line ever starts again. In the end all copies come from one.

@fig:e1-07-lines-of-descent draws it for six copies. Read it from the bottom, which is today, and go up. Two copies today may have the same parent copy. Then their lines join. Go up far enough and all six lines have joined in one copy of long ago.

::: figure fig:e1-07-lines-of-descent {fig=e1-07-lines-of-descent width=0.9 alt="A grid of dots with nine rows and six dots in each row. The top row is marked long ago and the bottom row today. Thin lines join each dot to its parent dot in the row above. Thick lines mark the ancestors of the six dots of today. Going up, the thick lines join, from six to four, to three, to two, and at last to a single dot near the top. All other lines end on their way down."}
Lines of descent of six gene copies through nine generations, an example with made-up draws. Each dot is a copy, and a line joins it to the copy that it came from. Follow the thick lines up from today: they join until one copy is left. Its five neighbours of that time have no copies today.
:::

What does this mean for a variant? If that one ancestor carried the red variant, then all copies today are red, unless a new [[mutation>]] came in on the way. If it carried the white one, all are white.

::: definition def:e1-07-fixation (Fixation) {lean="none: a term of biology, not a statement of mathematics"}
A variant reaches **fixation** in a population when every copy of the gene in the population is of that variant. We say that the variant is *fixed*, and its share is 1.
:::

The word sounds firm, but it holds for one population at one time. A mutation can make a new variant tomorrow, or a visitor can bring an old one.

## Which copy will it be?

Here is the main question. Among the $N$ copies of today, which one will be the ancestor of all? If no variant is better, nothing marks one copy out. Every copy has the same chance, 1 in $N$. Now 4 of 20 copies are red. The chance that the winner is a red one is 4 in 20, or 0.2. That is the share of red today.

::: proposition prop:e1-07-fixation-is-share (The chance of fixation equals the share) {lean="none: one step from the two propositions before it, written out in the proof"}
Under the assumptions of @prop:e1-07-mean-share-stays, a neutral variant with the share $p$ now will be fixed at some later time with the chance $p$. It will be lost with the chance $1 - p$.
:::

::: proof
By @eq:e1-07-variety-falls the expected variety goes to 0 as the generations pass. So after a long enough time each population has only one variant, with a chance as close to 1 as we like. In such a population the share of our variant is 1 if it is fixed and 0 if it is lost. Let $f$ be the chance that it is fixed. The expected share at the end is $f \times 1 + (1 - f) \times 0 = f$. By @prop:e1-07-mean-share-stays the expected share has never changed, so it is still $p$. Therefore $f = p$.
:::

The proof uses both rules of this chapter. The first says where the mean is. The second says that in the end nothing is left between 0 and 1. Together they leave one answer.

::: example ex:e1-07-new-mutation (One new copy)
A mutation makes one new neutral copy in a population of $N = 20$ copies. Its share is $1/20 = 0.05$. It will take over with a chance of 0.05, and it will be lost with a chance of 0.95.

Often the end comes at once. The new copy is missing from the next generation if none of the 20 draws takes it. One draw misses it with a chance of $19/20 = 0.95$, and all 20 draws miss it with a chance of $0.95^{20} = 0.36$. So more than one third of all new neutral variants are gone after one generation.

In a population of $N = 1{,}000$ copies the chance to take over is only 0.001. The chance to be lost in the first generation is $0.999^{1000} = 0.37$, almost the same as before.
:::

That answers the second question of your prediction. The chance is 4 in 20, or 0.2. The simulation gave 0.2068 in 10,000 runs, as close to 0.2 as this number of runs lets you expect.

## Slow, silent and everywhere

How long does it take? For the variants that do get fixed, the time is of the order of twice $N$ generations. A cup of 20 needs some tens of generations. In a population of a million it takes millions of generations, far longer than most populations stay the same size. So fixation by chance in a large population is slow. It is not rare for this reason, because in a large population many new neutral mutations begin at the same time. Volume E6 puts these two facts together and finds a clock in them.

Notice that the variant did not help anyone. Still, at some places in the DNA every living member of a species carries the same letter, and at many of these places chance is a good enough explanation. When you see that all members of a species share a feature, you have not yet shown that the feature is useful.

::: check chk:e1-07-lost-or-fixed
A neutral variant has a share of 0.7 in a population of rare snails. Give the chance that it is fixed in the end and the chance that it is lost. Does your answer change if the population has 50 copies or 5,000? What does change?
:::

::: check chk:e1-07-read-lines
In @fig:e1-07-lines-of-descent, find the row in which only two of the six copies are ancestors of the copies of today. What happened to the lines of the other four?
:::

::: check chk:e1-07-shared-feature
All members of a species of beetle have the same letter at one place in the DNA. A student says, "So this letter must be useful." Name another explanation, and say what you would look at next.
:::
