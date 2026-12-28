---
title: Workers and queens
---

Open a beehive in June. One long bee among many thousands is the queen, and she lays almost all the eggs. The others are workers. They are females, they have ovaries, and they can lay eggs. While the queen is there, fewer than one worker in a thousand does so [@ratnieks2008]. They clean, build, feed the young and guard the door, and those who sting a mammal die of it. This is Darwin's difficulty, and it stands in every garden.

His own answer was that selection "may be applied to the family, as well as to the individual" [@darwin1859]. A gardener who eats a good cabbage sows seed of the same stock. With the rule of the last section you can now ask how much of the family a worker shares.

## Bees have a different family tree

In the honeybee, *Apis mellifera*, a female comes from an egg that met a sperm. She is diploid, with two sets of chromosomes, as you are. A male comes from an egg that met no sperm. He is haploid and has one set, which came from his mother. Ants and wasps have the same system.

This changes the coins. A male has one set, so he has nothing to toss: all his sperm are the same. Take two full sisters.

1. Half of the genes of each came from the father. There the sisters always match. That part gives $\frac{1}{2} \times 1$.
2. The other half came from the mother, who tossed a coin. There they match half of the time. That part gives $\frac{1}{2} \times \frac{1}{2}$.
3. Together $r = \frac{1}{2} + \frac{1}{4} = \frac{3}{4}$.

A worker is related to her full sister by three quarters, and to a daughter of her own by one half. @fig:e1-11-bee-family draws it. In 1964 Hamilton saw that this could make the life of a worker a good trade: a sister is worth more copies than a daughter.

::: figure fig:e1-11-bee-family {fig=e1-11-bee-family width=0.95 alt="A family of bees drawn with bars for chromosome sets. Top row: a queen with two bars, one dark and one hatched, and a male with one pale bar. Lines lead to a row of three offspring. Two sisters each have two bars: both have the same pale bar from the father, and one has the dark and the other the hatched bar of the mother. A brother has one bar, from the mother only. Under the sisters stands: father's half, always the same; mother's half, the same half of the time."}
Why full sisters share three quarters in bees. Each bar is one set of chromosomes. The sperm of one male are all the same. The queen passes on one of two copies at each gene, and here the two sisters got different ones.
:::

## Two facts that spoil the simple story

The number three quarters is famous, and it does not explain the beehive by itself. First, a worker also has brothers. A brother has nothing from her father. So a gene copy that she has from the father is never in him, and one from the mother is in him half of the time. That gives $r = \frac{1}{2} \times 0 + \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$. When the queen lays as many sons as daughters, a worker's mean is $\frac{1}{2}(\frac{3}{4} + \frac{1}{4}) = \frac{1}{2}$. That is no more than for her own young.

Second, a honeybee queen flies out and mates with about ten males [@ratnieks2008]. Most sisters in the hive are then half sisters. They share only what comes through the mother.

::: proposition prop:e1-11-mates (Relatedness of workers when the queen has several mates) {lean="none: two cases weighted by their shares, with the biology in the assumptions"}
A queen mates with $m$ males, and each is the father of an equal share of the workers. Then the mean relatedness of two workers is
$$ r = \frac{1}{4} + \frac{1}{2m}. $$
:::

::: proof
The part through the mother is $\frac{1}{4}$ for every pair of sisters. The part through the father is $\frac{1}{2}$ when both have the same father and 0 when they do not. Two workers have the same father with the chance $1/m$. So the father's part is $\frac{1}{2m}$ on average.
:::

With one male the formula gives $0.75$, with two $0.50$ and with ten $0.30$. In a hive of the honeybee, an average sister is worth less than a daughter. And yet honeybee workers do not lay. So relatedness by itself is not the answer *today*.

## Two parts of a better answer

*The start.* William Hughes and others put 267 species of social bees, wasps and ants on a family tree and marked how many males the queens mate with. In each of the eight lines where workers arose, the first queens mated once [@hughes2008]. Then a worker's siblings, sisters and brothers together, are worth one half on average, as much as her own young. A nest that raises even a little more young for each helper than she could raise by herself then tips the scale. Queens with many mates came later, when workers could no longer leave.

