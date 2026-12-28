---
title: Counting shared copies
---

Krakauer compared the DNA of the turkeys in a team at ten places where birds often differ. The males of a team shared far more than two males picked at random from the same flock. They looked like brothers [@krakauer2005]. Why should that matter? Because a brother carries copies of the same alleles. An allele can become more common in two ways: through the young of its carrier, and through the young of others who carry a copy of it. This section counts the second way.

## Follow one copy with a coin

Take one bird, and in it one copy of a rare allele. Rare means that you need not expect it in a stranger. The bird got it from its mother or from its father. What is the chance that its full brother has a copy too?

Say that the copy came from the mother. She has two copies of the gene, the rare one and another. When she makes an egg, she passes on one of the two, and each is equally likely. That is a coin toss. For the first bird the coin fell on the rare copy. For the brother it is tossed again, and it falls on the rare copy with the chance $1/2$. If the copy came from the father, the same words hold with "sperm" in place of "egg". So the chance is one half in both cases.

A *half* brother shares only one parent, say the mother. Now you need two things. The copy must have come from the mother and not from the father: chance $1/2$. And she must have passed it on again: chance $1/2$. Both together have the chance $1/2 \times 1/2 = 1/4$.

::: definition def:e1-11-relatedness (Relatedness) {lean="none: an expected share over a pedigree, used here with whole numbers of steps; the counting rule is stated in words"}
Take a copy of a gene in one individual. The **relatedness** $r$ of this individual to another is the chance that the other has a copy that comes from the same ancestor, a few generations back.
:::

Two words of care. First, $r$ is about copies *from the same recent ancestor*. All turkeys share most of their DNA letters, and people share most of theirs with chimpanzees. That is not counted. What counts is how much more alike two individuals are than two random members of the population. For a random member $r = 0$. Second, $r$ is an average over many genes. At one single gene two brothers either share the copy or they do not.

## Read it from a family tree

You can find $r$ from a family tree with your finger. Start at one individual and go up to an ancestor that both share, and then down to the other. Each step passes a copy on, or fails to, with the chance $1/2$. So multiply one half for each step. When there are two shared ancestors there are two ways, and you add them.

- *Mother and child.* One step: $1/2$.
- *Full siblings.* Up to the mother and down, two steps, $1/4$. The same through the father, $1/4$. Together $1/2$.
- *Half siblings.* One way of two steps: $1/4$.
- *Aunt and niece.* Up from the aunt to a grandparent, down to the parent, down to the niece: three steps, $1/8$. There are two grandparents, so $1/4$.
- *First cousins.* Four steps through each of two shared grandparents: $1/16 + 1/16 = 1/8$.

@fig:e1-11-family-tree has these numbers in their places. Each generation that lies between two relatives halves the number.

::: figure fig:e1-11-family-tree {fig=e1-11-family-tree width=1 alt="A family tree with three rows. Top row: two grandparents. Middle row: a father who married in, the mother, her sister and the husband of the sister. Bottom row: a half sister at the left, then you as a filled accent circle, your full sister, and a cousin. Numbers under the names give the relatedness to you: mother one half, father one half, aunt one quarter, grandparents one quarter, full sister one half, half sister one quarter, cousin one eighth, husband of the aunt 0."}
Relatedness to the individual marked "self". Lines join parents to their young. Each step along a line halves the chance that a copy is shared.
:::

::: example ex:e1-11-litter (Sisters with different fathers)
A female ground squirrel mates with 2.1 males on average [@sherman1977]. Take a litter with two fathers who each have half of the young. For one daughter, another young of the litter has the same father with the chance about one half, and then $r = 1/2$. Otherwise $r = 1/4$. The mean over the litter is
$$ \frac{1}{2} \times \frac{1}{2} + \frac{1}{2} \times \frac{1}{4} = 0.375. $$
So a litter with two fathers lies midway between full and half siblings.
:::

## Does the coin fit what DNA shows?

The coin is a model. It rests on the fair division of chromosomes in [[meiosis]]. Family trees in the wild are often wrong, because the male that is seen with a female need not be the father. So the count needs a test.

::: evidence ev:e1-11-known-kin (Do known relatives share one half?)
*Question.* Do full siblings and mothers with their young share as much as the coin predicts, one half?

*Method.* Krakauer read ten variable places in the DNA of turkeys. A computer method turned the matches at these places into an estimate of $r$, set so that two random birds of the population give 0 [@krakauer2005].

*Control.* The birds in this test had a family that was known in another way: 12 pairs of a mother and her young, and 10 pairs of known full siblings.

*Result.* Mothers and young gave $r = 0.46$, with a standard error of 0.03. Full siblings gave $r = 0.52$, with a standard error of 0.05. Both agree with one half. The males of the display teams gave 0.42, with a standard error of 0.07.

*Rules out.* It rules out that the teams were males who only happened to feed near each other. Random pairs from the flock would have given a value near 0.

*Open.* With ten places in the DNA, a single pair cannot be told apart: a pair of half brothers can look like full brothers by luck. The mean over pairs is safer than any one pair.
:::

The value 0.42 lies between half brothers and full brothers, and close to full ones. Most teams were brothers, and some were probably half brothers. Now you hold all three numbers that the puzzle needs: 6.1 young gained, 0.9 young lost, and a share of 0.42.

::: lab lab:e1-11-coin-sisters (Two sisters from a coin) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=20 people=none control="the same count for half sisters, who share only the mother, so that the father's coin cannot match"}
*Question.* How much do two sisters share, and how much does it vary from gene to gene?

*Your prediction.* Write down the share of matching copies that you expect for two full sisters, and for two half sisters.

::: safety
This lab uses a coin, paper and a pencil. It has no hazard beyond a coin on the floor, so pick it up before someone steps on it. Keep coins away from small children, who may put them in the mouth.
:::

*Work.*

1. Draw a table with 20 rows, one for each gene, and four columns: mother to sister 1, mother to sister 2, father to sister 1, father to sister 2.
2. Toss the coin for each box. Heads means that the parent passed on its first copy, and tails its second copy.
3. For each gene, count the matches: the two boxes of the mother alike, and the two boxes of the father alike. A gene can have 0, 1 or 2 matches.
4. Add all matches and divide by 40. This is the share of copies that the sisters have in common.
5. Now do the half sisters. Use only the two columns of the mother, and divide the matches again by 40.

*What to expect.* The full sisters come out near 0.5 and the half sisters near 0.25. Among many pairs with 20 genes, about two in three lie between 0.42 and 0.58.

*What could be wrong.* You treat the 20 genes as separate coins. Genes that are neighbours on a chromosome are passed on together, so true sisters vary more than separate coins suggest.

*Next.* Repeat the game with 5 genes and with 40. Which spreads more, and what does it say about Krakauer's ten places in the DNA?
:::

::: check chk:e1-11-grandmother
What is the relatedness of a grandmother to her grandchild? What is it between two cousins whose mothers are half sisters?
:::

::: check chk:e1-11-share-letters
A newspaper writes: "We share half of our DNA with a brother and 98 percent with a chimpanzee, so a chimpanzee is a closer relative." What went wrong?
:::
