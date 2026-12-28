---
title: One generation, by hand
---

The Sand Hills of Nebraska are dunes of pale quartz sand, and the land around them has dark soil. The deer mouse *Peromyscus maniculatus* lives on both. The mice of the dunes have paler coats than the mice of the dark soil, and owls hunt mice in both places at night. Does the colour of a coat change the chance to live, and does that change the shares of the alleles?

A group of biologists did not wait for an answer from nature. They used large pens in the open, three on dark soil and three on pale soil, and put wild mice of both kinds into each [@barrett2019].

::: evidence ev:e1-06-pens (Does soil colour decide which coat survives?)
*Question.* Do mice with the coat of the place survive better than mice with the coat of the other place, and does an allele of a coat gene change its share?

*Method.* The team caught 481 deer mice on dark and on pale land. They let 75 to 100 go in each of six pens, half from each kind of land. They read the DNA of each mouse at the gene *Agouti*, which acts on the colour of hair. After about three months they caught the mice that were still alive [@barrett2019].

*Control.* Each pen on dark soil has its partner on pale soil, with the same mixture of mice and the same kind of fence. If catching, fences or food did the sorting, the two kinds of pen would sort in the same way.

*Result.* In both kinds of pen, mice that came from soil of that colour survived better. One allele of *Agouti*, which goes with paler hair, began near 26 percent in the dark pens. Its share fell in all three of them, by about 7 percentage points on average. In the pale pens its share stayed almost the same.

*Rules out.* It rules out that the pale allele is harmful everywhere, because it did not fall in the pale pens. Three dark pens that moved in the same direction also make chance a weaker account, though they do not exclude it.

*Open.* The mice did not breed in this test, so it measures survival and not the number of young. Why the share did not rise in the pale pens is not settled.
:::

So a share moved by 7 points within one season. To see how such a number arises, leave the real mice for a moment and take a population with round, made-up numbers.

## Follow the copies

Picture a large population of mice on dark soil. The coat depends on one gene with two alleles, $A$ and $a$, and each copy of $A$ makes the coat a little darker. Among the newborn mice, 4 of each 10 copies are $A$. We write $p$ for the share of $A$ and $q$ for the share of $a$, so $p = 0.4$ and $q = 0.6$. The two shares always add to 1.

The parents mated at random, that is, without regard to this gene. Then a newborn mouse is like two draws from a large bag in which 4 of 10 beads are dark. Both beads are dark with the chance $0.4 \times 0.4 = 0.16$. Both are pale with the chance $0.6 \times 0.6 = 0.36$. One of each has the chance $0.4 \times 0.6 + 0.6 \times 0.4 = 0.48$, because the dark bead can come first or second. Volume E2 studies this rule under the name of Hardy and Weinberg.

Now the owls come. Say that 75 of each hundred $AA$ mice live to breed, 50 of each hundred $Aa$ mice and 25 of each hundred $aa$ mice. @fig:e1-06-one-generation follows 1,000 newborn mice, and the table gives the count.

::: figure fig:e1-06-one-generation {fig=e1-06-one-generation width=1 alt="Four panels from left to right. Panel a, the newborn mice: a bar of 1,000 mice split in 160 AA, 480 Aa and 360 aa. Panel b, survival: 75, 50 and 25 of each hundred stay. Panel c, the survivors: a shorter bar of 450 mice split in 120 AA, 240 Aa and 90 aa. Panel d, the copies: a full bar of 900 copies in which 480 are A and 420 are a, with a mark that the share of A went from 0.40 to 0.53."}
One generation of selection in 1,000 mice, an example with made-up numbers. (a) Newborn mice. (b) The part of each genotype that lives to breed. (c) The survivors. (d) Their copies of the gene, two in each survivor. The dashed line marks the old share of $A$, 0.40, and the solid line the new one, 0.53.
:::

| Step | $AA$ | $Aa$ | $aa$ | All |
| --- | --- | --- | --- | --- |
| newborn mice | 160 | 480 | 360 | 1,000 |
| part that lives | 0.75 | 0.50 | 0.25 | |
| mice that breed | 120 | 240 | 90 | 450 |
| copies of $A$ among them | 240 | 240 | 0 | 480 |
| copies of $a$ among them | 0 | 240 | 180 | 420 |

The survivors carry 900 copies, and 480 of them are $A$. The new share is 480 divided by 900, which is 0.533. Before the owls it was 0.400. So the share of $A$ rose by 0.133 in one generation. When the survivors mate at random and each leaves equally many young, their young start with this share.

Notice what did *not* happen. No mouse changed its coat, and no allele changed into another. Pale mice left fewer copies, and that is the whole event.

## Fitness on a scale of your choice

