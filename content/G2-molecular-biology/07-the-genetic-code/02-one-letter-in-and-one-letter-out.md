---
title: One letter in, one letter out
---

Read this: THEFATCATATETHEBIGRAT. If you know that each word has three letters, it is easy: THE FAT CAT ATE THE BIG RAT. You need two things only, the place where the first word starts and the length of a word.

Now spoil it, as in @fig:g2-07-sentence-strip.

::: figure fig:g2-07-sentence-strip {fig=g2-07-sentence-strip width=1 alt="Four rows of letters in boxes, in groups of three. Row 1, as written: THE FAT CAT ATE THE BIG RAT. Row 2, one letter lost: THE ATC ATA TET HEB IGR AT, with all groups after the first in grey. Row 3, one lost and one added: THE ATC AXT ATE THE BIG RAT, with two groups in grey and a red X. Row 4, three added: THE FXA TCA XTA TEX THE BIG RAT, with four groups in grey and three red letters X."}
A sentence of three-letter words, read by a machine that takes three letters at a time. Grey words are spoiled. One lost letter spoils all that follows. One lost and one added letter spoil only the words between them. Three added letters bring the reader back into step.
:::

A reader who takes three letters at a time has no way to notice that one is missing. After the loss each word takes its last letter from the next word, to the end of the line. In a chain of amino acids this means: right up to the fault, and wrong from there on.

But look at the third row. A second fault of the *opposite* kind brings the rest back into step. Two words are spoiled, and the others are as before. If the two spoiled words do not matter much, the sentence can still be used. So two faults can be better than one.

The last row is the test that we need. Three letters are added, at three places. One of them spoils the sentence, and so do two. With three the end is in step again, for *three letters are one word*. If words had four letters, it would take four.

So here is the plan. Find a gene in which you can add and take away single letters. Then count how many added letters it takes to bring it back.

## A gene that shows its health overnight

The gene was one you know from Volume G1. The phage T4 grows in the bacterium *Escherichia coli*. Mutants in the part of its DNA that is called rII grow on strain B, but not on strain K-12(λ). So a dish of K-12(λ) is a test of the gene. If the gene works, each family of phages makes a clear hole in the lawn, a plaque. If not, the lawn stays whole. The rII part has two pieces, A and B, and each spells its own protein [@benzer1959].

The first mutant was called FC 0. It lay in the B piece, and it was made with proflavin, a yellow dye. Such dyes have flat molecules that slide in between two neighbouring pairs of bases. When DNA with a dye molecule in it is copied, a base may be added or left out. Of 126 mutants made with a dye of this kind, only 6 still had a little of the gene's work left. Of the mutants in which one base is *exchanged* for another, about half have [@crick1961]. An added or a lost letter is a hard fault.

## Faults that mend each other

Phages with FC 0 were put on K-12(λ) in great numbers. Now and then one of them made a plaque. There are two possible reasons. The old fault may have gone away. This is a [[reverse-mutation]]. Or the old fault may still be there, together with a second one that makes up for it.

A cross can tell the two apart. Let the mended phage mate with a normal one in the same bacterium. The DNA of the two can break and join between the two faults ([[intragenic-recombination]], Volume G1). If there are two faults, some offspring will carry the second fault without the first. That is what came out, in at least 18 cases, and a true return was found in one case or two. Each second fault lay near the first. And each of them by itself spoiled the gene.

Such a second fault is called a *suppressor*. Now the group searched for suppressors of a suppressor, and then for suppressors of those. In the end they had about eighty mutants, all in the first part of the B piece.

They gave each a sign. FC 0 got a plus. Its suppressors got a minus, and the suppressors of a minus got a plus. The idea was that a plus adds one letter and a minus takes one away. It could have been the other way round, and for the argument it makes no difference.

## Predictions first

Write down what each idea about the length of a word forbids. A plus is one added letter. "Alive" means that the gene can work, if the few spoiled words between the faults do no harm.

| Faults in one gene | Words of two | Words of three | Words of four |
| --- | --- | --- | --- |
| plus | dead | dead | dead |
| plus and minus | alive | alive | alive |
| plus and plus | alive | dead | dead |
| plus, plus and plus | dead | alive | dead |
| four times plus | alive | dead | alive |

