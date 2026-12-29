---
title: RNA back into DNA
---

In a laboratory in Madison, Wisconsin, a small tube stands in warm water. In it is a virus of chickens, opened with a little detergent, and with it the four building blocks of DNA. There is no cell in the tube and no DNA. The virus has genes of RNA. Nothing should happen here that has to do with DNA. But after some minutes there is DNA in the tube, and with each minute there is more.

That was in the spring of 1970. To see why the people at the bench were not surprised, and nearly all others were, go back a few years.

## A virus that stays

Rous sarcoma virus makes tumours in chickens. Cells in a dish that take it up change their shape and their growth. And they stay changed: a cell divides, and its daughters have the new shape and give off virus too. It looks like an inherited trait. But the virus carries RNA and no DNA. How does the trait get into the daughters, division after division?

Howard Temin, in Madison, proposed an answer in 1963 and 1964. The virus RNA is copied into DNA, this DNA joins a chromosome, and from then on the cell copies it with its own genes. Temin called the virus in this form a [provirus]{.idx} [@temin1977]. One observation spoke for it. A substance that stops the making of RNA from DNA also stopped the making of virus. So DNA seemed to be needed on the way.

The idea met with what Temin later called "a generally hostile reception" [@temin1977]. Nobody knew an enzyme that could do the first step. Enzymes that copy DNA into DNA were known, and enzymes that copy DNA into RNA. RNA into DNA was missing from the list, and many took the list to be complete.

::: compare cmp:g2-14-provirus-ideas (Two ideas and what each expects)
| | RNA is copied only into RNA | RNA is copied into DNA first |
| --- | --- | --- |
| Opened virus with building blocks of DNA | no DNA | DNA |
| The same, but the RNA of the virus is destroyed first | no DNA | no DNA |
| Building blocks of RNA instead | perhaps RNA | no product of this enzyme |
| DNA of an infected cell | has nothing of the virus | has the genes of the virus |
:::

The second line looks useless at first, for both ideas say the same. It is the control that gives the first line its meaning. If DNA is made even without the RNA of the virus, then some bit of DNA from a cell has been copied, and the result says nothing.

## The tubes of 1970

Satoshi Mizutani had come to Temin's laboratory after a doctorate and did the decisive tests. At the Massachusetts Institute of Technology David Baltimore asked the same question of another virus, one that causes leukaemia in mice. Neither knew of the other's work at first [@coffin2021]. *Nature* printed both papers on 27 June 1970, side by side [@temin1970; @baltimore1970]. The tests are drawn in @fig:g2-14-tubes-1970.

::: evidence ev:g2-14-tubes-1970 (A virus of RNA that makes DNA)
*Question.* Is there an enzyme in the virus that copies RNA into DNA?

*Method.* The virus was cleaned and opened with a detergent. The four building blocks of DNA were added, one of them with radioactive hydrogen in it. From time to time a sample was taken, long chains were brought down with acid, and the radioactivity in them was counted.

*Control.* The same with the RNA of the virus destroyed first by a ribonuclease, with building blocks of RNA, and with virus that had been heated.

*Result.* The label went into long chains, more with each minute. A deoxyribonuclease took these chains apart, so they were DNA. When the RNA had been destroyed first, hardly any DNA was made. The building blocks of RNA gave no such product, and heat ended the activity [@temin1970; @lasker2020]. Baltimore found the same in the mouse virus [@baltimore1970].

*Rules out.* That DNA from a cell, carried over as dirt, was the template. Then the loss of the RNA would not have mattered.

*Open.* Whether this happens in a living cell, and whether the DNA joins a chromosome. The next two or three years answered it: DNA taken from infected cells could start an infection by itself [@temin1977].
:::

::: figure fig:g2-14-tubes-1970 {fig=g2-14-tubes-1970 width=1 alt="Five tubes in a row, each with opened virus particles. 1: with the four building blocks of DNA; long blue chains are drawn, and below stands: DNA. An arrow leads from tube 1 to tube 2, to which a DNA cutter was added: the chains are in short pieces. 3: the RNA was destroyed first; hardly any DNA. 4: building blocks of RNA; no DNA. 5: heated virus; no DNA."}
The tests of 1970 as tubes. The virus of tube 1 makes long chains. Tube 2 shows that they are DNA, for an enzyme that cuts nothing else takes them apart. Tubes 3 to 5 are the controls. A drawing without counts.
:::

