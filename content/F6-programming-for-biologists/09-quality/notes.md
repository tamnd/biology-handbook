---
title: Notes
---

## Talk about it

1. A result rests on 800 reads, and 200 were set aside. Which three sentences about the 200 would you want in the report?
2. The file with the original reads is large. Would you delete it after the cut? What could you never repeat then?

One thing to try with a friend: write 20 letters on a card and read them aloud across a noisy room. Your friend writes each letter down and gives it a score from 0 to 40 for how sure they are. Work out the expected number of wrong letters from the scores, and then compare the cards. Were the doubts honest?

## History

The program phred, which gave its name to the score, read the coloured traces of earlier machines in the 1990s. Its authors gave each letter a chance of error, and they tested the chances on DNA whose letters were known [@ewing1998].

The FASTQ format has no single paper of its birth. By a later account, Jim Mullikin invented it at the turn of the century at the Wellcome Trust Sanger Institute, and it spread from hand to hand. For some years one maker of machines added 64 to the score and not 33, so the same sign meant two doubts, depending on the age of the file [@cock2010]. A program with the wrong number gives no message.

The 48,502 letters of phage lambda were published in 1982 [@sanger1982]. The same text serves today as the answer sheet for new machines.

## Where the idea is used

- Each public archive of DNA stores the signs along with the letters, so that others can judge them.
- Whoever joins reads into a genome uses the scores as weights. Volume G5 goes on from here.

## Other books

- *The Go Programming Language* tells more about text, bytes and reading files [@donovan2015]. The scanner is described in the documents of the package `bufio` [@gobufio2026], and `Pow` and `Log10` in those of the package `math` [@gomath2026].

## The main papers

- The scores and their test [@ewing1998].
- The FASTQ format, its variants and its traps [@cock2010].
- Why the chances are added and not the scores [@edgar2015].
- How the machine of this chapter reads by building [@bentley2008], and how its faults run along the read [@schirmer2015; @pfeiffer2018].
- The genome of phage lambda [@sanger1982].
