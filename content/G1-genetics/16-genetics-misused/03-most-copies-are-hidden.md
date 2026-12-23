---
title: Most copies are hidden
---

Grant the eugenicists their premise, then, and suppose some trait is in truth a simple recessive, carried at one gene, showing only when a person has two copies of the recessive allele. This is the best case for a sterilisation programme, because here the trait does mark a genotype. Even here the programme fails, and population genetics shows why in one step.

The step is the Hardy-Weinberg relation, which is derived in Volume E2 and which you met at school. It says that when mating is close to random, a gene with a recessive allele of frequency $q$ and a common allele of frequency $p = 1 - q$ gives three genotypes in the population in the fractions $p^2$, $2pq$ and $q^2$. The affected people, who show the recessive trait, are the recessive homozygotes, a fraction $q^2$. The healthy [[carrier>]]s, who hold one copy and show nothing, are the heterozygotes, a fraction $2pq$. This fraction has a name.

::: definition def:carrier-frequency (Carrier frequency)
The **carrier frequency** of a recessive allele is the fraction of the population who are heterozygous carriers: one copy of the allele, no sign of the trait. By the Hardy-Weinberg relation it is $2pq$, where $q$ is the frequency of the recessive allele and $p = 1 - q$. For a rare allele $q$ is small and $p$ is near one, so the carrier frequency $2pq$ is close to $2q$, far larger than the share $q^2$ of affected people.
:::

The two fractions pull apart as the allele gets rarer. The affected share $q^2$ falls as the square of $q$, but the carrier share $2pq$ falls only in step with $q$. So the rarer the condition, the more lopsided the picture: a few affected people, and a great many carriers who look no different from anyone else. Work the numbers for a condition that affects one person in ten thousand.

::: example ex:g1-16-carriers (How many carriers for each affected person?)
Take a recessive allele with frequency $q = 0.01$, so the common allele has frequency $p = 0.99$. The Hardy-Weinberg relation of Volume E2 gives the genotype fractions as $p^2$, $2pq$ and $q^2$. The affected people are the recessive homozygotes, a fraction
$$ q^2 = \qty{1.0e-4}{}, $$
one in ten thousand. The carriers are the heterozygotes, a fraction
$$ 2pq = \qty{1.98e-2}{}, $$
about one in fifty. So the number of carriers for each affected person is
$$ \frac{2pq}{q^2} = \qty{198}{}. $$
Each affected person holds two copies of the allele and each carrier holds one, so the share of all copies that sit in healthy carriers is
$$ \frac{2pq}{2pq + 2q^2} = \qty{0.99}{}, $$
about ninety-nine in a hundred.
:::

Read the last number again. For this allele, about ninety-nine copies in every hundred are carried by healthy people who show no trait, who were never tested, and whom no sterilisation law could find. @fig:g1-16-carriers-bar draws where the copies sit. Only the one copy in a hundred that pairs with another to make an affected person is visible to a programme that acts on the trait. @fig:g1-16-opening-plate showed the same fact as a crowd: one person affected, about two hundred carriers, among ten thousand.

::: figure fig:g1-16-carriers-bar {fig=g1-16-carriers-bar width=0.85 alt="A single long horizontal bar, divided into two parts, standing for all copies of a recessive allele with frequency one in a hundred. The left part fills almost the whole bar and is labelled in healthy carriers, about 99 in 100. A thin sliver at the right end is labelled in affected people, about 1 in 100. Below the bar a smaller pair of marks compares the share of people: carriers about one in fifty, affected about one in ten thousand."}
Where the copies of a rare recessive allele sit. Almost all of them, about ninety-nine in a hundred, are in healthy carriers; only a thin sliver is in the affected people a programme can see. The marks below compare the share of people who are carriers, about one in fifty, with the share who are affected, about one in ten thousand.
:::

This is why dominance and recessiveness, from Chapter 5, matter so much here. A recessive allele is hidden in the heterozygote by definition. The eugenic programme could act only on what it could see, the affected homozygotes, and those hold almost none of the allele. The great reservoir of copies lies out of its reach, in people it has no way to pick out. The next section turns this into a rate: given that almost all copies are hidden, how fast could the frequency fall even if every affected person were prevented from having children?

::: check chk:g1-16-carrier-frequency
Write the carrier frequency of a recessive allele in terms of $p$ and $q$. For a rare allele, why is it close to $2q$ rather than to $q^2$?
:::

::: check chk:g1-16-ninety-nine
For an allele with $q = 0.01$, about what share of all copies are held by healthy carriers? Why can a programme that sterilises affected people not reach those copies?
:::

::: check chk:g1-16-rarer-worse
As a recessive allele gets rarer, the ratio of carriers to affected people grows. Use the fractions $2pq$ and $q^2$ to say why.
:::
