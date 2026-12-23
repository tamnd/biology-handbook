---
title: Selection is slow
---

The last section counted the copies and found almost all of them hidden. Now turn that into a rate. Suppose the programme works as well as it possibly could: it finds every single person who shows the recessive trait, in every generation, and prevents each of them from ever having a child. No affected person leaves any offspring. How fast does the allele frequency fall?

This is a question of population genetics, and Volume E2 works out the answer in full. We take the result and use it; we do not re-derive it here. Removing all the recessive homozygotes in each generation is the strongest possible selection against the allele, a selection coefficient $s = 1$ in the language of E2. Under that pressure the frequency of the recessive allele in the next generation, $q'$, is
$$ q' = \frac{q}{1 + q}, $$ {#eq:g1-16-recurrence}
where $q$ is its frequency now [@griffiths2020]. Each generation divides by a number only a little above one, so each generation takes only a small bite. Starting from a frequency $q_0$, the number of generations needed to bring it down to a lower frequency $q_t$ works out to $1/q_t - 1/q_0$. @fig:g1-16-selection-slow plots the fall.

::: example ex:g1-16-generations (How long to halve a rare allele?)
Take the allele of @sec:most-copies-are-hidden, with $q_0 = 0.01$. The programme prevents every affected person from having children, generation after generation. To halve the frequency, to $q_t = 0.005$, takes
$$ \frac{1}{q_t} - \frac{1}{q_0} = \qty{100}{} $$
generations. At about thirty years to a human generation, that is some three thousand years. To push it down by a factor of ten, to $q_t = 0.001$, takes
$$ \frac{1}{q_t} - \frac{1}{q_0} = \qty{900}{} $$
generations, nearly thirty thousand years.
:::

A hundred generations to halve one allele, and that in the perfect case, where every affected person is found and none ever reproduces. No real programme came near this. Real programmes sterilised a part of those they judged affected, and acted on traits that were not single recessives at all. On top of that, @eq:g1-16-recurrence makes plain why even the perfect case is so slow. Each generation you remove only the copies in affected people, and those are the thin sliver of @sec:most-copies-are-hidden. The great store of copies in carriers passes on untouched, and new affected people appear in the next generation from two carriers meeting, as before. You are bailing a flood with a cup.

::: figure fig:g1-16-selection-slow {fig=g1-16-selection-slow width=0.95 alt="A plot with generations from 0 to 100 on the horizontal axis and the recessive allele frequency from 0 to 0.1 on the vertical axis. Two curves fall from left to right, both gently. The upper curve starts at 0.1 and falls to about 0.009 by generation 100, steep at first then flattening. The lower curve starts at 0.01 and falls almost as a straight gentle slope, reaching only about 0.005, half its start, by generation 100. A label on the lower curve reads starts at 1 in 100, halved only after 100 generations. A note reads best case: every affected person prevented from having children."}
How slowly selection against a recessive allele lowers its frequency, from @eq:g1-16-recurrence, in the best possible case where every affected person is prevented from having children. The lower curve, for an allele that starts rare at one in a hundred, falls to only half its value after a hundred generations. The rarer the allele, the slower the fall, because the affected people hold an ever smaller share of the copies. This is a worked illustration of the result derived in Volume E2.
:::

Put the two sections together and the verdict is firm.

::: principle prin:g1-16-cannot-purge (Acting on affected people cannot quickly remove a recessive allele) {scope="a recessive allele at one gene in a large, randomly mating population"}
Preventing every person who shows a recessive trait from having children removes only the copies of the allele that sit in affected homozygotes. For a rare allele these are a small share of all copies, because most copies are hidden in healthy carriers. So the allele frequency falls slowly, over many generations even in this best case, and a real programme acting on part of the affected people, or on a trait that is not a single recessive, does even less. The exception is a common allele, where a larger share of copies is visible and the fall is faster at first, though still slow.
:::

Even granting the false premise that a trait is a simple recessive, a sterilisation programme could not clear the allele from a population in any span of time that matters. The allele hides in carriers the programme cannot see, and selection against the visible homozygotes is weak and slow. The eugenicists of the next sections were told this by geneticists of their own day, and some of them understood it and pressed on anyway. The genetics did not support the programme. With that settled, we turn to what the programme did.

::: check chk:g1-16-recurrence
Write the recurrence for the frequency of a recessive allele when every affected person is prevented from reproducing. Why is the divisor only a little more than one when the allele is rare?
:::

::: check chk:g1-16-why-slow
In the best case, selection against a recessive is still slow. Using the idea of hidden copies from @sec:most-copies-are-hidden, say in your own words why.
:::

::: check chk:g1-16-worse-in-practice
Give two reasons why a real sterilisation programme would lower the allele frequency even more slowly than the best case of @fig:g1-16-selection-slow.
:::
