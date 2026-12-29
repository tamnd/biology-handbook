---
title: Beta-globin in the record
---

Your red blood cells are full of haemoglobin. Half of its protein chains are beta chains, and their gene lies on your chromosome 11. The gene is small. Its message would fill about ten lines of this page, and anybody may read it. Take a pencil. In this section you do by eye what the spliceosome does by touch.

## What the record says

The public record Ensembl keeps the sequence of the human genome and, on top of it, the borders of the known genes [@ensembl2026]. Our data set `beta-globin` holds a copy of this one gene, *HBB*. Place 1 is the first base of the message.

| Part | Places | Length | First letters | Last letters |
| --- | --- | --- | --- | --- |
| exon 1 | 1 to 142 | 142 | ACATTT | GGGCAG |
| intron 1 | 143 to 272 | 130 | **GT**TGGT | CCTT**AG** |
| exon 2 | 273 to 495 | 223 | GCTGCT | TTCAGG |
| intron 2 | 496 to 1345 | 850 | **GT**GAGT | CCAC**AG** |
| exon 3 | 1346 to 1608 | 263 | CTCCTG | TTGCAA |

@fig:g2-06-beta-globin-map draws the gene to scale. Both introns keep the rule of @prin:g2-06-gt-ag. The three exons add up to $142 + 223 + 263 = 628$ bases, and the introns to 980.

::: figure fig:g2-06-beta-globin-map {fig=g2-06-beta-globin-map width=1 alt="Three rows. The gene: three boxes of 142, 223 and 263 bases with thin lines of 130 and 850 bases between them. The message: the three boxes stand side by side, 628 bases long. The first 50 and the last 134 bases are pale. Below, large letters show the first border: G G C, A G at the end of exon 1, then G T T G G T and C C T T A G of the intron, then G, C T G at the start of exon 2, and under them the amino acids Gly, Arg and Leu."}
The gene and its message to scale. The pale parts of the message are not translated: 50 bases before the start codon and 134 behind the stop codon. Below: the first intron cuts a codon in two, behind AG. The G of exon 2 completes it.
:::

## From the message to the protein

The start codon ATG stands at places 51 to 53. From there on, three letters make one codon. (How codons were read is told in Chapter 7, The genetic code.)

::: example ex:g2-06-frame (Does the reading frame come out?)
*Exon 1 holds 92 coding bases, exon 2 holds 223, and exon 3 holds 129. Do they fit together?*

$92 = 30 \times 3 + 2$. So exon 1 ends inside codon 31, with its first two letters, AG. Exon 2 gives the third letter, G. Now $223 = 1 + 74 \times 3$, so exon 2 goes on with 74 whole codons and ends at a full one. Exon 3 has $129 = 43 \times 3$ bases, the last three of them the stop codon TAA.

The sum is $92 + 223 + 129 = 444 = 148 \times 3$. That is 147 codons for amino acids and one stop. *Check.* The protein in the record UniProt has 147 amino acids with the first methionine, in the same order [@uniprothbb]. The cell cuts off this methionine, and 146 are left. This is the beta chain of Volume M1.
:::

Codon 31 is AGG, arginine. In the gene its second and third letter lie 130 bases apart. The machine does not know about codons, and it need not. If the cut is right to the letter, the codon is whole again.

If the cut is wrong by one letter, all codons behind it are read wrongly. The same happens if a whole exon is left out and its length is no multiple of three. Exon 2 has 223 bases. Leave it out, and the ribosome meets a stop after 83 amino acids.

And if intron 1 stays in? The reading then runs on into the intron. By chance codons 31 and 32 still give the right amino acids. From 33 on they are wrong, and a stop comes after 61. This is why a message must be finished before it is translated.

## How we know where a border is

::: example ex:g2-06-border (Where exactly does intron 1 begin?)
Lay the message under the gene and slide it, until each letter of the message has the same letter above it. *Does this give the borders?*

Not yet. Four cuts give the *same* message. Exon 1 may end at place 140, 141, 142 or 143, if exon 2 begins 131 places behind its end. The reason is that the letters AGG stand at 141 to 143 and again at 271 to 273. In only one of the four does the intron begin with GT and end with AG: the cut behind place 142.

*What do we learn?* The two sequences together cannot choose between the four, but with the rule they can. That the real cut is made there was shown by chemistry, as in @ev:g2-06-two-steps: the G at the start of the intron was found on the branch.
:::

::: lab lab:g2-06-beta-globin (Cut out an intron by hand) {kind=data data=beta-globin minutes=40 alt="The bases 51 to 300 of the human beta-globin gene in five rows of 50 letters, in groups of ten, with the number of the first letter before each row."}
Here are the places 51 to 300 of the coding strand, 5' to 3'. The number is the place of the first letter in the row.

| Place | Sequence |
| --- | --- |
| 51 | `ATGGTGCATC TGACTCCTGA GGAGAAGTCT GCCGTTACTG CCCTGTGGGG` |
| 101 | `CAAGGTGAAC GTGGATGAAG TTGGTGGTGA GGCCCTGGGC AGGTTGGTAT` |
| 151 | `CAAGGTTACA AGACAGGTTT AAGGAGACCA ATAGAAACTG GGCATGTGGA` |
| 201 | `GACAGAGAAG ACTCTTGGGT TTCTGATAGG CACTGACTCT CTCTGCCTAT` |
| 251 | `TGGTCTATTT TCCCACCCTT AGGCTGCTGG TGGTCTACCC TTGGACCCAG` |

1. *Guess first.* How many times do you expect GT in 250 letters drawn by lot? Now count.
2. The site for U1 is CAGGTAAGT. The intron begins with GTTGGT. These six letters stand *twice* in the table. Find both.
3. Compare the nine letters around each of the two (three before, six from the G on) with CAGGTAAGT. Which one fits better?
4. The branch lies at the A of CACTGAC, place 236. Go on from there to the right. Which is the first AG that you meet?
5. Strike out the intron. Write the codons from ATG on, over the join, up to place 300.
6. The first amino acids are Met, Val, His, Leu, Thr. Check your codons with the file `codons.csv` of the data set.

*What could be wrong.* You knew where the branch was. A computer that has only the sequence marks many false borders.
:::

Step 4 of the lab shows a habit of the machine. In many introns the first AG behind the branch is the one that is used.

::: check chk:g2-06-second-intron
Exon 2 of beta-globin ends with TTCAGG, intron 2 begins with GTGAGT and ends with CCACAG, and exon 3 begins with CTCCTG. Which other cut would give the same message? Why is it not the one in the record?
:::

::: check chk:g2-06-insert-lengths
A small exon of 54 bases is left out of a message by mistake. What happens to the protein? And with an exon of 55 bases?
:::