*The police.* Suppose now that a worker lays an egg. It has met no sperm, so it is a son. How do her sisters stand to it?

| An egg in the comb | Its relatedness to a worker | With $m = 10$ |
| --- | --- | --- |
| her own son | $\frac{1}{2}$ | 0.50 |
| a son of the queen, her brother | $\frac{1}{4}$ | 0.25 |
| a son of another worker | $\frac{1}{2}r = \frac{1}{8} + \frac{1}{4m}$ | 0.15 |

Each worker "does best" in copies with a son of her own. But each also does better with a son of the queen than with a son of another worker, as soon as the queen has more than two mates. So the rule expects something odd: workers who lay when they can, and workers who remove the eggs of each other. @fig:e1-11-mates shows where the lines cross.

::: figure fig:e1-11-mates {fig=e1-11-mates width=0.95 alt="A graph with the number of mates of the queen from 1 to 12 on the horizontal axis and relatedness to a worker from 0 to 0.8 on the vertical axis. A row of filled dots falls from 0.75 at one mate to 0.5 at two and 0.29 at twelve; it is marked sisters. A row of open dots falls from 0.375 at one mate to 0.25 at two and 0.15 at twelve; it is marked sons of other workers. Two level dashed lines mark own young at one half and brothers at one quarter. A vertical band marks about ten mates, the honeybee."}
What a worker shares with others in the nest, from the formula of @prop:e1-11-mates. When the queen has more than two mates, a brother (the lower dashed line) is worth more to a worker than a son of another worker (open dots).
:::

::: evidence ev:e1-11-policing (Do workers remove the eggs of other workers?)
*Question.* What happens to an egg of a worker in a hive with a queen?

*Method.* Francis Ratnieks and Kirk Visscher moved eggs into the comb of honeybee colonies. Some were laid by queens and some by workers from colonies with no queen. All eggs would become males. They looked again after one day [@ratnieks1989].

*Control.* The queen's male eggs went through the same moves by the same hands. So an egg that is lost through the handling would be lost in both groups.

*Result.* After 24 hours about 1 in 100 of the eggs from workers was left. Most of the eggs from queens were still there [@visscher1998].

*Rules out.* It rules out that workers' eggs are rare only because workers cannot lay. The eggs are laid, and other workers eat them.

*Open.* The bees seem to tell the eggs apart by a mark that the queen puts on hers. What the mark is has not been settled.
:::

The end of the chain can be counted too. In normal hives workers lay about 7 in each hundred of the male eggs, but only about 1 adult male in 1,000 is a worker's son [@visscher1998]. Laying is almost useless, so a worker who works leaves more copies than one who lays.

## Would bees behave without police?

Tom Wenseleers and Francis Ratnieks compared ten species, nine wasps and the honeybee. Where workers' eggs are removed more surely, fewer workers lay. This link was close, with a correlation of $-0.94$ [@wenseleers2006]. In the hive with a queen, relatedness did not reduce laying. In the species with the *higher* relatedness, more workers laid, because there is less policing there.

Then look at nests that lost their queen, where nobody polices. There more relatedness goes with *fewer* laying workers, a correlation of $-0.79$. So both forces are real. Relatedness holds back some workers by itself, and policing holds back far more. When a honeybee colony has lost its queen and cannot raise a new one, about 40 workers in each hundred lay [@ratnieks2008]. A beehive is a family in which the interests differ, and the peace is kept.

::: check chk:e1-11-wasp-two
A wasp queen mates with two males, who have equal shares of the workers. What is the mean relatedness of two workers? Does a worker gain when she replaces the son of another worker by a son of the queen?
:::

::: check chk:e1-11-termites
Termites have workers of both sexes, and in termites both sexes have two sets of chromosomes. What does this say about the claim "there are workers because sisters share three quarters"?
:::
