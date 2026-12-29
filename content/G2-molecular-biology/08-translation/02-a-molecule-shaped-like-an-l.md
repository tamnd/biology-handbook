---
title: A molecule shaped like an L
---

Robert Holley and his co-workers took the small RNA of a great heap of baker's yeast and shook it from one liquid into another, again and again, until one kind was left. It carried alanine. They cut it into pieces, sorted the pieces, and fitted their ends together like the parts of a torn letter. In 1965 they printed the whole sequence, 77 letters [@holley1965]. It was the first nucleic acid that anybody had read from end to end.

::: definition def:g2-08-transfer-rna (Transfer RNA) {lean="none: a molecule named by its use"}
A **transfer RNA**, tRNA for short, is an RNA of about 80 nucleotides that carries one amino acid on its 3' end and pairs with a codon by three bases of its own.
:::

## A strand that pairs with itself

A strand of RNA can bend back and pair with itself, as a strip of sticky tape does when you are careless. Where two stretches fit, a short double helix forms, and between them a loop stays open. The group printed three ways to fold their sequence. One of them looked like a leaf of clover. When other tRNAs were read, each of them could be drawn as this leaf.

Follow one strand through @fig:g2-08-trna, on the left. It is the tRNA for phenylalanine from yeast, with 76 nucleotides [@shi2000]. Begin at the 5' end, at the top.

1. Letters 1 to 7 are one side of the *acceptor stem*. Their partners are the letters 66 to 72, almost at the other end of the strand.
2. The strand turns left and makes the first arm, with 4 pairs and a loop.
3. At the bottom it makes the second arm, with 5 pairs and a loop of 7 letters. The three in the middle of this loop are 34, 35 and 36.
4. A short stretch of 5 letters follows. It differs much from one tRNA to the next.
5. On the right is the third arm, with 5 pairs and a loop.
6. The strand closes the acceptor stem and runs on for four letters without a partner. The last three are CCA in every working tRNA. The amino acid hangs on the last A.

::: figure fig:g2-08-trna {fig=g2-08-trna width=1 alt="Left: the cloverleaf of the phenylalanine transfer RNA of yeast, 76 letters with 21 base pairs in four stems. The acceptor stem with the 5 prime and 3 prime ends is at the top, and the anticodon with the letters G, A, A is at the bottom, coloured. Right: the same molecule from its measured coordinates, a ribbon in the form of an L with the same colours. The amino acid end is at the top right, the anticodon at the bottom, 7.2 nanometres apart."}
One molecule, two drawings. Left: which letter pairs with which. Right: where each letter is in space, from entry 1EHZ of the Protein Data Bank [@shi2000]. The colours are the same on both sides.
:::

::: definition def:g2-08-anticodon (Anticodon) {lean="none: a part named by its use"}
The **anticodon** is the three bases in the middle of the lower loop of a tRNA. They pair with the three bases of a codon, and the two strands run in opposite directions.
:::

Some letters in the drawing have a dark ring. Enzymes have changed them after the RNA was made. This tRNA has 14 of them among its 76 letters. D and Ψ stand for two changed forms of U, and T is a U with an added $\mathrm{CH_3}$ group. Holley's group had to work out what each strange letter was.

Directions cause more mistakes here than anything else, so do one slowly.

::: example ex:g2-08-write-an-anticodon (Which anticodon reads CUG?)
The fourth codon of the message for human beta-globin is 5'-CUG-3', for leucine. Which anticodon fits it with three usual pairs?

Write the codon from 5' to 3', and put the partners below it: C with G, U with A, G with C.

- codon: 5'-C U G-3'
- anticodon: 3'-G A C-5'

The lower strand runs the other way, so its 5' end is on the right. Written in the usual order it is 5'-CAG-3'. Mark the ends, and you cannot go wrong: the *first* base of the anticodon meets the *third* base of the codon. If you forget the ends, you get "GAC". Read from 5' to 3', that anticodon fits 5'-GUC-3', a codon for valine.
:::

## How do we know that the leaf is real?

A drawing on paper is cheap. Out of 76 letters you can always find some that pair. The test comes from a second tRNA. If two letters form a pair that matters, a change on one side should come with a fitting change on the other side.

::: evidence ev:g2-08-covariation (Do the pairs of the cloverleaf exist?)
*Question.* Are the stems of the cloverleaf real, or an accident of one sequence?

*Method.* Lay two tRNAs on each other that have the same number of letters in their stems: the one for phenylalanine from yeast and the one for glutamine from *E. coli*. The sequences are in the entries 1EHZ and 1GTR [@shi2000; @rould1991]. Look at the 20 pairs of the leaf that both records hold.

*Control.* Test the same letters with a wrong partner, the neighbour of the right one. In the tRNA for glutamine only 7 or 8 of the 20 then fit, as chance would do now and then.

*Result.* With the right partners 19 of the 20 places have an A with U or a G with C. At 9 places both letters differ between the two molecules. At 8 of these 9 the two new letters fit each other again. Chance would do this at about 2 of 9 places.

*Rules out.* That the stems are an accident. Two letters far apart in the strand changed together, and only a pair between them explains it.

*Open.* This shows which letter meets which. It says nothing about the shape in space.
:::

This way of thinking is called *covariation*. It needs only sequences, and it has shown the folds of far larger RNAs.

## From the leaf to the L

The shape came in 1974, from X-rays and crystals of this same yeast tRNA. Two groups found it at about the same time, one round Alexander Rich in Cambridge, Massachusetts, the other round Aaron Klug in Cambridge, England [@kim1974; @robertus1974]. The crystals differed, and the shape was the same: an L.

Look at @fig:g2-08-trna, on the right, and find how the leaf folds. The acceptor stem and the right arm stack end on end and form one rod. The left arm and the lower arm stack and form another. The two rods meet at a right angle, where the loops of the left and the right arm touch. So each limb of the L is one right-handed helix with a joint in it.

And now see where the two ends that matter are. The amino acid hangs at one tip. The anticodon is at the other. In the coordinates of 1EHZ the last A and the middle base of the anticodon are \qty{7.2}{nm} apart, measured between the first carbons of their sugars. That is as long as 21 pairs of a double helix. The side chain never comes near the codon. No mould could work over this distance.

Two tRNAs can stand side by side with their anticodons on two codons that follow each other. Their other tips can then meet too, and there two amino acids are joined.

::: check chk:g2-08-count-the-pairs
The four stems have 7, 4, 5 and 5 pairs. How many of the 76 letters are in a pair of a stem, and how many are not?
:::

::: check chk:g2-08-changed-pair
In a tRNA one G of the acceptor stem is changed to A, and the tRNA no longer works. Which second change could make it work again? Which idea of this section would that support?
:::
