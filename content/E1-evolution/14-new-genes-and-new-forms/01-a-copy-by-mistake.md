---
title: A copy by mistake
---

A ripe red fig hangs among green leaves. You see it at once from the other side of the street. A mouse has good reasons to look for figs too, but red and green are not two colours for a mouse. The difference between you and the mouse began with a gene that was copied by mistake.

## Three pigments

At the back of your eye, in the [[retina>]], light falls on cells that are called cones. Each cone holds one kind of pigment, a [[protein>]] that takes up light. A pigment takes up some colours of light better than others, and the light it takes up best has a wavelength that you can measure. Herbert Dartnall and his co-workers measured it in single cells from seven human eyes. The best wavelengths were \qty{419}{nm} for the blue cones, \qty{531}{nm} for the green cones and \qty{558}{nm} for the red cones [@dartnall1983].

A cone cannot name a colour. It only reports how much light it has caught. The brain compares the reports of different cones, and so it takes two kinds of cone to tell any colours apart. Most mammals have two kinds. You, the apes and the monkeys of Africa and Asia have three. @fig:e1-14-pigment-curves shows why the third kind matters for figs.

::: figure fig:e1-14-pigment-curves {fig=e1-14-pigment-curves width=0.92 alt="A graph with the wavelength of light from 400 to 650 nanometres along the bottom and the share of light taken up on the upright axis. Three hill-shaped curves of equal height. The blue cone has its top at 419 nanometres. The green cone has its top at 531 and the red cone at 558, so these two curves lie close together and overlap for most of their width."}
The three cone pigments of the human eye. The tops of the curves are measured values [@dartnall1983]. The shapes of the curves are sketched. The green and the red pigment lie close together, and the small difference between their reports is what separates red from green.
:::

Two curves so close together ask for an explanation. In 1986 Jeremy Nathans and his co-workers read the genes of the three pigments. The proteins of the red and the green cone are 96 percent the same. Each of them shares only about 43 percent with the protein of the blue cone. The red and the green gene also lie side by side on the X chromosome, in a row: one red gene, followed by one or more green ones [@nathans1986].

So here are two genes that are nearly the same and stand next to each other. Two books that share 96 pages out of 100 do not come from two authors. One was copied from the other, and small changes came later.

## How a gene is doubled

Think of two chromosomes of a pair that lie side by side in [[meiosis]]. In [[crossing-over|crossing over]] they swap matching pieces. The swap is fair when both are cut at the same place. But a chromosome holds many short stretches that look alike. If such a stretch pairs with the wrong partner, the two cuts are not at the same place. One chromosome then gets a gene twice, and the other gets none. This is one way to a [[gene-duplication>|gene duplication]]. You met such a [[duplication]] in Volume G1, in the Bar eye of the fruit fly.

::: definition def:e1-14-unequal-crossing-over (Unequal crossing over) {lean="none: a definition of life science with no formal content"}
**Unequal crossing over** is crossing over between two chromosomes of a pair at places that do not match. One product carries a stretch of DNA twice, and the other product lacks it.
:::

@fig:e1-14-copy-strip shows it in four steps. The last step explains the row on the X chromosome. When a gene is there twice, its copies are themselves two stretches that look alike. So the next wrong pairing is easier than the first, and the row can grow or shrink.

::: figure fig:e1-14-copy-strip {fig=e1-14-copy-strip width=1 alt="Four panels. Panel a: two chromosomes side by side, each with one coloured gene between two short grey stretches that look alike. Panel b: the lower chromosome has slipped to one side, so that the wrong grey stretches face each other, and a cross marks the swap. Panel c: the two products, one with two coloured genes and one with none. Panel d: later, a chromosome with two copies pairs out of step again and gives one with three copies and one with one copy."}
How one gene becomes two. (a) A pair of chromosomes with one gene each, between two stretches that look alike. (b) The wrong stretches pair, and the swap is not fair. (c) One product has the gene twice, the other has lost it. (d) Two copies in a row slip more easily, and a row of three can follow.
:::