Chapter 5 defined [[fitness]] by the young that an individual leaves. In this example it is the chance to live, because all survivors breed equally well. For the share of an allele only the *ratios* of the fitnesses matter. If a kinder year doubled all three survivals, there would be twice as many survivors of each genotype, and all shares would come out the same.

So choose one genotype as the standard, give it the value 1, and divide the others by its fitness. The result is the relative fitness, with the letter $w$. Two small numbers after the letter say which alleles the genotype has: 11 for $AA$, 12 for $Aa$ and 22 for $aa$. With $Aa$ as the standard,
$$ w_{11} = \frac{0.75}{0.50} = 1.5, \qquad w_{12} = \frac{0.50}{0.50} = 1, \qquad w_{22} = \frac{0.25}{0.50} = 0.5. $$

::: definition def:e1-06-mean-fitness (Mean fitness) {lean="none: a name for the weighted mean that prop:e1-06-allele-change writes out"}
The **mean fitness** $\bar{w}$ of a population is the mean of the relative fitness over all its newborn individuals. Each genotype counts with its share. A bar over a letter means "the mean of".
:::

In the example the shares are 0.16, 0.48 and 0.36, so
$$ \bar{w} = 0.16 \times 1.5 + 0.48 \times 1 + 0.36 \times 0.5 = 0.90. $$
A genotype with a fitness above $\bar{w}$ becomes more common, and one below it becomes rarer. The table tells the same thing: $AA$ was 16 percent of the newborn mice and is 120 of 450, about 27 percent, of the survivors.

## The same step in letters

A table for each new case is slow. The next statement does the table once for all numbers.

::: proposition prop:e1-06-allele-change (The change of an allele share)
A population mates at random, and one gene has two alleles, $A$ with the share $p$ and $a$ with the share $q = 1 - p$. The genotypes $AA$, $Aa$ and $aa$ have the relative fitness $w_{11}$, $w_{12}$ and $w_{22}$. There is no mutation, chance plays no part, and the mean fitness $\bar{w}$ is above 0. Then one generation of selection changes the share of $A$ by
$$ \Delta p = \frac{pq\,\bigl(p(w_{11} - w_{12}) + q(w_{12} - w_{22})\bigr)}{\bar{w}}, \qquad \bar{w} = p^2 w_{11} + 2pq\,w_{12} + q^2 w_{22}. $$
:::

The sign $\Delta$ is the Greek letter delta, and $\Delta p$ is read as one thing, "the change of $p$": the new share minus the old one. Put the numbers in. The bracket is $0.4 \times 0.5 + 0.6 \times 0.5 = 0.5$, and $pq = 0.24$. So
$$ \Delta p = \frac{0.24 \times 0.5}{0.90} = 0.133, $$
the same change that the table gave.

::: proof
Think of one copy of $A$ in a newborn mouse. Its partner in the same mouse is another $A$ with the chance $p$ and an $a$ with the chance $q$. So the mean fitness of the mice in which copies of $A$ find themselves is $w_A = p w_{11} + q w_{12}$. In the same way it is $w_a = p w_{12} + q w_{22}$ for copies of $a$. The mean over all copies is $\bar{w} = p w_A + q w_a$, which is the sum in the statement.

Selection multiplies the copies of $A$ by $w_A$ and all copies on average by $\bar{w}$. So the new share is $p w_A / \bar{w}$, and the change is $p (w_A - \bar{w}) / \bar{w}$. Because $q = 1 - p$, the gap $w_A - \bar{w}$ equals $w_A - p w_A - q w_a = q (w_A - w_a)$. The change is therefore $pq (w_A - w_a)/\bar{w}$. Last, $w_A - w_a = p(w_{11} - w_{12}) + q(w_{12} - w_{22})$, which is the bracket of the statement.
:::

::: lean prop:e1-06-allele-change
:::

The formula has three parts, and each one says something.

- The factor $pq$ is largest at one half, where it is 0.25, and it falls towards 0 at both ends. Selection moves a share fast when both alleles are common. When one is rare there is little to choose between.
- The bracket is the edge of $A$ over $a$: how much better the mice are, on average, in which a copy of $A$ sits. When it is positive, $A$ rises. When it is 0, nothing moves.
- The mean fitness below the line puts the result on the scale that you chose. It is why the choice of the standard does not matter.

The model leaves things out, and the statement lists them: mutation, moving in and out, mating by preference, and chance. Chapter 7 puts chance back.

::: check chk:e1-06-standard
Use $AA$ as the standard in the example. What are the three relative fitnesses now, and what is the mean fitness? Does $\Delta p$ change?
:::

::: check chk:e1-06-next-generation
The next generation of the example starts with $p = 0.533$. Without a full calculation, will the share of $A$ rise again if the owls stay the same? Will the bracket of the formula be the same as before?
:::
