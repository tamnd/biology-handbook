---
title: Count the helpers
---

So far you have met three helpers in three enzymes. Is that typical? This section counts.

## A table with 4,616 rows

UniProt is a public library of proteins. People and programs write into it what is known about each one. An enzyme with a known reaction has an EC number. The first digit names the kind of reaction, from 1 for the transfer of electrons to 7 for transport through a membrane. There is also a field called cofactor.

The data set `human-cofactors` holds the rows of all human proteins that have an EC number and have been checked by a person: 4,616 of them, in the release of November 2026 [@uniprothumancofactors2026]. Each row has the name of the gene, the EC number and the cofactors.

The table below is a small sample, every 200th row of the file. It is short enough to work with a pencil.

| Row | Gene | EC | Cofactor in the table |
| --- | --- | --- | --- |
| 200 | BTAF1 | 3.6.4 | |
| 400 | ENTPD3 | 3.6.1.5 | Ca, Mg |
| 600 | F2 | 3.4.21.5 | |
| 800 | PGA3 | 3.4.23.1 | |
| 1000 | NDUFV2 | 7.1.1.2 | iron with sulfur |
| 1200 | WEE1 | 2.7.10.2 | Mg |
| 1400 | STT3A | 2.4.99.18 | Mg, Mn |
| 1600 | ARSF | 3.1.6.1 | Ca |
| 1800 | CYP27A1 | 1.14.15.15 | haem |
| 2000 | PRKG1 | 2.7.11.12 | |
| 2200 | GFOD2 | 1 | |
| 2400 | PLA2G4F | 3.1.1.4 | Ca |
| 2600 | USP53 | 3.4.19.12 | |
| 2800 | SPPL2C | 3.4.23 | |
| 3000 | CYB561A3 | 7.2.1.3 | haem |
| 3200 | NEU4 | 3.2.1.18 | |
| 3400 | RNF185 | 2.3.2.27 | |
| 3600 | SIRAL1 | 3.2.2.5 | |
| 3800 | RAB17 | 3.6.5.2 | Mg |
| 4000 | SSU72 | 3.1.3.16 | |
| 4200 | SMARCAL1 | 3.6.4 and 5.6.2 | |
| 4400 | ADAMTS5 | 3.4.24 | Zn |
| 4600 | AK5 | 2.7.4.3 and 2.7.4.6 | |

::: lab lab:m1-13-count-the-helpers (How many human enzymes have a helper?) {kind=data data=human-cofactors minutes=45}
*Question.* What share of the human enzymes has a cofactor in the table, and which cofactor is the most common?

*Your prediction.* Look at your third answer from the start of the chapter. Write down also which metal you expect at the top.

*Steps.*

1. Use the small table. Count the rows, and the rows with a cofactor. Work out the share.
2. How far may a sample of 23 be from the truth? For a share $p$ the usual error is $\sqrt{p(1-p)/n}$. With $p$ near 0.4 and $n = 23$ it is about 0.10. Write your share with this error.
3. Now take the whole file. Count the rows with an empty cofactor field in a spreadsheet, or with a few lines of a program, and work out the share again.
4. Count how often each cofactor comes. One row can hold several, separated by semicolons.
5. Sort the rows by the first digit of the EC number and find the share in each class.
6. Look up the genes ADH1B, MDH2, CA2, CAT and PDHA1 and compare the rows with this chapter.

*From counts to an answer.* The sample gives 10 of 23, or 0.43. The whole file gives 1,676 of 4,616, or 0.36. The two agree within the error of the sample.

*What could be wrong.* An empty field says that nobody has written a cofactor there. It does not say that there is none. And the table names Mg and Mn side by side when both work in the test tube, whichever of them does the work in the cell.
:::

## What the counts say

@fig:m1-13-cofactor-counts shows the result for the whole file. Magnesium stands at the top, with 734 enzymes. Many of these handle ATP, which carries a magnesium ion on its phosphates. Zinc comes second with 333. The coenzymes come far behind the metals: 102 enzymes have a flavin, 52 have pyridoxal phosphate, and 13 have thiamine diphosphate.

::: figure fig:m1-13-cofactor-counts {fig=m1-13-cofactor-counts width=1 alt="Horizontal bars for the number of human enzymes with each cofactor. Magnesium 734, zinc 333, manganese 279, calcium 158, flavin 102, haem 91, iron two plus 82, pyridoxal phosphate 52, thiamine diphosphate 13, biotin 5. Metals are dark, organic molecules pale, and haem, an organic ring with a metal, is half and half."}
Human enzymes that have a given cofactor in UniProt, of 4,616 with an EC number. Metal ions dark, organic molecules pale, haem in both colours. One enzyme can stand in several bars [@uniprothumancofactors2026].
:::

A count is not a rank. Thirteen enzymes with thiamine diphosphate are few, and no person lives without them. A car has many bolts and one steering wheel.

The classes differ as well. Among the enzymes that move electrons (EC 1), 59 percent have a cofactor in the table. Among those that cut with water (EC 3), it is 38 percent, and among those that move groups (EC 2), 25 percent. Electrons are the thing that side chains handle worst (@sec:what-side-chains-lack).

## The helper that the table leaves out

Did you do step 6? Alcohol dehydrogenase, ADH1B, has zinc in its row. Malate dehydrogenase, MDH2, has nothing at all. Both work with $\mathrm{NAD^+}$ at every round. Has the table forgotten it?

No. The people of UniProt write $\mathrm{NAD^+}$ into the *reaction*, as a substrate that comes in and goes out changed. They keep the word cofactor for what stays in place. Neither view is wrong. If you counted every enzyme that uses $\mathrm{NAD^+}$, the share for EC 1 would be higher.

So take three questions to any count in biology. What counts as one? Who filled in the table, and from what? What does an empty field mean? The review that you met in @sec:a-zinc-in-the-enzyme says that almost half of all enzymes need a metal [@waldron2009]. In our file 1,507 of 4,616 rows name one, or 33 percent. The two numbers do not agree, and they need not. The review speaks of enzymes in all living things, and the file only of human ones for which somebody wrote the metal down.

::: check chk:m1-13-empty-field
A program finds that 64 percent of the human enzymes "work without a cofactor". What should the sentence say?
:::

::: check chk:m1-13-larger-sample
How large must a sample be if the usual error is to be 0.05 in place of 0.10?
:::
