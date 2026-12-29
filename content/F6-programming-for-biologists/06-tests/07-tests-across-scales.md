---
title: Tests across scales
---

You are alive because of tests that nobody wrote. Before a cell divides, it copies its DNA, and the copy is checked while it is made and again after it. Follow the checks outward, from one letter to a whole science.

**One letter.** The enzyme that copies DNA puts a new letter opposite each old one. By the choice of the letter it goes wrong about once in 10,000 letters [@kunkel2009]. For your 6 billion letters that would be 600,000 slips at each division.

**One pass of the enzyme.** Many of these enzymes check the last letter before they go on. If it does not fit, they cut it out and try again. This lowers the errors 10 to 100 times.

**One new strand.** Other proteins then follow the copy, find pairs that do not fit, and repair them. They lower the errors another 100 to 1,000 times [@kunkel2009]. @fig:f6-06-three-checks shows what is left of the slips after each check.

::: figure fig:f6-06-three-checks {fig=f6-06-three-checks width=1 alt="Three steps down from left to right on a scale of powers of ten, for the wrong letters left in 10 million copied ones. After the choice of the letter there are about 1,000. After proofreading there are 10 to 100. After the repair of mismatches there are at most 1, and in the best case 1 in 100 copies of this length. A small drawing over each step shows the enzyme on the strand, a letter that is cut out, and a repair protein on the finished strand."}
Wrong letters left in 10 million copied ones. No check is perfect. Three checks behind each other leave a thousand times less, or even a hundred thousand times less. Worked out from the ranges in [@kunkel2009].
:::

None of the three checks is good enough for a genome. Behind each other they are, because a slip must pass all of them. That is the reason to use known answers, rules and `go vet` together. The likeness has a limit: the cell does not know a right answer. It compares the new strand with the old one, and an error that is in the old strand is copied faithfully.

**One program.** The tests of small functions come first, as in this chapter. Then comes a test of the whole: a small file whose result somebody has worked out by hand goes in at one end, and the number at the other end must agree. The milestone program of this volume gets such a file in Chapter 16.

**One laboratory.** A test that is written down runs again after each change, for each person who changes the program. Greg Wilson and co-workers advise people who write programs beside their research to keep a simple example or a small test data set, so that anybody can see whether the program works [@wilson2017].

**One science.** The mirror image of MsbA passed through the laboratory, the reviewers and the journal. It was found when another group solved the structure of a relative of the protein with other tools [@petsko2007]. A second way to the same answer is the largest test that there is. It took five years. A run on a molecule of known shape would have been the shorter way.

::: check chk:f6-06-two-filters
A first check lets 1 of 100 faults pass, and a second check, of another kind, lets 1 of 50 pass. How many of 10,000 faults pass both? Which assumption about the two checks did you make?
:::
