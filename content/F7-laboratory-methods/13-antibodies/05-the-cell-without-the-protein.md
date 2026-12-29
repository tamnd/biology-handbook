---
title: The cell without the protein
---

How would you test a bloodhound that is said to follow one man? You would not only see whether it runs along his path. You would send it into a yard where he has never been. If it barks there, you know enough.

The yard where X has never been is a cell without the gene of X. Everything else is there: all the other proteins, the soap, the milk, the second antibody. If the signal goes, it came from X. If it stays, it came from something else, and no argument helps.

::: definition def:f7-13-knockout-control (Knockout control) {lean="none: a term of laboratory practice"}
A **knockout control** is a sample from cells whose gene for the target has been destroyed, treated like all the other samples.
:::

In yeast this has long been easy. The lane without the gene in our running case is of this kind, and for Hsp104 such a strain was made in 1990 [@sanchez1990]. In human cells it took much work until tools came that cut a chosen gene. Chapter 12, Interfering, tells about the [[gene-knockout]].

## 614 bottles on trial

What happens when somebody takes the bottles that are on sale and tests them all in this way? Riham Ayoubi and co-workers did it, together with ten companies [@ayoubi2023]. @fig:f7-13-trial gives the outcome.

::: evidence ev:f7-13-bottles-on-trial (Do antibodies on sale find their protein?)
*Question.* How many of the antibodies that one can buy find the right protein, and only this one?

*Method.* The team took 614 antibodies for 65 human proteins that have to do with nerve cells. Ten companies gave their products [@ayoubi2023]. For each protein they chose a human cell line that makes it. Then they tested the bottles side by side in up to three uses: on blots, for pulling the folded protein out of juice, and for staining cells with a dye that glows.

*Control.* The same line without the gene of the protein. A good antibody gives a signal in the first line and none in the second.

*Result.* On blots, 27 percent of the mixtures from animals passed, 41 percent of the monoclonal ones, and 67 percent of those made from a known gene. In stains the shares were 22, 31 and 48 percent. More than half of all bottles failed in at least one use.

*Rules out.* That a label is enough. It also rules out that the user was to blame, for all bottles for one protein went through the same hands.

*Open.* These are 65 proteins in a few cell lines, and one way of working for each use. A bottle that failed here may do its work elsewhere, and the reverse.
:::

::: figure fig:f7-13-trial {fig=f7-13-trial width=1 alt="Three groups of three bars: on a blot 27, 41 and 67 percent of the antibodies passed, for pulling out 39, 32 and 54, in a stain 22, 31 and 48. In each group the last bar, antibodies made from a known gene, is the highest."}
The share of bottles that passed the test on cells with and without the gene [@ayoubi2023]. In each group the bars are, from left to right: mixtures from animals, monoclonal antibodies from cell lines, and antibodies made from a known gene.
:::

::: example ex:f7-13-pooled-share (One share for all blots)
The set held 258 mixtures, 165 monoclonal antibodies and 191 made from a gene, $258 + 165 + 191 = 614$ in all. How many passed on a blot? With the rounded shares it is $0.27 \times 258 + 0.41 \times 165 + 0.67 \times 191 = 265.3$ bottles, and $265.3/614 = 0.43$. So a bottle taken by lot from this set passed with a chance of about 43 percent. Keep this number. In @sec:how-far-to-trust-a-positive it will be the starting point.
:::

## What went well

This is no tale of woe. For half to three quarters of the proteins, depending on the use, the team found at least one good bottle. So for many proteins the right tool is on a shelf already, and the question is only which one it is.

The companies had given their products knowing that they might fail. Afterwards they took 73 products from the market and changed the advice for 153 others. And the results are open to all who want to look before they buy.

The study also asked on what ground a company recommends a bottle. Where the ground was a cell without the gene, 80 percent of the stains held, 16 of 20. Where it was a weaker test, 38 percent did.

## A real case: is the protein gone?

The same lane can work the other way round. In 2017 Ann Lin and co-workers wanted to know whether tumour cells in a dish need a protein called MELK. They destroyed its gene and saw that the cells grew as before. But was MELK truly gone? A cut gene sometimes still gives a shortened protein.

So they used two antibodies that hold on to two different regions, one near the front and one near the end of the chain. Both showed a band in the starting cells and none in the cells without the gene [@lin2017]. If only one had been used, a remaining half could have been missed.

Here the lane tests two things in one picture: the antibodies are right, *and* the protein is gone.

## Where the best control has limits

Some genes cannot be removed, because the cell dies. Then one can lower the amount, as Chapter 12, Interfering, tells, and look whether the signal falls in step. Or one can take a cell that never makes the protein and give it the gene. This shows that the hand *can* find X. It does not show that it finds nothing else, for so much X is made that all other things look pale beside it.

And the control counts for the use and the cells in which it was done. An antibody against oestrogen receptor beta was for years in wide use for tissue. In 2017 Sandra Andersson and co-workers tested 13 antibodies against this protein in several ways, and in slices of tissue only one proved specific [@andersson2017]. Many earlier reports had rested on the others.

*What is measured?* The signal that stays when X is gone. *What is assumed?* That the two kinds of cells differ in this gene only, and that no piece of X is left. *What does a reader ask to see?* Both lanes on one sheet, with the loading control below.

::: check chk:f7-13-both-lanes-dark
An antibody shows no band in cells without the gene. It also shows none in the normal cells. A shop writes: "Passed the knockout test." What is missing?
:::

::: check chk:f7-13-overfull-cell
A bottle is recommended because it gives a strong band in cells that were filled with X from an extra gene. Which question does this answer, and which one stays open?
:::
