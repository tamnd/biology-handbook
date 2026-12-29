---
title: Strains that drift
---

Two black mice sit in two cages. Both come from a good breeder, both are eleven weeks old, and on both cards stands C57BL/6. Look into their eyes with a lamp and a lens. In one the back of the eye is even. In the other there are white flecks, and nobody did anything to it.

## A mouse that is a copy

Many laboratories use mice of one kind, so that a difference between two groups comes from the treatment and not from the parents. If you mate a brother with a sister, and their children again brother with sister, the two copies of each gene become more and more alike. After twenty generations almost all pairs are equal, and the animals are nearly as alike as twins.

::: definition def:f7-03-inbred-strain (Inbred strain) {lean="none: a term of laboratory work"}
An **inbred strain** is a line of animals that comes from at least twenty generations of matings of brother with sister, so that its animals have nearly the same DNA.
:::

C57BL/6 is the most used of them, a small black mouse, *Mus musculus*. The sentence "all mice were C57BL/6" stands in thousands of papers.

"Nearly the same" is right on the day when the line is made. But each time a cell copies its DNA, a few letters come out changed, and a change in the egg or the sperm is in every cell of a child.

What becomes of one new change, if it does no harm and no good? A pair of mice has four copies of each gene between them, and sooner or later all copies in the line descend from *one* of these four. Each has the same chance. So the change disappears three times in four, and one time in four every mouse of the strain has it.

This is chance at work, and Volume E2 calls it [[genetic-drift>|genetic drift]]. A strain that is split between two breeders drifts in two directions. The name on the cage stays.

## The letter behind the name

The Jackson Laboratory in the United States has kept the black mouse since 1948. In 1951 some went to the National Institutes of Health, and from there to many breeders. The first line is now written C57BL/6J, the second C57BL/6N. One letter at the end. By 2013 the two lay about 220 generations apart, counted along both branches [@simon2013].

::: definition def:f7-03-substrain (Substrain) {lean="none: a term of laboratory work"}
A **substrain** is a branch of an inbred strain that has been bred apart from the others for so long that its DNA differs from theirs in known places.
:::

In that year Simon and co-workers read the genomes of both and listed the differences [@simon2013]. In the parts of genes that code for proteins they found 34 places with another letter. For a genome of 2.7 billion letters that is next to nothing. Two differences are enough for our story.

The J mice have lost a piece of the gene *Nnt*, which carries the plan of an enzyme in the mitochondria. They clear sugar from the blood more slowly than other mice. In 2006 Freeman and co-workers put a whole *Nnt* back into J mice, and the sugar was cleared as it should be [@freeman2006].

The N mice have a change in the gene *Crb1*, which is needed in the retina. It gives the white flecks. @fig:f7-03-mouse-strains shows the two branches.

::: figure fig:f7-03-mouse-strains {fig=f7-03-mouse-strains width=1 alt="A time line that ends in 2013. The line C57BL/6 forks in 1951. The upper branch, C57BL/6J, loses a piece of Nnt: this mouse clears sugar slowly. The lower branch, C57BL/6N, has a change in Crb1: flecks in the retina. Between the ends: about 220 generations."}
One name, two branches. The dates of the two marks are not known exactly, and their places on the lines show only the branch.
:::

## The wrong gene gets the blame

Now you can see how a paper goes wrong. Mattapallil and co-workers studied mice in which one gene or another had been switched off, and the eyes of several of these mice had flecks [@mattapallil2012]. But the genes had been switched off in cells of N mice, and the flecks went with *Crb1* in each case.

::: example ex:f7-03-design-the-control (Design: which mice stand beside them?)
A team has switched off a gene G in cells of an N mouse, and has bred a line from it. The question is whether G matters for the eye. They compare with C57BL/6J mice from a breeder, because these are at hand.

*What differs between the two groups?* The gene G. And all the places at which N and J differ, *Crb1* among them. And the cages, the food and the parents.

*Which control differs in G and in nothing else?* Mate two animals that each have one whole and one broken copy of G. By chance, a quarter of the young have two broken copies, and a quarter have two whole ones. They are brothers and sisters, born on one day, in one cage. The *Crb1* of N is in all of them. If they all have flecks, G is innocent.

*What else helps?* Put a whole G back, as Freeman did with *Nnt*. If the eye gets well, the case for G is strong.
:::

Such brothers and sisters are called littermates. "Controls were littermates" is a sentence to look for in a paper on mice.

## Yeast has a history too

There is a famous collection of strains of baker's yeast, in each of which one gene was taken out. Teng and co-workers looked at these strains again, some ten years after they were made [@teng2013]. Most had a *second* changed gene, one that alters the answer to food or to heat. The cells with the second change had taken over the tube, as a fast line takes over a dish.

Think of the protein that goes with us through this volume, Hsp104. The strain without its gene cannot learn to survive heat. Is this the work of Hsp104, or of a second change that nobody saw? Yolanda Sanchez and Susan Lindquist tested it in 1990. They put the gene back, and the cells could do it again [@sanchez1990]. A second change would still have been there.

## Cell lines drift as well

In 2018 Ben-David and co-workers collected 27 samples of one line, MCF-7, from different laboratories, and read their genes [@bendavid2018]. All were MCF-7 by their profile. They differed in their chromosomes, in their shape and in their speed. Of the drugs that stopped some of the samples strongly, at least three quarters did nothing to others.

So a laboratory freezes many small tubes of cells on one day, early on. Every few months it thaws a new one and throws the old culture away. Cells in the freezer do not divide, so they do not drift. The number of times that a culture has been thinned and moved is called the passage number, and a careful paper gives it.

You ask to see the full name with the last letters, the source, the number of generations or passages, and a control with the same history.

::: check chk:f7-03-two-breeders
One team buys treated and untreated mice from one breeder. Another team keeps its own treated line, made from N mice, and buys untreated J mice. Which team has the safer comparison, and what is mixed up with the treatment in the other one?
:::

::: check chk:f7-03-same-profile-different-cells
Two samples of MCF-7 have a match of 97 percent, and one of them divides twice as fast. A colleague says that one of the profiles must be wrong. What do you answer?
:::
