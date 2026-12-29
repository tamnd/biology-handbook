---
title: One strand is the template
---

SP8 is a phage of the soil bacterium *Bacillus subtilis*, and its DNA has a gift for the experimenter. One of its strands is denser than the other, because it has more T and C and fewer A and G. Warm the DNA until the strands part, spin it in caesium chloride, and you get two bands: a tube of heavy strands and a tube of light ones.

In 1963 Julius Marmur and C. M. Greenspan took the RNA that infected cells make, and gave it a choice between the two [@marmur1963].

## A choice between two strands

Three answers were possible. If both strands are copied, the RNA should pair with both. If the cell takes one or the other by chance, the same follows. If only one is copied, the RNA pairs with one and leaves the other.

::: evidence ev:g2-05-one-strand (Are both strands copied?)
*Question.* Does the RNA of phage SP8 come from both strands of its DNA?

*Method.* The authors parted the strands of SP8 by their density. They mixed each with the RNA that infected cells had made, and asked whether RNA and DNA joined.

*Control.* Was the light strand perhaps unable to pair at all? It was not. With an RNA that had been made on the light strand in a test tube, it joined well.

*Result.* The RNA paired only with the heavy strand [@marmur1963].

*Rules out.* That both strands of this phage are copied, by turns or together.

*Open.* This is one phage. In other DNA the strand may change from gene to gene.
:::

It does change. In the genome of *E. coli* some genes run to the right along one strand, and others to the left along the other [@blattner1997]. So no strand of a chromosome is "the" copied strand. For each *gene* one strand is copied.

::: definition def:g2-05-template (Template strand and coding strand) {lean="none: two terms of molecular biology"}
The **template strand** of a gene is the strand of DNA along which the RNA is built. The other one is the **coding strand**. It has the same sequence as the RNA, with T in the place of U.
:::

The name *coding strand* misleads at first. The enzyme does not copy it. But its letters are those of the message, and so books and data banks print the coding strand from its 5' end at the left. This book does the same.

## Letter by letter

@fig:g2-05-two-strands shows the start of a real gene. The gene *lpp* of *E. coli* gives a small protein of the outer membrane, and its message is one of the most common in the cell.

::: figure fig:g2-05-two-strands {fig=g2-05-two-strands width=1 alt="Three rows of lettered boxes. The top row is the coding strand from 5' at the left to 3' at the right: AACGCTACATGGAGATTAAC. The bottom row is the template strand from 3' to 5': TTGCGATGTACCTCTAATTG. On the template lies the RNA from 5' to 3': GCUACAUGGAG, eleven letters. A loose letter A stands at the right end of the RNA with an arrow to its place over a T of the template."}
The first letters of the message of *lpp* on the template strand. The RNA has the letters of the coding strand, with U for T. The next unit, an A, comes in at the 3' end. In the cell only the last eight or nine letters of the RNA pair with the DNA. The drawing shows eleven to make the rule plain.
:::

The template runs from 3' to 5' in the drawing, against the RNA. The two strands of any double helix run in opposite directions (Chapter 2, The double helix), and a helix of one strand of DNA and one of RNA is no exception.

::: example ex:g2-05-write-the-rna (From DNA to RNA in two ways)
A coding strand reads 5'-GCTACATGGAG-3'. What is the RNA?

*The short way.* Copy the coding strand and write U for T: 5'-GCUACAUGGAG-3'.

*The way of the enzyme.* Write the template under it: 3'-CGATGTACCTC-5'. Now pair each letter, A with U, T with A, G with C and C with G. You get 5'-GCUACAUGGAG-3' again.

*A trap.* If somebody gives you the template from its 5' end, 5'-CTCCATGTAGC-3', turn it round first.
:::

## The step that joins one unit

The enzyme that does this is RNA polymerase. Samuel Weiss found it in the liver of rats in 1959, and Audrey Stevens and others found it in bacteria soon after [@burgess2021].

::: definition def:g2-05-rna-polymerase (RNA polymerase) {lean="none: a term of biochemistry"}
An **RNA polymerase** is an enzyme that builds RNA along a template strand of DNA, one unit at a time.
:::

The chemistry is that of Chapter 3, Copying DNA, with small changes. A unit comes as a triphosphate: ATP, UTP, GTP or CTP. If it pairs with the letter of the template in the active site, the free OH group at the 3' end of the RNA attacks the first phosphate of the unit. Two phosphates leave together, and the RNA is one unit longer.

Three things are different from DNA polymerase.

- The units have the sugar ribose, and U stands in the place of T.
- RNA polymerase needs no primer. It can join the first two units by itself. This is why a cell can begin a strand of DNA with a short piece of RNA.
- The new strand does not stay on the template. It peels off behind the enzyme, and the two strands of DNA close again. So the gene is whole after each round, and the next polymerase can follow at once.

## Which end comes first?

Look at the two ends of a finished RNA. The first unit had no strand to join, so it keeps all three of its phosphates. The last unit has a free OH group at its 3' end.

Alkali cuts RNA into single units, and these two ends give two products that no other place gives. In 1965 Hans Bremer and co-workers used this on chains that grew in a test tube, and found that they grow from 5' to 3' [@bremer1965]. Umadas Maitra and Jerard Hurwitz used a label that sits only in the outer phosphate of the unit. It stayed in the RNA, one for each chain, at the 5' end [@maitra1965]. That is what you expect if a chain begins with a whole triphosphate. In most chains the first unit was an A or a G.

## A copy with faults

RNA polymerase makes mistakes. Charles Traverse and Howard Ochman used a method that catches such faults in all the RNA of a cell. For *E. coli* they found 4.63 wrong letters in 100,000 [@traverse2016].

::: estimate est:g2-05-faulty-messages (How many messages of one gene have a fault?)
Take a message of 1,000 letters. It has on average $1000 \times 4.63/100000 = 0.046$ faults. So about one message in 20 has a wrong letter somewhere.
:::

For DNA this would be a disaster. A wrong letter in a chromosome goes to all descendants of the cell. A wrong letter in a message goes into a few copies of one protein, and minutes later the message is gone. The same short life that hid the messenger makes its faults cheap.

::: check chk:g2-05-write-it
A template strand reads 3'-TACGGTCA-5'. Write the RNA with its ends, and the coding strand.
:::

::: check chk:g2-05-neighbours
Two genes lie side by side. The template of the first is the upper strand, the template of the second is the lower one. The upper strand has its 5' end at the left. In which directions do the two polymerases move?
:::
