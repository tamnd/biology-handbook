---
title: Count the alleles
---

"Black beetles became less common" is a good sentence, but it counts bodies. What passes from parent to young is an allele, so it helps to count the alleles themselves. For that you need an animal whose body shows both of its alleles. The scarlet tiger moth, *Callimorpha dominula*, is one. It is a day-flying moth of wet meadows, with dark fore wings and red hind wings.

In a marsh at Cothill, near Oxford, most of these moths have many pale spots on the dark fore wing. A few have fewer spots, and now and then there is a much darker moth with almost none. Breeding shows that one gene is at work and that neither allele hides the other. The common form has two copies of the allele $C$, so it is $CC$. The form with fewer spots is the heterozygote $Cc$. The dark form has two copies of the rare allele, $cc$. This is [[incomplete-dominance]], as in Chapter 5 of Volume G1, and it is a gift to a person who counts. Look at a wing and you can read the [[genotype]].

## From ten moths to twenty alleles

Take a made-up catch of 10 moths: 7 common ones, 2 with fewer spots, and 1 dark one. @fig:e1-01-counting-alleles draws them with their alleles as dots. Each moth has two alleles of this gene, so the catch holds 20 alleles. Count the filled dots, which stand for $c$. The 7 common moths have none. The 2 heterozygotes have one each, which is 2. The dark moth has 2. That makes 4 filled dots of 20, or one fifth.

::: figure fig:e1-01-counting-alleles {fig=e1-01-counting-alleles width=0.95 alt="Ten moths in two rows of five, each with two dots under it. Seven moths have three pale spots on each fore wing and two open dots. Two moths have two spots on each fore wing, one open dot and one filled dot. One moth has no spots and two filled dots. On the right a key says that an open dot is allele C, 16 of 20, and a filled dot is allele c, 4 of 20."}
Ten moths and their twenty alleles, an example with made-up numbers. The drawings are simpler than real moths. Read the wings to find the genotypes, and then count the dots, not the moths.
:::

The number one fifth has a name. It is the *allele frequency* of $c$ in the catch. In words: to find the frequency of an allele, count its copies, and divide by the number of all the copies of that gene. A heterozygote gives one copy, and a homozygote gives two.

::: definition def:e1-01-allele-frequency (Allele frequency) {lean="none: the definition is a count of copies in a group; the first statement with a proof is in Chapter 6"}
The **allele frequency** of an allele in a population is the number of its copies divided by the number of all copies of that gene in the population. It is a number from 0 to 1. At 0 the population has no copy of the allele. At 1 it has no other allele of that gene. For a gene with two alleles $A$ and $a$ in $N$ diploid individuals, of which $N_{AA}$ are $AA$ and $N_{Aa}$ are $Aa$, the frequency of $A$ is
$$ p = \frac{2N_{AA} + N_{Aa}}{2N}. $$
:::

The formula says what you did with the dots. Each of the $N$ individuals holds two copies, so there are $2N$ copies in all. Each $AA$ gives two copies of $A$, and each $Aa$ gives one. If there are only two alleles, the frequency of the other one is $1 - p$, because the shares add to 1.

## A real catch

In 1939 the naturalists of Oxford caught moths at Cothill, looked at the wings, and wrote down the forms. The catch had 184 common moths, 37 with fewer spots and 2 dark ones [@fisher1947].

::: example ex:e1-01-cothill-count (The rare allele at Cothill in 1939)
*What is counted?* There are $184 + 37 + 2 = 223$ moths, and each has two alleles, so there are $2 \times 223 = 446$ alleles.

*How many copies of the rare allele $c$?* Each of the 2 dark moths gives two copies, and each of the 37 heterozygotes gives one: $2 \times 2 + 37 = 41$.

*The frequency.* Divide the copies by all the alleles:
$$ \frac{2 \times 2 + 37}{2 \times 223} = \frac{41}{446} = 0.092. $$
About 9 in each 100 alleles were $c$. The frequency of the common allele $C$ was $1 - 0.092 = 0.908$.

*A check.* The 184 common moths and the 37 heterozygotes give $2 \times 184 + 37 = 405$ copies of $C$, and $405 + 41 = 446$. Nothing was lost.
:::

Only 2 of the 223 moths were dark, which is less than 1 in 100. Yet the allele was about ten times as common as that, because most of its copies sat in heterozygotes. You met the same fact in Volume G1, Chapter 16: when an allele is rare, most of its copies are in bodies that carry one copy.

The count at Cothill went on for 60 years, and the frequency moved from year to year [@ohara2005]. So an allele frequency is not a fixed mark of a species, like the number of its legs. It belongs to one population at one time. How much of the movement was chance is an old argument, and Chapter 7 gives you the tools to follow it.

## Forms and alleles are not the same share

For the moth you can read every genotype. For the ladybird you cannot. Black is dominant, so a black beetle can carry one red allele, and the 22 black beetles in 100 at Tilburg do not mean that 22 in 100 alleles are black ones. If most black beetles are heterozygotes, the black alleles are fewer than that. When one allele hides another, say which share you mean: the share of a *form* or the frequency of an *allele*.

The ladybird also answers the second question of the predictions. The black alleles are dominant, and still black became *less* common for 24 years. Dominance says what one heterozygous body looks like. It says nothing about how many young that body leaves. A dominant allele can become rare, a recessive one can become common, and with equal numbers of young in a large population neither moves at all.

::: check chk:e1-01-count-thirty
A catch of 30 moths has 24 $CC$, 5 $Cc$ and 1 $cc$. How many alleles are in the catch, and what is the frequency of $c$?
:::

::: check chk:e1-01-all-heterozygous
A population has 50 individuals, and all of them are $Aa$. What is the frequency of $A$? Can you know the frequency from the share of the dominant form without looking at genotypes?
:::

::: check chk:e1-01-frequency-of-one
What does it mean when an allele has the frequency 1? What does it mean for the next generation, if no new allele appears and no animal comes from outside?
:::
