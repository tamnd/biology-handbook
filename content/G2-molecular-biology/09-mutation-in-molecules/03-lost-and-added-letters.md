---
title: Lost and added letters
---

A person from Calabria, in the south of Italy, had beta-thalassaemia with no beta-globin at all. In 1983 Judy Chang, Angela Alberti and Yuet Wai Kan read one of the person's two beta-globin genes. One letter was missing: the A of GAG in codon 7, the same A that is a T in the gene for haemoglobin S [@chang1983]. The exchange of this A changes one amino acid of the chain. What does its loss do?

Write the coding strand from codon 5 on, and leave out the A. Then read on in threes, as the ribosome does. @fig:g2-09-lost-letters shows what you get.

::: figure fig:g2-09-lost-letters {fig=g2-09-lost-letters width=1 alt="Three rows of eight codons from codon 5 on, each from the 5' side to the 3' side. Normal: ACT CCT GAG GAG AAG TCT GCC GTT, Thr Pro Glu Glu Lys Ser Ala Val, 147 residues. One A lost: ACT CCT GGG AGA AGT CTG CCG TTA, Thr Pro and then in bold Gly Arg Ser Leu Pro Leu, with a stop after 18 residues. GAG lost: ACT CCT GAG AAG TCT GCC GTT ACT, Thr Pro Glu Lys Ser Ala Val Thr, 146 residues."}
One lost letter and three lost letters at the same place. Each row starts at codon 5. The framed A is the one that is lost in the second row. Bold names are amino acids that the normal chain does not have there. The numbers at the right count the first methionine.
:::

## The frame slips

No codon carries a mark at its edges. The ribosome sets its frame at the start codon and then moves three letters at a time. Behind the gap it still moves by three, but each step now begins one letter too late. So all codons after the gap are new ones: GGG AGA AGT, in place of GAG GAG AAG. Six amino acids are right, twelve wrong ones follow, and then the new frame meets a TGA. The chain ends after 18 amino acids.

::: definition def:g2-09-frameshift (Frameshift mutation) {lean="none: a term of genetics, not a mathematical statement"}
A **frameshift mutation** is the loss or the gain of letters in the coding part of a gene when their number is not a multiple of three. All codons behind it are read in another [[reading-frame>|reading frame]].
:::

The stop is no accident of this one case. Chapter 7, The genetic code, showed that random text meets a stop after about 21 codons, because 3 of the 64 codons are stops. In the frames that are not used, nothing has kept stops out. So a shifted chain is nearly always short. The coding part of beta-globin has 4 stops in one of its two other frames and 12 in the other.

::: example ex:g2-09-read-the-name (What does p.Glu7GlyfsTer13 say?)
*Take it apart.* Glu7Gly: the first amino acid that differs is number 7, with glycine in place of glutamate. The letters fs stand for frameshift. Ter13 says that the stop is the 13th codon, counted from the changed one as number 1.

*Find the stop.* The changed codon is number 7, so the stop is codon $7 + 13 - 1 = 19$.

*Find the length.* The codon before the stop is the last one with an amino acid, so the chain has $19 - 1 = 18$ of them. This agrees with the second row of the figure.
:::

## Three letters are another matter

Now take out a whole GAG. The row at the bottom of @fig:g2-09-lost-letters shows the result: one glutamate is missing, and all other codons stay as they were. The chain has 146 amino acids in place of 147. Such a haemoglobin was found in 1968 and named after the city of Leiden [@dejong1968]. So the second prediction has its answer. The loss of one letter wrecks the chain, and the loss of three neighbours may take out one link and leave the rest.

The title of that paper says that glutamate "6 or 7" is missing. Why did the authors not say which one? Codons 7 and 8 are both GAG. Take out the first or the second, and the same letters remain. Nobody can tell from the sequence which one was lost. The rules for names settle it by agreement: such a loss is written at the last place that fits, towards the 3' end [@hgvsdeletion2026]. So it is c.22_24del, p.Glu8del.

A loss of three letters is not always mild. In many people with cystic fibrosis, three lost base pairs take a single phenylalanine out of a protein that sits in the membrane of cells [@riordan1989]. The frame is right and all other amino acids are there. The place matters, as it does for a missense change.

