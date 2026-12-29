---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-11-whose-nucleus {level=1 kind=context}
In a transfer the donors have one nucleolus in each nucleus and two sets of chromosomes. The eggs come from frogs with two nucleoli in each nucleus. An egg nucleus has one set of chromosomes and one nucleolus. Three tadpoles have hatched. Say for each whose nucleus made it.

1. One nucleolus, two sets.
2. One nucleolus, one set.
3. Two nucleoli, two sets.
:::

::: exercise exr:g2-11-longer-words {level=1 kind=computation}
Use the count of @ex:g2-11-how-many-sites, with $6.2 \times 10^9$ places to begin.

1. How often do you expect one given word of 6, of 8 and of 12 letters?
2. From which length on do you expect a given word less than once?
:::

::: exercise exr:g2-11-three-rows {level=1 kind=data}
Three genes have lost their names. The numbers are transcripts per million from GTEx [@gtex2020].

| Gene | Blood | Liver | Muscle | Skin |
| --- | --- | --- | --- | --- |
| P | 3.4 | 1.3 | 25,786 | 5.9 |
| Q | 557 | 535 | 1,028 | 2,571 |
| R | 2.5 | 25,201 | 0.2 | 0.8 |

1. Which one is a housekeeping gene?
2. In which tissue would you look for the protein of P, and of R?
3. Q has nearly five times as many messages in a million in skin as in liver. Does a skin cell hold five times as many copies as a liver cell?
:::

::: exercise exr:g2-11-what-broke {level=1 kind=context}
Four families of mice each have one change of the DNA. Name the part that is most likely changed: a promoter, an enhancer, a gene for a transcription factor, or the coding part of a gene.

1. One protein is missing in all tissues, and its gene gives no message anywhere.
2. The same protein is missing in the legs only. Its message is normal elsewhere.
3. Many proteins of red cells are low at the same time. Their genes lie on ten chromosomes.
4. The message is there in the normal amount, but the protein ends too early.
:::

::: exercise exr:g2-11-stretched-and-packed {level=1 kind=estimation}
A nucleosome with the thread to the next one takes up about 200 base pairs. The far region of the globin genes lies 53,684 base pairs in front of *HBB*.

1. How many nucleosomes lie between them?
2. A nucleosome is about \qty{11}{nm} wide. How long is the row if the spools lie side by side in one line? Compare it with the \qty{18}{µm} of the bare thread.
:::

::: exercise exr:g2-11-enough-eggs {level=2 kind=computation}
Take the yields of @ev:g2-11-gut-nuclei: 10 of 726 with gut nuclei, 36 percent with nuclei of early embryos.

1. How many tadpoles would 726 nuclei of early embryos have given?
2. You repeat the work with gut nuclei. How many eggs do you need to see at least one tadpole with a chance of 95 percent?
3. A visitor tries 50 eggs with gut nuclei, sees no tadpole and says that Gurdon was wrong. What is the chance of this result if Gurdon was right?
:::

::: exercise exr:g2-11-find-the-boxes {level=2 kind=data}
This is a piece of the coding strand in front of the human gene *HBB* [@ensembl2026]:

5'-GGAGCCACACCCTAGGGTTGGCCAATCT-3'

1. Find the site CCACACCCT of KLF1 and the box CCAAT.
2. Write the partner strand of the KLF1 site from its own 5' end.
3. A zinc finger takes three letters. How many fingers does the site need, and how many has KLF1?
4. How often do you expect this site by chance in the genome? What does this mean for a search for the genes of KLF1 by computer?
:::

::: exercise exr:g2-11-lost-g {level=2 kind=data}
Use the table of contacts in @sec:proteins-that-read-the-grooves and the strand 5'-GCGTGGGCG-3'.

1. In a changed site the letter G at place 5 has become A. Which finger and which side chain lose a partner?
2. In another site C at place 8 has become T. No side chain in the table holds this C. Why can the factor still feel the change?
3. How many hydrogen bonds to bases does the table give, if arginine makes two and histidine one?
:::

::: exercise exr:g2-11-blood-in-the-sample {level=2 kind=data}
Red cells bring both *HBB* and *HBA2*, the gene of an alpha chain, into each sample.

