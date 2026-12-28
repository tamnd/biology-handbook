---
title: Two trees for one question
---

Put four kinds of animal on the table: a sponge, a comb jelly, *Trichoplax* and yourself. You stand for all animals with two mirror halves, and the [[cnidarian>|jellyfish and corals]] stand beside you. For most of the 20th century the first cut between them looked easy.

Recall two words from Volume E1. A *clade* is an ancestor with all its descendants. Two clades that part at one fork are *sister groups*. The question of the chapter now has an exact form: which clade is the sister group of all other animals together, the sponges or the comb jellies? @fig:a1-04-fork shows both answers.

::: figure fig:a1-04-fork {fig=a1-04-fork width=1 alt="Two trees side by side, each with the same five tips: sponges, comb jellies, placozoans, jellyfish and corals, and animals with two mirror halves. In tree a the first fork parts the sponges from all others, and the comb jellies leave next. In tree b the first fork parts the comb jellies from all others, and the sponges leave next. The rest of the two trees is the same. A question mark stands at the first fork of each tree."}
The fork that is not decided. (a) Sponges are the sister group of all other animals. (b) Comb jellies are. The rest is the same in both trees. The length of the lines has no meaning. The place of the placozoans is also debated; most studies put them here.
:::

A warning before you go on. "Left first" is a short way of speaking. At the first fork two lines part, and neither of them leaves the other. Both have been changing ever since.

## The old reasoning

Sponges have no nerves, no muscles and no gut. Their collar cells look like choanoflagellates, the near relatives of animals. So the old story ran like this: first came a ball of cells with collars, then sponges, and later on one line gained nerves, muscles and a gut. The comb jellies, clear and round like jellyfish, went beside the jellyfish.

It is a neat story, and it has a weak spot. You know from Volume E1 that a trait which all had from the start shows no kinship. "No nerves" is such a trait, *if* the first animals had none. If they had some, the lack of nerves in a sponge is a loss. The body forms cannot say which.

## Then came the genes

From 2008 on, teams compared hundreds of genes in many animals. Now the letters would decide, people hoped. They did not.

| Year | Study | Material | First branch |
| --- | --- | --- | --- |
| 2008 | Dunn and others | many genes, 29 new animals | comb jellies [@dunn2008] |
| 2009 | Philippe and others | 128 genes | sponges [@philippe2009] |
| 2013 | Ryan and others | first genome of a comb jelly | comb jellies [@ryan2013] |
| 2015 | Pisani and others | earlier data, other models | sponges [@pisani2015] |
| 2017 | Simion and others | 1,719 genes | sponges [@simion2017] |
| 2017 | Whelan and others | many more comb jellies | comb jellies [@whelan2017] |
| 2021 | Li and others | 15 earlier studies, one method | comb jellies [@li2021] |
| 2021 | Redmond and McLysaght | earlier data, better models | no support for comb jellies [@redmond2021] |

All these people are careful, and most of their data can be opened by anyone. Why can the same letters give two answers?

## Long lines that look alike

The living comb jellies are close relatives of one another, but the line that leads to them is long. Their genes have changed much since they parted from ours. The computer also needs relatives outside the animals, the *outgroup*, to find where the tree begins. They, too, sit on long lines. And two long lines can look alike by accident.

::: example ex:a1-04-long-lines (Alike by accident)
Take 400 places in a protein where two long lines have changed so often that nothing of the old letter is left. At how many places do the two agree by chance? The numbers are made up.

*If all 20 building blocks fit at each place.* One in 20 agrees: $400 / 20 = 20$ places.

*If only 4 building blocks fit at each place,* because the protein would not work with others, one in 4 agrees: $400 / 4 = 100$ places.

Now a computer compares the lines. Its rules say that all 20 fit everywhere. It expects 20 agreements and finds 100. It takes the 80 extra ones for signs of kinship, and it pulls the two long lines together.
:::

This error is called *long branch attraction*. The rules by which a computer thinks that letters change are called the *model*. If the model is wrong, more genes do not help. The error grows with them, and the computer becomes more and more certain of it.

Those who favour sponges say: this is what happened. The long line of the comb jellies is pulled down to the long lines of the outgroup, and so it lands at the first fork. With models that allow for different places in a protein, and with near relatives as the outgroup, the sponges come first [@pisani2015]. Paschalia Kapli and Maximilian Telford added a test. They worked out that errors of this kind push more towards the tree with comb jellies first than towards the other one [@kapli2020].

Those who favour comb jellies answer: look at how special your conditions are.

::: evidence ev:a1-04-fifteen-studies (Fifteen studies under one method)
*Question.* Why do studies of the same kind disagree?

*Method.* Yuanning Li and co-workers took the data of 15 earlier studies. They analysed all of them again in the same way, with several models and several outgroups.

*Control.* The same data with one thing changed at a time: the model, or the choice of the outgroup.

*Result.* Comb jellies came out first over the whole range of conditions. Sponges came out first only in some analyses, when most outgroups were left out and one family of models with hundreds of classes of places was used. These models did not fit the data better than others with far fewer classes [@li2021].

*Rules out.* That the difference comes from the choice of genes. The model and the outgroup make the result.

*Open.* Which model is right. A model that fits best among those tried can still be wrong in the point that matters here.
:::

::: principle prin:a1-04-more-data (More data do not repair a wrong model) {scope="trees that a computer finds from letters of genes or proteins" evidence=ev:a1-04-fifteen-studies lean="none: a rule of method in words; Volume E3 gives the case that can be proved"}
If the rules of change in the calculation are wrong, more data can make a wrong tree look more certain. High support shows that the data and the model agree. It does not show that the tree is true.
:::

The two sides still answer each other. In 2023 Nathan Whelan and Kenneth Halanych wrote that the available data do not rule out comb jellies [@whelan2023]. After fifteen years of longer and longer lists of letters, some people looked for evidence of another kind.

::: check chk:a1-04-more-genes
A team has 100 genes and a wrong model, and gets the wrong tree with a support of 70 percent. It adds 900 genes and keeps the model. What do you expect to happen to the support, and why?
:::

::: check chk:a1-04-old-trait
Sponges and choanoflagellates both have cells with collars. A friend says: "So sponges are the closest relatives of the choanoflagellates." Explain the mistake with the two trees of the figure.
:::

## In Volume E1 {#sec:a1-04-trees-link link=E1}

Volume E1 builds the ideas of this section from the start: the [[clade]], the [[sister-group]], the [[outgroup]] and the [[shared-new-trait]]. There you draw a tree by hand from a table of traits.

## What comes next

Letters change by the million. Is there something in a genome that changes seldom and cannot change back? The next section puts it into your hands, as a pile of cards.
