---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-06-read-loops {level=1 kind=context}
A finished message is paired with one strand of its cloned gene. In the microscope you see, from the 5' end of the message on, these parts. The numbers are bases or base pairs: double 200, loop 900, double 150, loop 2,400, double 700.

1. How many exons and introns do you see, and how long are they?
2. At the 3' end of the message a thin thread hangs free. What is it?
:::

::: exercise exr:g2-06-who-is-eaten {level=1 kind=context}
An enzyme takes nucleotides off RNA from the 5' end. It needs a free 5' end with one phosphate. What happens to each of these?

1. A finished message with its cap.
2. The piece behind the cut at the tail signal, which has no cap and one phosphate at its 5' end.
3. An intron as a lariat.
:::

::: exercise exr:g2-06-cut-and-join {level=1 kind=computation}
A made-up gene, coding strand: 5'-ATGGCTCAGGTAAGTCTTGCACTGACTTTCCCTTCAGGATTGGAAATAA-3'. The intron begins with GTAAGT and ends with the last AG that has a T and a C before it.

1. Write the message as RNA, without cap and tail.
2. Translate it. The codons that you need: AUG Met, GCU Ala, CAG Gln, GAU Asp, UGG Trp, AAA Lys, UAA stop.
3. Which A is the likely branch, and why not one in the exons?
:::

::: exercise exr:g2-06-score-sites {level=1 kind=data}
U1 fits best to CAG|GTAAGT (written as DNA). Count the letters that agree, out of nine, for each of these borders, and put them in order.

1. CAG|GTTGGT, intron 1 of beta-globin.
2. AGG|GTGAGT, intron 2 of beta-globin.
3. CAG|GCAAGT, a made-up border of the rare kind with GC.
4. GAA|GTTGGT, inside exon 1 of beta-globin.
:::

::: exercise exr:g2-06-lost-signal {level=2 kind=context}
In cells in a dish, the AATAAA of a gene is changed to AAGAAA. The next AATAAA stands 700 bases further on.

1. Predict the new message, with its approximate length.
2. Which part of the protein changes?
3. Which control do you need before you blame the signal?
:::

::: exercise exr:g2-06-time-course {level=2 kind=data}
A splicing extract gets 100 molecules of precursor with one intron. Made-up counts:

| Minutes | Precursor | Exon 1, free | Joined exons |
| --- | --- | --- | --- |
| 0 | 100 | 0 | 0 |
| 15 | 80 | 15 | 5 |
| 30 | 55 | 20 | 25 |
| 60 | 30 | 10 | 60 |

1. How many lariats with exon 2 still attached are there at 30 minutes, and how many free introns?
2. Check that no exon 1 is lost.
3. Which step was slower between 30 and 60 minutes, the first or the second? Count how often each took place.
:::

::: exercise exr:g2-06-skip-frame {level=2 kind=computation}
The middle exons of a gene have 90, 76, 113 and 87 bases, all coding.

1. Which of them can be left out one at a time with the frame kept behind it?
2. Find two neighbours that can be left out together.
3. A short strand of nucleic acid covers a border, and the exon next to it is skipped. Somebody says that this always ruins the protein. Judge this.
:::

::: exercise exr:g2-06-rescue-table {level=2 kind=data}
A changed intron is tested with normal U1 and with a U1 that has the matching change. Made-up numbers, in percent of the RNA that is spliced:

| Letter of the intron that is changed | Normal U1 | Matching U1 |
| --- | --- | --- |
| none | 90 | |
| fifth | 10 | 70 |
| first | 0 | 0 |

1. What does the line for the fifth letter show?
2. What does the line for the first letter show, and what does it not show?
3. Which control is missing in the empty box, and why would you want it?
:::

::: exercise exr:g2-06-copy-or-splice-first {level=2 kind=estimation}
Polymerase moves at about 3,800 bases a minute, and an intron is gone about 5 minutes after its end is made.

1. How long does it take to copy beta-globin?
2. Is intron 1 gone before the end of the gene is copied?
3. Answer the same for the first intron of dystrophin, whose gene takes 16 hours.
:::

::: exercise exr:g2-06-probe {level=2 kind=derivation}
You want a short single strand of DNA, 20 letters long, that pairs in full with the finished message of beta-globin and not with its gene. Exon 1 ends with 5'-CCCTGGGCAG-3', and exon 2 begins with 5'-GCTGCTGGTG-3'.

1. Write the strand from its 5' end to its 3' end.
2. Why does it pair badly with the gene?
3. Would it pair with the precursor from which only intron 2 has been removed?
:::

::: exercise exr:g2-06-count-forms {level=2 kind=derivation}
A gene has $n$ exons that can each be in or out, with free choice.

1. Show that there can be $2^n$ messages.
2. How many such exons would a gene need to pass the 38,016 of Dscam1?
3. Dscam1 takes one exon from each of four groups. How many exons does it need for this?
:::

::: exercise exr:g2-06-judge-headline {level=2 kind=context}
"95 percent of our genes make several proteins, so the number of human proteins is many times the number of genes." The writer cites a study that counted RNA in tissues.

1. Which part of the sentence does the study support?
2. What would you have to measure for the rest?
3. Rewrite the sentence so that it says what is known.
:::

::: exercise exr:g2-06-chance-borders {level=3 kind=derivation}
How good is a match to U1 as a sign of a border?

1. In a random sequence with equal shares of the four letters, what is the chance that nine letters agree with CAGGTAAGT in at least seven places?
2. How many such places do you expect in 1,600? In beta-globin there are two: place 143, the start of intron 1, and place 378, in exon 2, with CAAGAAAGT. Compare.
3. How many do you expect in one strand of the human genome, with about 3.1 thousand million bases? What does this say about the machine?
:::

::: exercise exr:g2-06-all-gt {level=3 kind=data}
Use the file `gene.fa` of the data set `beta-globin` and a spreadsheet or a short program.

1. Find each GT between places 1 and 1608, and give it a score from 0 to 9 for its likeness to CAGGTAAGT (three letters before the GT, and six from the G on).
2. List all with a score of 6 or more. Where do they lie?
3. If you took the best two, would you find the two introns? Think of one more test with the sequence that throws out false borders.
:::

::: exercise exr:g2-06-which-intron-first {level=3 kind=context}
Is intron 1 of beta-globin always removed before intron 2?

1. Which four RNAs can exist between the full copy and the finished message, these two included? Give their lengths without tails.
2. Plan an experiment that finds out which of the two in the middle exists in cells. Say what you measure, and name two controls.
3. Which result would show that there is no fixed order?
:::
