---
title: One gene from end to end
---

Prick your finger, and a drop of blood stands on it. It is red, and the red is one protein in the millions of cells of the drop. You know this protein from Volume M1: haemoglobin, two alpha chains and two beta chains, each with an iron atom that holds oxygen. In this volume you have met the gene of the beta chain again and again. Now walk along it once from end to end, and look at each step for what this volume taught you about it.

The gene is called *HBB*. It lies on chromosome 11 and is 1,608 bases long [@ensembl2026]. We count its places from the first base of its message. @fig:g2-15-end-to-end shows the walk in six steps.

::: mechanism mech:g2-15-end-to-end (From the gene to the red cell, and on to the next cell)
1. **The gene waits.** Each of your cells with a nucleus has two copies of it. In a liver cell it lies in packed DNA. In a young red cell in the bone marrow, proteins sit on switches far away and near by, and it is open.
2. **A polymerase copies it.** The box CATAAAA stands 32 to 26 bases before the start. There the first proteins gather. RNA polymerase II writes an RNA whose letters follow the coding strand.
3. **The RNA is trimmed.** A cap goes on the front. Two introns, of 130 and 850 bases, are cut out. Near the end stands AAUAAA, and there the RNA is cut and gets its tail. The message has 628 letters, without the tail.
4. **A ribosome reads it.** It starts at AUG, places 51 to 53. It reads 147 codons and stops at UAA.
5. **The chain folds and finds partners.** The first methionine is cut off, and 146 residues are left. Each chain folds round a haem. Two beta chains and two alpha chains make one haemoglobin.
6. **The gene is handed on.** When a cell divides, its DNA is copied, and each daughter cell gets the gene. In egg and sperm it goes to a child, now and then with a changed letter.

::: figure fig:g2-15-end-to-end {fig=g2-15-end-to-end width=1 alt="Six panels in two rows. 1, gene: a double strand of DNA with three filled boxes and two gaps, and a small box marked CATAAAA before them. 2, copy: a plum-coloured polymerase on the DNA with a strand of RNA leaving it. 3, trim: three boxes of RNA joined, with a cap in front, a tail behind, and two loops thrown out. 4, read: a ribosome on the message with a growing chain. 5, fold: four rounded chains, two of them shaded for beta, each with a small haem. 6, hand on: a DNA double strand that parts into two, each with a new strand."}
:::
:::

Each line of this list was once a question that nobody could answer, and each was settled with an experiment. Try to name it. If a line stays empty, you know which chapter to open again.

| Step | The question | The chapter |
| --- | --- | --- |
| 1 | What is the gene made of, and what form does it have? | 1 and 2 |
| 1 | Why is it on in one kind of cell and off in another? | 10, 11 and 12 |
| 2 | Which strand is read, and where does the copying begin? | 5 |
| 3 | Where are the letters that are in the gene and not in the message? | 6 |
| 4 | Which three letters mean which amino acid, and who reads them? | 7 and 8 |
| 5 | What does the gene fix in the protein? | 4 |
| 6 | How is DNA copied, and what happens when a letter changes? | 3 and 9 |
| all | How can a gene be cut out, read, or move by itself? | 13 and 14 |

::: example ex:g2-15-add-up-the-gene (Do the numbers fit?)
Take the numbers of the walk and test them.

*The message.* The gene has 1,608 bases. Without the introns there are $1608 - 130 - 850 = 628$, the length of the message.

*The coding part.* 147 codons and a stop are 148 words, so $148 \times 3 = 444$ letters.

*The rest.* So $628 - 444 = 184$ letters of the message are not translated. The coding part starts at place 51, which leaves 50 in front. The end must have $184 - 50 = 134$.

*The share.* Of the 1,608 bases of the gene, $444/1608 = 0.28$ stand for amino acids or the stop.
:::

## The same gene in other animals

Now do with this gene what Woese did with ribosomal RNA. Lay it beside its relatives. @fig:g2-15-aligned-stretch showed how that looks for RNA. For the protein we counted: at how many of the 147 places does the chain of another animal have another amino acid than yours?

| Animal | Entry in UniProt | Places that differ from the human chain |
| --- | --- | --- |
| chimpanzee | P68873 | 0 |
| gorilla | P02024 | 1 |
| rabbit | P02057 | 14 |
| mouse | P02088 | 29 |
| short-beaked echidna, *Tachyglossus aculeatus* | P02110 | 31 |
| chicken | P02112 | 45 |
| frog, *Xenopus laevis* | P02132 | 80, one of them a gap |

The frog that makes rabbit globin so willingly has a globin of its own that differs from yours at more than half of its places. Both work. Both hold oxygen, and both let it go.

::: evidence ev:g2-15-globins (Where may a globin change?)
*Question.* Are the changes between the beta-globins of different animals spread evenly along the chain?

*Method.* The chains of the eight animals were laid side by side and compared place by place. Data set `globin-relatives`, from UniProt [@uniprot2025].

*Observation.* Nobody can let the animals evolve once more, so there is no control in the strict sense. A count of what chance would do takes its place. If the changes of each animal fell on random places, about 26 of the 147 would escape them all. @exr:g2-15-places-left works this out.

*Result.* At 52 places all eight have the same residue, twice as many as such a game of chance leaves. Among them are the histidines 64 and 93, which stand on the two sides of the haem.

*Rules out.* That each place of the chain changes as easily as any other.

*Open.* How much of the excess comes from shared history, for relatives also share changes. Eight animals are a small sample, and with more species some of the 52 would drop out.
:::

A mutation can fall on any of these places. A child whose beta chain loses the histidine beside the iron has a haemoglobin that works badly. Over long times, [[natural-selection>|natural selection]] removes most such changes from a population. So the unchanged places tell where the work is done, and nobody had to try it out.

The order in the table is the order of kinship that bones, eggs and fur had already told: apes, other mammals that bear live young, a mammal that lays eggs, a bird, a frog. But do not read it as a clock.

::: pitfall pit:g2-15-not-a-clock (Fourteen and twenty-nine)
Rabbit and mouse are equally close relatives of ours, for the two belong together on one branch [@murphy2001b]. Still, the rabbit chain differs from yours at 14 places and the mouse chain at 29. The line of the mouse has changed faster in this protein. The number of changes tells about time and about speed, and one number cannot tell the two apart. Volume E3 shows what one can do.
:::

There is one more relative, and it is in you. About 7,400 bases before *HBB* on chromosome 11 lies the gene *HBD*. Its protein, delta-globin, differs from beta-globin at only 10 of the 147 places. The two genes come from one gene that was doubled, and the copies have gone their own ways since. New genes often begin like this ([[gene-duplication>]]). Volume E6 follows them.

So one gene can answer two kinds of question. Read it along its length, and it tells you how a cell makes a protein. Read it across species, and it tells you what has happened to it on the way. In fifteen chapters the second reading could not come first. You had to know the letters before you could see that somebody has changed one.

::: check chk:g2-15-which-step
Three changes in *HBB*: (a) the box CATAAAA is damaged; (b) the first letter of intron 2 is changed; (c) codon 40 becomes UAG. At which step of @mech:g2-15-end-to-end does each act, and what does the cell lack?
:::

::: check chk:g2-15-delta
Delta-globin and beta-globin of people differ at 10 places, human and rabbit beta-globin at 14. Which split is probably older? Say what could make this conclusion wrong.
:::
