---
title: Two chains side by side
---

Prick your finger, and a drop of blood holds two kinds of chain in equal numbers. The alpha chain of haemoglobin has 141 amino acids, and the beta chain has 146. Here is how each of them begins, one letter for each amino acid, as in Chapter 3, Reading a sequence:

`VLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSF`

`VHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYP`

Both hold the word `WGKV`, and a little later `EAL`. But the words do not stand under each other, and luck can do more than one thinks. So you need two things: a fair way to lay the chains side by side, and a measure of what luck gives.

## Slide, then cut

Write the two chains on two strips of paper. Slide one along the other and count the places where the same letter stands above and below. For most shifts you count between 5 and 14. Move the alpha strip five places to the right, and the count jumps to 44.

Now look where the 44 are. All but three stand in the last two thirds of the chains. In the first third a shift of one place is better. No single shift fits the whole, so take scissors. Cut the strips where the fit changes, and move the pieces apart. The empty places that you leave are called gaps, and one writes a dash for each. @fig:m1-16-alignment shows the result.

::: figure fig:m1-16-alignment {fig=m1-16-alignment width=1 alt="The alpha chain and the beta chain of human haemoglobin in three double rows of letters, alpha above and beta below. Places with the same letter are shaded. There are 62 such places. Three gaps are drawn as dashes: one place near the start of alpha, two places in beta near place 20, and six places in alpha near place 50. Two marked places show a histidine in both chains: the one that holds the iron and the one across from it."}
The two chains of your haemoglobin laid side by side. Shaded: the same amino acid in both chains, at 62 of the 139 places where a letter stands above a letter. The dashes are gaps. The two marks show the histidines on both sides of the haem.
:::

::: definition def:m1-16-sequence-alignment (Sequence alignment) {lean="none: a term of biology, not a statement of mathematics"}
A **sequence alignment** writes two or more sequences one under the other, in their order and with gaps, so that each letter stands under the one that it is compared with.
:::

What does a gap mean? In the living line of descent, letters are now and then lost from a gene or added to it. A gap says: here one chain has something that the other does not have. It does not say which of the two changed. Six amino acids of beta have no partner in alpha. From two chains you cannot tell whether alpha lost them or beta gained them.

## A price for each gap

If gaps were free, you could make any two sequences agree. You would only push each letter along until its twin arrives. So a gap must have a price. A good pair gets points, and a bad one loses some.

The points come from experience. In 1992 Steven and Jorja Henikoff counted, in blocks of related proteins, how often one amino acid stands where another stood [@henikoff1992]. Leucine and isoleucine are both oily and of the same size, and they often trade places. That pair gets 2 points. Two equal leucines get 4. Leucine against aspartate, oily against charged, costs 4 points. In this chapter a gap costs 11 points, and one more for each place in it.

A computer then finds the alignment with the highest sum. There are far too many to try them all. So it fills a table from one corner to the other and keeps at each step the best way to come so far. Saul Needleman and Christian Wunsch published this method in 1970 [@needleman1970].

::: definition def:m1-16-sequence-identity (Sequence identity) {lean="none: a term of biology, not a statement of mathematics"}
The **sequence identity** of two aligned sequences is the number of places with the same letter, divided by the number of places where a letter stands above a letter.
:::

::: example ex:m1-16-identity (The identity of alpha and beta)
The alignment has three gaps: one place, two places and six places long. They leave $N = 139$ places where a letter stands above a letter. At $n = 62$ of these the letters agree. The identity is
$$ I = \frac{n}{N} = 0.45, $$
or 45 percent. Some programs divide by the length of the shorter chain, here 141, and get 44 percent. So a careful writer says what stands under the line.
:::

## What luck gives

Is 45 percent much? There are 20 amino acids, so you might think that two unrelated chains agree at one place in twenty. But some amino acids are far more common than others. And the program is free to push its gaps to the best places. Whoever searches finds. So let luck show what it can do.

::: evidence ev:m1-16-scrambled (Is the likeness of alpha and beta more than luck?)
*Question.* Could two chains with the make-up of alpha and beta agree at 62 places by luck?

*Method.* A program scrambles the letters of the beta chain, as you shuffle a pack of cards. Then it finds the best alignment of the scrambled chain with alpha, by the same rules, and counts. It does this 1,000 times. The sequences are those of UniProt [@uniprotm1ch16].

*Control.* The scrambled chain is the control. It has the same length and the same number of each amino acid as beta. Only the order is lost.

*Result.* The scrambled chains agree with alpha at 30 places on average, and at 43 in the best case. The real beta chain agrees at 62. Its score is 277 points. The best of the 1,000 scrambled chains reaches 4 points.

*Rules out.* Luck, and also the idea that the likeness comes only from the same mixture of amino acids.

*Open.* The test shows that the order of the letters is shared. It does not show how that came about. A copy of one ancestor is the plain explanation, and the next sections bring independent signs of it.
:::

Thirty places by luck is more than a fifth of the chain. Keep that number in mind when somebody tells you that two proteins are "20 percent the same". @fig:m1-16-luck shows the test for three pairs.

::: figure fig:m1-16-luck {fig=m1-16-luck width=1 alt="Three histograms one above the other with the same axis: number of places that agree, from 10 to 70. Each shows 1,000 scrambled chains, with the hump near 28 to 30. A vertical line marks the real chain. Alpha and beta: the line stands at 62, far to the right of the hump. Alpha and myoglobin: the line stands at 38, at the right edge of the hump. Leghaemoglobin and myoglobin: the line stands at 28, in the middle of the hump."}
What luck gives. Grey: the number of places that agree in 1,000 alignments with a scrambled chain. Line: the real chain. (a) Human alpha and beta. (b) Human alpha and human myoglobin. (c) Leghaemoglobin of the soybean, *Glycine max*, and human myoglobin.
:::

In (a) no doubt is left. In (b) the count of 38 lies at the edge: 4 of the 1,000 scrambled chains do as well. The score is a finer measure than the count, because it also sees that oily stands on oily. Here the real pair has 101 points, and no scrambled one gets above zero. In (c) the count says nothing at all. More than half of the scrambled chains do as well as the real one.

And yet you have seen on the first page that leghaemoglobin has the globin fold. So a low identity does not show that two proteins are unrelated. It shows that this test has come to its limit.

::: remark rem:m1-16-twilight
Burkhard Rost compared more than a million pairs of proteins with known folds. Above about 30 percent identity nine pairs in ten were related. Below 25 percent it was fewer than one in ten [@rost1999]. The stretch between, from about 20 to 35 percent, is called the twilight zone. The limits hold for long stretches of chain. A short word of five letters can agree by luck even at 100 percent.
:::

::: check chk:m1-16-small-alignment
Lay these two pieces side by side with one gap: `HGKKVADAL` and `HGKKVLGADAL`. How long is the gap? What is the identity?
:::

::: check chk:m1-16-which-pair
Two pairs of chains have both 26 percent identity. In the first pair the aligned stretch is 145 places long, in the second 19. Which likeness do you trust more, and what would you do to test it?
:::