The second line is the same in all three columns. So pairs of plus with minus tell us that the picture of added and lost letters is good, but not how long a word is. The third and fourth lines decide.

::: evidence ev:g2-07-three-additions (How many added letters bring the gene back?)
*Question.* How many letters does the gene need to gain before its end is in step again?

*Method.* Crick, Barnett, Brenner and Richard Watts-Tobin crossed phages with single faults until two or three faults stood in one piece of DNA. Then they set the phages on a lawn of K-12(λ) and looked for plaques [@crick1961].

*Control.* Each of the faults by itself gave no growth. Two phages with a plus and a minus, one in each, were put into the same bacterium together. They did not help each other. So the two faults must be in the *same* DNA. Faults in two different genes do help each other, as in the test of [[complementation]].

*Result.* Pairs with the same sign, 14 of them, all stayed dead. Of 34 pairs of a plus with a minus, 25 grew like the normal phage or nearly so, and 9 did not. Then came the triples: five sets of three plus, and one of three minus. All six grew.

*Rules out.* Words of two letters, for then two plus would have been enough. Words of four, for then three plus would still be dead. It also rules out a message with a sign between its words. A sign would put the reader into step after each word, and one lost letter would spoil one word only.

*Open.* If each dye fault had added *two* letters, words of six would give the same result. The authors said so: the length is three, or a multiple of three.
:::

The nine dead pairs did not lie anywhere. @fig:g2-07-plus-with-minus shows them.

::: figure fig:g2-07-plus-with-minus {fig=g2-07-plus-with-minus width=1 alt="A table of seven columns with plus mutants, FC 41, 0, 40, 42, 58, 63 and 38, and seven rows with minus mutants, FC 1, 86, 9, 82, 21, 88 and 87. Twenty-five places have a filled blue circle for growth. Nine places have an open square for no growth: four in the row FC 87, two in FC 88, and one each in FC 9, FC 82 and FC 21. These nine lie toward the lower left. Fifteen places have a small dot because the paper gives no result."}
Pairs of a plus with a minus in one gene, on the strain that tests it. A filled circle means growth like the normal phage or nearly so. A square means no growth. A dot means that the paper has no result. Redrawn from the table of 1961 [@crick1961].
:::

They crowd in one corner, so chance did not put them there. The stretch between a plus and a minus is read out of step. The authors guessed that in these nine pairs the shifted words include one that the cell cannot use at all. They called it a barrier. @sec:the-frame-that-counts comes back to it.

The rest of the pairs held a surprise. In 25 of 34 cases a row of wrong words did no great harm. Suppose now that only 20 of the 64 words had a meaning, and 44 had none. Then almost any shifted stretch would run into an empty word soon. So most words must have a meaning. This was a hint about the 43 words that our count left over.

::: principle prin:g2-07-triplet-code (The message is read in threes) {scope="messenger RNA read by ribosomes" evidence=ev:g2-07-three-additions}
A ribosome takes the message in steps of three bases, side by side, with no sign between them. The place of the first word fixes all the others.

*Exceptions.* At a few places in certain messages, above all of viruses, a ribosome slips by one base and goes on in another frame. The bases there help it to slip, and the cell or the virus depends on the shifted product [@alberts2023].
:::

::: example ex:g2-07-sum-of-signs (Add up the signs)
A gene has lost 7 letters at one place. Further on 4 letters have been added. Is the end in step?

*Step 1. Give signs.* The loss is $-7$, the gain $+4$. The sum is $-3$.

*Step 2. Divide by three.* $-3$ is a multiple of three, so the words behind the second place stand as they did before.

*Step 3. Say what is lost.* Between the two places the words are out of step. In the whole chain there is one amino acid less.

*A second case.* Lost 5, gained 4: the sum is $-1$, and all words from the first fault on are wrong.
:::

::: check chk:g2-07-five-faults
A phage has four plus faults and one minus fault in the B piece, all close together. Will it grow on K-12(λ), if the shifted words do no harm? What if the minus is lost by a cross?
:::

::: check chk:g2-07-no-help-from-outside
Someone says: "Plus and minus mend each other because each makes a protein that helps the other." Which control speaks against it?
:::

This was a proof by counting plaques, and no one had seen a base. It told how long a word is, and not what a single word means. In the same year two people in a laboratory near Washington found the first word, with a tube of sap from bacteria.
