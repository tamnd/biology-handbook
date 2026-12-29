---
title: Read quality across scales
---

The machine in the laboratory is not the first one that copies DNA letter by letter. Each cell does it before it divides, and it makes faults too. We can give each copying machine of life a Phred score, with the same formula as in @sec:a-letter-for-a-doubt.

A fault that stays in the DNA after the copying is a [[mutation>]]. For the bacterium *E. coli* the rate is about 2 in ten billion letters for each generation [@lee2012]. That is a score of 97. In people it is about 1.2 in a hundred million letters from parent to child, over many rounds of cell division [@kong2012], a score of 79. For viruses and microbes with DNA a rule of thumb says about one change in 300 copyings of the whole genome [@drake1998]. For the 48,502 letters of phage lambda this makes a score of about 72. HIV, a virus that copies RNA into DNA, changes about 3.4 letters in 100,000 in each round [@mansky1995], a score of 45. @fig:f6-09-scales puts them on one ruler.

::: figure fig:f6-09-scales {fig=f6-09-scales width=1 alt="A ruler of Phred scores from 20 to 100, with the chance of a wrong letter below it. On it stand a machine that reads DNA at 30, the virus HIV at 45, phage lambda at 72, a human figure at 79 and the bacterium E. coli at 97."}
One ruler for all who copy or read DNA. The score of the reading machine is a round number for the kind of this chapter, and the others are worked out from measured rates [@lee2012; @kong2012; @drake1998; @mansky1995]. The rate for people counts a whole generation, and the others count one round of copying.
:::

The reading machine stands at the poor end, at about 30. Read a bacterium of a few million letters once, at score 30, and you get thousands of differences. Almost all of them are faults of the reading.

So nobody trusts one read. Each place is read again and again, as with our six reads of letter 37,742. Life does the same: its copying machine checks the letter that it has added and takes a wrong one out again. Both ways to a high score go through a second look. To read each letter of a human genome 30 times takes hundreds of millions of reads. The rule stays the same, and it must be written down, because no person will look at the reads one by one.