::: definition def:g2-14-reverse-transcriptase (Reverse transcriptase) {lean="none: a term of biology"}
A **reverse transcriptase** is an enzyme that makes DNA with RNA as its template.
:::

The name is not from the papers. It was made up by John Tooze, an editor of *Nature* [@coffin2021]. It says that the step goes against the usual direction of [[transcription>]]. In its chemistry nothing is reversed. The enzyme adds nucleotides at the 3' end like any DNA polymerase, and it needs a [[primer]] with a free 3' end. Even the pairs are the old ones: opposite U of the template it puts an A.

::: example ex:g2-14-copy-back (From RNA to double-stranded DNA)
Copy the piece of RNA 5'-AUGGCUUACG-3' into DNA with two strands.

*First strand.* It runs the other way, so begin at the 3' end of the RNA. G is paired with C, C with G, A with T, U with A, and so on:

`5'-CGTAAGCCAT-3'`

*Second strand.* Now this DNA is the template:

`5'-ATGGCTTACG-3'`

*Check.* The second strand should read as the RNA does, with T in place of U. It does.
:::

DNA that has been copied from RNA is called [complementary DNA]{.idx}, or cDNA. It is a common tool, for DNA is easier to keep and to read than RNA. Volume F7 has the method.

## The way of a retrovirus

::: definition def:g2-14-retrovirus (Retrovirus) {lean="none: a term of biology"}
A **retrovirus** is a virus with genes of RNA that are copied into DNA in the cell and then joined to the DNA of a chromosome.
:::

@fig:g2-14-retrovirus-strip shows how such a virus gets into a chromosome and out again.

::: mechanism mech:g2-14-retrovirus (How a retrovirus becomes a part of a chromosome)
1. *Enter.* The particle joins with the membrane of the cell. Its RNA goes in, and with it the enzymes that the particle carries.
2. *Copy back.* The reverse transcriptase makes a first strand of DNA on the RNA. The RNA is broken down on the way, and a second strand of DNA is made on the first.
3. *Join.* A second enzyme of the virus, the integrase, takes the ends of the DNA and joins them to a cut in a chromosome. This is the provirus.
4. *Read out.* The cell reads the provirus as it reads its own genes. It makes long RNA and proteins, and new particles leave the cell.

::: figure fig:g2-14-retrovirus-strip {fig=g2-14-retrovirus-strip width=1 alt="Four panels. 1, enter: a round particle with an orange RNA thread and a plum enzyme joins with the membrane of a cell. 2, copy back: a blue strand of DNA grows on the orange RNA, with the enzyme at its 3' end. 3, join: a short double strand of DNA sits between two halves of a long grey-blue chromosome. 4, read out: orange RNA leaves the chromosome, and a new particle buds from the membrane."}
From RNA to a place in a chromosome and back. The proteins of the virus are plum, its RNA orange and DNA blue. Not to scale.
:::
:::

Compare the third step with @fig:g2-14-cut-and-paste. An enzyme holds the two ends of a piece of DNA, cuts the target with a step, and joins the 3' ends. A short target-site duplication is left on both sides here too. The integrase and the transposase do the same chemistry, and parts of them have nearly the same shape [@hickman2005].

Reverse transcriptases make more mistakes than the DNA polymerases of the cell, since they have no part that goes back to correct. So the offspring of a retrovirus differ from each other. HIV is a retrovirus, and that is one reason why it changes so fast. Some of the medicines against it block the reverse transcriptase [@alberts2023].

## And the central dogma?

An unsigned article in the same number of *Nature* had the heading "Central dogma reversed". Francis Crick answered there within weeks [@crick1970]. The dogma was never the sentence "DNA makes RNA makes protein". It says that the order of the building blocks can pass from nucleic acid to nucleic acid and from nucleic acid to protein, and not from protein back. The step from RNA to DNA had been listed as possible, and nobody had seen it. In 1970 it was seen.

::: check chk:g2-14-control-first
Why is the tube in which the RNA was destroyed *first* a better control than a tube in which the RNA is destroyed at the end?
:::

::: check chk:g2-14-dogma-broken
Which observation *would* go against the central dogma as Crick stated it?
:::

::: check chk:g2-14-cure-by-division
A cell has a provirus in one chromosome. It divides ten times. Which share of the descendants has the provirus?
:::