| Gene | Blood | Liver | Muscle | Kidney cortex |
| --- | --- | --- | --- | --- |
| *HBB* | 267,405 | 367 | 82.9 | 513 |
| *HBA2* | 80,864 | 131 | 27.4 | 197 |

1. For each tissue, calculate from each gene the share of messages that came from blood.
2. Do the two genes agree? What would you think if *HBB* gave 0.1 percent and *HBA2* gave 5 percent?
3. *PTPRC* is a gene of white blood cells. Would you expect it in the liver sample too?
:::

::: exercise exr:g2-11-five-constructs {level=2 kind=data}
A laboratory builds a test gene with its own promoter and three pieces of DNA, K, L and M. (Made-up numbers.)

| Construct | Message in liver cells | Message in skin cells |
| --- | --- | --- |
| promoter and gene | 1 | 1 |
| K in front | 40 | 1 |
| K behind the gene, turned round | 35 | 1 |
| L in front, promoter taken out | 0 | 0 |
| K and M in front | 3 | 1 |
| K in front, promoter taken out | 0 | 0 |

1. What is K? Which three rows show it?
2. What does M do?
3. What can you say about L, and which construct is missing?
4. Why does K work in liver cells only? Name a test.
:::

::: exercise exr:g2-11-label-the-cells {level=2 kind=estimation}
Suppose that each transcription factor in a cell is either there or not there.

1. How many different sets can you make with 3 factors? With $n$ factors?
2. Let a body have 400 kinds of cells. How many factors would be enough to give each kind its own set?
3. We have 1,639 factors. Why does a body use more than your answer?
:::

::: exercise exr:g2-11-albumin-pages {level=2 kind=data}
In the albumin region of @fig:g2-11-open-chromatin, 40,000 base pairs, HepG2 cells have 16 open places and K562 cells have 3, each 150 base pairs long. The mean signal is 1.90 in HepG2 and 0.60 in K562.

1. Which share of the region is open in each line?
2. By which factor do the open places differ, and by which factor the mean signal?
3. For the globin region the factor of the mean signal was 32. Give a possible reason why it is smaller here.
:::

::: exercise exr:g2-11-gene-for-toes {level=2 kind=context}
A newspaper writes: "Scientists find the gene for extra toes in cats. It is called *Lmbr1*."

1. What is right about this, and what is wrong?
2. Somebody deletes the whole protein-coding part of *Lmbr1* in a mouse, but leaves the intron with the switch. What do you predict for the legs, and why?
3. Write a better headline of at most 12 words.
:::

::: exercise exr:g2-11-doubt-in-numbers {level=3 kind=derivation}
Let a share $f$ of the donor cells be stray cells, and let $e$ be the yield of a stray nucleus. True nuclei fail always.

1. Show that the yield you see is $y = f\,e$, and find $f$ for the gut nuclei of 1962 with $e = 0.36$. Which value of $f$ do you need if every stray nucleus succeeds?
2. In 1975 less than one cell in 1,000 had no keratin, and six of 129 nuclei gave tadpoles. Show that the chance of six or more stray cells among 129 is at most $\binom{129}{6} f^6$.
3. Put in $f = 0.001$. What is left of the doubt?
4. The mice from B and T cells need no such sum. Why?
:::

::: exercise exr:g2-11-plan-the-switch-test {level=3 kind=context}
A piece of 600 base pairs lies 80,000 base pairs away from gene G and is open in nerve cells only. A friend says: "It is the nerve enhancer of G." Plan the tests on one page. Say what you add, what you take away, in which cells or animals, and with which controls. Then write a table with what you expect if your friend is right, if the piece serves another gene, and if the piece is open but does nothing.
:::

::: exercise exr:g2-11-random-genome {level=3 kind=computation}
Make a random "genome" of 1,000 letters, by computer or with a coin thrown twice for each letter.

1. Count the word CACCC on this strand, and its partner GGGTG. What does the calculation say?
2. Now ask for two sites that are close: CACCC on either strand and CCAAT on either strand, with their first letters less than 50 letters apart. How often do you find such a pair in ten random genomes of 1,000 letters?
3. Say in two sentences what the pair teaches about the address of a gene.
:::