::: proposition prop:e1-14-copies-conserved (An unequal swap makes no new copies in total)
Two chromosomes carry $m$ and $n$ copies of a gene in a row. They cross over once, in the row, after copy number $i$ of the first and after copy number $j$ of the second. Then the two products carry $i + (n - j)$ and $j + (m - i)$ copies, and together they still have $m + n$ copies.

::: proof
The first product has the start of the first chromosome, with its first $i$ copies, and the end of the second chromosome. That end holds the copies after number $j$, and there are $n - j$ of them. So the first product has $i + (n - j)$ copies. In the same way the second product has $j + (m - i)$ copies. Add them: $i + n - j + j + m - i = m + n$.
:::
:::

For two chromosomes with two copies each, a swap after copy 2 of the first and copy 1 of the second gives $2 + (2 - 1) = 3$ copies and $1 + (2 - 2) = 1$ copy. That is panel (d) of the figure. The proposition says where the extra copy comes from: from the partner. Which of the two products becomes common is then a matter of chance and selection.

The row in the human eye still does this today. The number of green genes differs from person to person [@nathans1986]. A swap in the row can also remove the green gene, or join the front of one gene to the back of the other. This is why red-green colour blindness is so common among men, who have one X chromosome.

::: definition def:e1-14-gene-family (Gene family) {lean="none: a definition of life science with no formal content"}
A **gene family** is a group of genes that descend from one ancestral gene by copying. The copies can lie side by side or on different chromosomes.
:::

## Who has the third pigment?

The monkeys of Africa and Asia, the apes and humans all have the red and the green gene side by side. So the copying happened in a shared ancestor. Most monkeys of South America have only one gene at this place [@dulai1999]. The howler monkeys are the exception. They have two genes here as well, and males and females both have three pigments [@jacobs1996]. The DNA around their genes shows that this was a second, separate event of copying [@dulai1999]. So the third pigment arose at least twice, each time by a copy.

What use was it? One idea is fruit. A group in France and Britain measured the colours of fruits and leaves in the forest and compared them with the pigments of a monkey that eats them. The pigments suit the task of finding ripe fruit among leaves well [@regan2001]. But a good match does not finish a test. Young red leaves, which are soft food, are a rival explanation.

## Is one more gene enough?

A new pigment sits in the eye, but seeing happens in the brain. Must the brain change too before the pigment is of any use? Then a copied gene would not give a new sense by itself.

::: evidence ev:e1-14-mice-colours (Does a second pigment give new colour vision?)
*Question.* If a mammal with two kinds of cone gets a third pigment, can it see new differences of colour with the brain that it has?

*Method.* Gerald Jacobs and his co-workers put the human gene for the red pigment into mice (*Mus musculus*), in place of the mouse's own gene for that kind of cone. The gene lies on the X chromosome. A female with the mouse gene on one X and the human gene on the other makes one pigment in some cones and the other pigment in the rest. The mouse sees three lit panels, one of a different colour, and gets a drop of milk when it picks the odd one [@jacobs2007].

*Control.* Mice that have only one of the two pigments, in the same test. They show how often a mouse picks the right panel by luck or by brightness: about one time in three.

*Result.* Females with both pigments learned to pick the odd colour in up to about 80 percent of the trials. The control mice stayed at chance [@jacobs2007].

*Rules out.* It rules out that a third pigment is useless until the brain has changed too. The brain of a mouse can use the new difference as it is.

*Open.* It took many thousands of trials, and not every female with both pigments learned it. The gene was put in by hand, so the test shows what a new gene can do. It does not show what happened in the ancestor of the monkeys.
:::

So a small change in one gene can open a new range of colours. But what happens to a second copy in general? Most are not so lucky, as the next section shows.

::: check chk:e1-14-fair-swap
Two chromosomes carry one copy of a gene each. After an unequal crossing over one of them has two copies. What does the other one have? What happens to a child that gets that other chromosome?
:::

::: check chk:e1-14-why-same
The red and the green gene are 96 percent the same, and the blue gene shares only about 43 percent with them. Which copying is older: the one that separated blue from the other two, or the one that separated red from green? What do you assume?
:::

::: check chk:e1-14-mouse-control
Why did the test need mice with only one pigment? And why must the brightness of the panels change from trial to trial before anyone can speak of *colour* vision?
:::
