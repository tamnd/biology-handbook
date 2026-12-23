---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every three-point cross, ask in turn: which are the parental classes, which are the double crossovers, what is the order, and what is each distance?

::: exercise exr:g1-09-two-not-enough {level=1 kind=context}
A friend has measured the recombination-frequency between two genes and says, "Now I know the map." Say why two genes give a distance but not a map, and what a third gene adds that the two cannot give on their own.
:::

::: exercise exr:g1-09-match {level=1 kind=context}
Match each term to its meaning: parental class, double crossover, interference, coefficient of coincidence, map function.

1. A gamete made with a crossover in both intervals at once.
2. A formula that turns a recombination-frequency into a map distance.
3. The two most common classes of a three-point cross, like the chromosomes the trihybrid started with.
4. The number of double crossovers observed over the number expected under independence.
5. The tendency of one crossover to lower the chance of another close by.
:::

::: exercise exr:g1-09-find-order {level=1 kind=computation}
In a three-point cross of genes $p$, $q$ and $t$, the two most common classes are $p\,q\,t$ and $+\,+\,+$, and the two rarest are $p\,q$ and $t$.

1. Which two classes are the parental classes, and which two are the double crossovers?
2. Which gene lies in the middle? How do you know?
3. Write the order of the three genes along the chromosome.
:::

::: exercise exr:g1-09-full {level=2 kind=computation}
A trihybrid for genes $p$, $q$ and $t$ is crossed to a triple-recessive tester. Among 2000 offspring the eight classes are:

| Class | Count |
| --- | --- |
| $p\,q\,t$ | 843 |
| $+\,+\,+$ | 843 |
| $q\,t$ | 97 |
| $p$ | 97 |
| $p\,t$ | 57 |
| $q$ | 57 |
| $p\,q$ | 3 |
| $t$ | 3 |

1. Give the order of the three genes.
2. Find the map distance of each interval.
3. Find the coefficient of coincidence and the interference.
:::

::: exercise exr:g1-09-recombinant-classes {level=2 kind=context}
Take the cross of @exr:g1-09-full, with order $p$, $t$, $q$.

1. Which classes are recombinant across the $p$ to $t$ interval?
2. Which classes are recombinant across the $t$ to $q$ interval?
3. Which classes are recombinant for the outer pair, $p$ and $q$? Explain why the double crossovers appear in your first two answers but not your third.
:::

::: exercise exr:g1-09-outer-gap {level=2 kind=computation}
Still with the cross of @exr:g1-09-full.

1. Work out the recombination-frequency of the outer pair $p$ and $q$, counting directly the offspring whose $p$ and $q$ alleles have come apart.
2. Compare it with the sum of the two interval distances. Why is the direct count smaller?
3. Show that your direct count equals $r_{1} + r_{2} - 2c\,r_{1}r_{2}$, using the distances and the coincidence you found.
:::

::: exercise exr:g1-09-map-functions-calc {level=2 kind=computation}
A two-gene cross gives a recombination-frequency of 0.30.

1. Read as a raw distance, how many map units is that?
2. Put it through the Haldane function $d = -\tfrac{1}{2}\ln(1 - 2r)$. Give the distance in map units.
3. Put it through the Kosambi function $d = \tfrac{1}{4}\ln\!\left(\frac{1 + 2r}{1 - 2r}\right)$. Give the distance in map units, and say which of the three numbers you would most trust and why.
:::

::: exercise exr:g1-09-which-trust {level=2 kind=context}
Two genes give a recombination-frequency of 0.05, and another two give 0.35. You know interference in this organism is strong over middle distances.

1. For which pair does it barely matter whether you apply a map function, and why?
2. For the other pair, would Haldane or Kosambi give the distance you trust more? Say why.
3. State the general rule for when a map function is worth the trouble.
:::

::: exercise exr:g1-09-derive-outer {level=3 kind=derivation}
Three genes lie in the order $a$, $c$, $b$. Region I has recombination-frequency $r_{1}$, region II has $r_{2}$, and the fraction of double crossovers is $f_{\mathrm{d}}$.

1. Write the fraction of offspring recombinant across region I in terms of the single-crossover and double-crossover classes, and do the same for region II.
2. The outer pair $a$ and $b$ is recombinant for the single crossovers of either interval but not for the double crossovers. Write the outer recombination-frequency $r_{ab}$ in terms of $r_{1}$, $r_{2}$ and $f_{\mathrm{d}}$.
3. Using $f_{\mathrm{d}} = c\,r_{1}r_{2}$, show that $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$, and say what the term $2c\,r_{1}r_{2}$ stands for.
:::

::: exercise exr:g1-09-half-ceiling {level=3 kind=derivation}
A gamete is recombinant for two genes only if an odd number of crossovers falls between them.

1. Explain why one crossover makes a recombinant, two makes a parental, three a recombinant, and so on.
2. As two genes move far apart, the number of crossovers between them grows, and the chance of an odd number and the chance of an even number both tend to one half. Use this to say why the recombination-frequency tends to 0.5.
3. The Haldane function is $r = \tfrac{1}{2}(1 - e^{-2d})$. Show that it gives $r \to 0.5$ as $d$ grows and $r \approx d$ for small $d$, and invert it to get $d$ in terms of $r$.
:::

::: exercise exr:g1-09-design {level=3 kind=context}
You have three new recessive mutations in a fly, called $1$, $2$ and $3$, each breeding true, and you want their order and the distances between them.

1. Describe the cross you would set up, naming the genotype of each parent and why the tester is triple-recessive.
2. Say what you would count among the offspring, and how you would pick out the parental and the double-crossover classes without knowing the order in advance.
3. Explain how you would get the order, the two distances and the interference from your counts, and roughly how many offspring you would want so that a rare double-crossover class is not missed.
:::
