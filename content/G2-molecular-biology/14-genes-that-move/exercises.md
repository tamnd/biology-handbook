---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:g2-14-which-kernel {level=1 kind=context}
The endosperm has one chromosome 9 with *I*, *Bz*, *Wx* in this order and the centromere on the right, and the others with *C*, *bz*, *wx*. Say what a patch looks like, in colour and in the iodine test, when the arm breaks

1. between *Wx* and the centromere;
2. between *Bz* and *Wx*;
3. between *I* and *Bz*;
4. between *I* and the free end of the arm.
:::

::: exercise exr:g2-14-spot-size {level=1 kind=computation}
All cells of a layer divide at the same pace. One spot has 32 cells, another 512.

1. How many divisions before the end did each begin?
2. A plant gets a second dose of Ac, and its spots begin three divisions later than before. By what factor does the number of cells in a spot change?
:::

::: exercise exr:g2-14-find-duplication {level=1 kind=data}
In a made-up sequence an element stands between two bars. Only its ends are printed.

`5'-GATTCGAACCTGAC | CAGTTGCCA ... TGGCAACTG | CCTGACTTAGGC-3'`

1. Which letters are the target-site duplication?
2. How did the place read before the element came?
3. Show that the two ends of the element are inverted repeats.
:::

::: exercise exr:g2-14-cdna-by-hand {level=1 kind=computation}
A piece of RNA reads 5'-GCAUUCGAAUCC-3'.

1. Write the first strand of DNA that a reverse transcriptase makes on it, from 5' to 3'.
2. Write the second strand, from 5' to 3'.
3. Which end of the RNA does the enzyme copy first?
:::

::: exercise exr:g2-14-counts-of-1953 {level=2 kind=data}
In one plant Ds sits in the colour gene *A1*. Close beside it lies a gene for full kernels, whose recessive form makes them shrunken. The partner chromosome has a silent *a1* that never recovers, and the shrunken form. The plant has one Ac on another chromosome. McClintock crossed it with plants without Ac that had the silent *a1* on both chromosomes, with the full form on one and the shrunken form on the other. The kernels were 225 spotted and full, 438 pale and full, and 212 pale and shrunken [@mcclintock1953]. (Thirteen kernels with full colour are left out here.)

1. Explain why the ratio $1:2:1$ is expected. Take it that crossing over between the two genes does not occur.
2. Compute the expected numbers and chi-squared. With two degrees of freedom, values above 5.99 come by chance in 5 percent of cases. What do you say?
3. What would the ratio be if Ac lay on the same chromosome as Ds, close to it?
:::

::: exercise exr:g2-14-reading-frame {level=2 kind=context}
An element with a duplication of eight letters leaves a gene three times, in three cells. The coding part of the gene has afterwards 8, 7 and 6 letters more than before the landing.

1. In which cell may the protein work again? Why "may"?
2. Take the sequence 5'-CCG CAG CTC ATG GAG ATG GTG GAG-3' of the *Wx* gene. Insert the full repeat, so that CATGGAGA stands twice in a row, and read on in groups of three. Which amino acids or stop words do you get? Use the table of the genetic code.
3. Why does an element in an intron often leave no trace in the protein?
:::

::: exercise exr:g2-14-three-tubes {level=2 kind=data}
A student gets three samples from a virus. Nobody knows whether its genes are DNA or RNA. The table shows counts of a radioactive label in long DNA after 30 minutes. The numbers are made up.

| Tube | Counts in a minute |
| --- | --- |
| Opened virus, four building blocks of DNA | 8,200 |
| The same, ribonuclease first | 7,900 |
| The same, deoxyribonuclease first, then this enzyme removed | 310 |
| No virus | 290 |

1. What is the background? Subtract it.
2. Which template does the enzyme use?
3. A classmate says: "DNA is made by virus particles, so this is a retrovirus." Answer.
:::

::: exercise exr:g2-14-intron-logic {level=2 kind=context}
You mark an element with an intron and look at ten new copies. All numbers are made up.

1. All ten have lost the intron. What do you conclude?
2. Six have lost it and four still have it. Give two explanations.
3. In all ten the intron is gone, and three letters of the exon beside it as well. What troubles you?
:::

::: exercise exr:g2-14-one-in-seventeen {level=2 kind=computation}
In 437 births 26 new insertions were found [@feusier2019].

1. How many do you expect in 2,000 births?
2. Take it that insertions fall on births at random, with the same mean for each. What is the chance that a child has none?
3. Take it that 1.2 percent of the genome codes for protein. If the elements landed anywhere with equal chance, in how many births would one land in a coding part? Why is the true number not known from such data?
:::

::: exercise exr:g2-14-age-of-copies {level=2 kind=computation}
Use $2.2 \times 10^{-9}$ changes for each letter in a year.

1. The copies of an Alu family differ from their original at 6.6 percent of the letters. How old is the family?
2. Two copies of one family are compared with each other and differ at 6.6 percent. How old are they? Why is it not the same answer?
3. Another family differs at 35 percent. Why would you not trust a clock reading for it?
:::

::: exercise exr:g2-14-copy-growth {level=2 kind=derivation}
A genome has $n_0$ copies of an element. In each generation a copy makes a new one with the chance $u$, and is lost with the chance $v$. Both are small.

1. Show that after $t$ generations the mean number is $n_t = n_0(1+u-v)^t$.
2. What happens if $u = v$? What if $u$ is a little smaller than $v$?
3. Take $u = 10^{-4}$, $v = 0$ and $n_0 = 10$. After how many generations are there 20 copies on average?
4. Name one thing that this formula leaves out.
:::

::: exercise exr:g2-14-letter-to-a-doubter {level=3 kind=context}
It is 1951. You sat in McClintock's talk, and a friend who works with bacteria writes to you: "Is a spotted kernel not a case of a gene that mutates often? Why this story of moving pieces?" Answer in a letter of 300 words. Use only what was known then. Give two observations that a gene which mutates often does not explain, and name one point where your friend is right to doubt.
:::

::: exercise exr:g2-14-design-a-test {level=3 kind=context}
In a fly an element with unknown habits has been found. It has a gene that nobody has read yet. Plan on paper a test of whether it moves as DNA or through RNA. Write down the two predictions, the control, the number of new copies you would look at, and a result that would leave the question open. No experiment is carried out.
:::

::: exercise exr:g2-14-your-own-chart {level=3 kind=data}
Choose five species for which a paper gives the size of the genome and the share of mobile elements. Draw the million base pairs from mobile elements against the size of the genome. Does the rest of the genome grow in the same way? Note for each number how it was counted, and say where a comparison is not fair.
:::
