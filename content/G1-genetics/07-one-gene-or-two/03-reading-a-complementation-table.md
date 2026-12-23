---
title: Reading a complementation table
---

One test compares two mutations. In real work you have many mutants at once, all with the same phenotype, and you want to know how many genes they fall into. You test every pair in turn, each pair in the trans arrangement, and record whether the pair complements. The record is a complementation table: a grid with the mutants down the side and across the top, and in each cell a mark for the result of that pair. A plus means the pair complements, so the two are in different genes; a minus means the pair fails to complement, so the two are in the same gene. @fig:g1-07-complementation-table shows a worked example.

::: figure fig:g1-07-complementation-table {fig=g1-07-complementation-table width=0.72 alt="A six by six grid, with mutants m1 to m6 labelling the rows and the same mutants labelling the columns. Each cell holds a plus or a minus. The diagonal is all minus. The cells for the pairs among m1, m3 and m5 are minus; the cells for the pairs among m2, m4 and m6 are minus; every cell between the first set and the second set is plus. A key reads minus is fail to complement, same gene; plus is complement, different genes. The rows and columns have been grouped so the two blocks of minus signs sit together, and two braces on the right mark group A, from m1, m3 and m5, and group B, from m2, m4 and m6."}
A complementation table for six mutants (a worked illustration, not real data). Every pair was tested in trans and scored plus for complement or minus for fail. The minus signs fall into two blocks: m1, m3 and m5 all fail to complement one another, and m2, m4 and m6 all fail among themselves, while every pair across the two blocks complements. The six mutants sort into two complementation groups, so the phenotype is the work of two genes.
:::

Read the table by looking for the blocks of minus signs. A mutant always fails to complement itself, so the diagonal is all minus; ignore it. Among the rest, two mutations share a minus when they cannot cover for each other, which marks them as the same gene. Gather every mutation that fails to complement a given one, and you have a set in which all pairs fail: a group that is one gene. In the figure, m1, m3 and m5 form one such set, every pair minus, and m2, m4 and m6 form another. Across the two sets every pair is plus. The six mutants fall into two groups, so two genes give this one phenotype.

Each such group has a name.

::: definition def:complementation-group (Complementation group)
A **complementation group** is a set of mutations that all fail to complement one another, while each complements the mutations outside the set. Every mutation in the group has broken the same gene, so a complementation group is the genetic definition of a gene: one group, one gene. To count the genes behind a shared phenotype, sort the mutants into complementation groups and count the groups.
:::

The table does more than count genes. It also assigns each new mutant to its gene. When you find a fresh white-flowered mutant, you need not guess which gene it has broken; you cross it against one known mutant from each group and read the row. It fails to complement the members of its own gene and complements all the others, so one row of pluses and minuses places it at once. In Benzer's hands, as the next sections show, this became a fast way to sort thousands of mutants into their genes before any finer mapping began.

Two cautions keep the table honest. First, the test needs recessive mutations. A dominant mutation shows even when a good copy is present, so it would read as a failure to complement for the wrong reason, and you must set such mutations aside. Second, now and then two mutations in the same gene seem to complement a little, because two differently broken copies of one product can sometimes help each other work. This is called intragenic complementation, and it is weak and partial. You meet it as a wrinkle, not a rule: strong, clean complementation marks different genes, and a clear failure marks one gene.

::: check chk:g1-07-read-table
In a complementation table, what does a plus mean and what does a minus mean? Why is the diagonal always minus, and why do you ignore it when you count the genes?
:::

::: check chk:g1-07-count-groups
Four mutants give this table of trans results: a and b fail to complement; c and d fail to complement; every other pair complements. How many genes are at work, and which mutants belong to each?
:::

::: check chk:g1-07-group-is-gene
Why does one complementation group correspond to one gene? If you find a new mutant with the same phenotype, how do you use known mutants to place it in its gene with a single row of tests?
:::