You can now predict other cases:

| Change | Old name | Letters lost | Chain, with Met | Found in people |
| --- | --- | --- | --- | --- |
| c.20del | codon 6 (-A) | 1 | 18, the last 12 wrong | yes [@chang1983] |
| c.25_26del | codon 8 (-AA) | 2 | 21, the last 13 wrong | yes [@orkin1981] |
| c.126_129del | codons 41/42 (-CTTT) | 4 | 59, the last 18 wrong | yes [@kimura1983] |
| c.22_24del | haemoglobin Leiden | 3 | 146, none wrong | yes [@dejong1968] |

A gain of letters follows the same rule. One letter more shifts the frame as two letters fewer do.

## Where letters get lost

Look at the place of the four lost letters. The coding strand reads 5' AGG TTC TTT GAG TCC 3' there. It has a run of T with one C in it, TTCTTT, and this is a kind of place where letters are lost often. One explanation is that a strand slips. When the DNA polymerase copies a run of like letters, the new strand can come loose and pair again one step further on. Then a small loop stays out of the pairing, and the copy is a few letters shorter or longer. Gene Levinson and George Gutman collected the evidence for such slips in 1987 [@levinsongutman1987]. For one certain loss, in one certain ancestor, nobody has seen how it came about.

## The proof lies in the protein

Is a shifted frame more than a drawing on paper? Then there should be proteins with a wrong tail, and the tail should be the one that the shifted letters spell. In most cases such a protein is too short to last. One family had a better case.

::: evidence ev:g2-09-wayne (Eight wrong amino acids at the end of a chain)
*Question.* Can a lost letter explain an alpha chain of haemoglobin with a strange end [@seidakhavan1976]?

*Method.* Seid-Akhavan and co-workers purified the unusual haemoglobin, called Wayne, and read the amino acids at the end of its alpha chain.

*Control.* The normal alpha chain ends in Lys-Tyr-Arg. Another long alpha chain was known, haemoglobin Constant Spring, in which the stop itself is changed and the ribosome runs on for 31 more amino acids [@clegg1971]. It shows some of the letters behind the stop. A shifted frame must fit both chains with one and the same row of letters.

*Result.* In haemoglobin Wayne the last three amino acids are replaced by eight others: Asn-Thr-Val-Lys-Leu-Glu-Pro-Arg. One A fewer in the codon of lysine explains all eight, and the new stop as well.

*Rules out.* Eight exchanges at once, side by side, would be an absurd chance. A changed stop codon would add amino acids and leave the last three as they were.

*Open.* In 1976 the letters were worked out backwards from the proteins. The gene can be read today, and this gives a new test.
:::

@fig:g2-09-wayne makes the test with the record of the alpha-globin gene HBA2 [@ensembl2026]. The upper row is the normal end, with the letters behind the stop in white boxes. Take out one A of AAA, and read again.

::: figure fig:g2-09-wayne {fig=g2-09-wayne width=1 alt="Two rows of codons from the end of the alpha-globin message, written with T for U, from the 5' side to the 3' side. Normal: TCC AAA TAC CGT TAA, Ser Lys Tyr Arg stop, and then GCT GGA GCC TCG GTA in white boxes, which are not translated. One A lost: TCC AAT ACC GTT AAG CTG GAG CCT CGG TAG, Ser Asn Thr Val Lys Leu Glu Pro Arg stop. The two stop codons have a thick frame."}
Haemoglobin Wayne, spelled from the gene record. White boxes are letters behind the normal stop, which no ribosome reads. After the loss of one A they come into the frame. Bold names are the eight new amino acids that were found in the protein.
:::

The lower row spells the eight amino acids of the paper, one after the other, and then a stop.

::: check chk:g2-09-two-shifts
A gene has lost one A in codon 7. Now it gains one letter in codon 10. Describe the chain that it gives.
:::

::: check chk:g2-09-name-kimura
Use the name p.Phe42LeufsTer19 and the method of the example. At which codon is the stop, and how long is the chain?
:::

::: check chk:g2-09-exon-lost
Suppose that a whole exon is left out of the message of some gene. When does the frame behind it stay right? Test it on exon 2 of beta-globin, with 223 bases.
:::
