# One thousand reads of phage lambda

One file, `extract/lambda-reads.fastq`, the first 1,000 reads of the second file of the run SRR22857920: 154 letters in each read, with a score for each letter. The run is DNA of phage lambda with added methyl groups, a control of a new method, read on an Illumina MiSeq. So most reads fit the genome in `../lambda-genome`.

Chapter 9 of Volume F6 uses it, and chapter 13 may. The counts below come from `python3 -I fetch.py --count`.

- 4 lines for each read, 154,000 letters, and no letter N. The score of a letter is the code of its sign minus 33. The scores run from 12 to 40, with the mean 35.21.
- The mean score falls along the read: 37.89 at letter 50, 35.13 at letter 100, 29.18 at letter 150 and 26.57 at letter 154. It is low at letter 1 too (31.48).
- The scores promise 530.8 wrong letters in all, and 768 reads have less than one expected wrong letter. 891 reads have a mean score of 30 or more.
- In 835 reads the letters 21 to 45 stand somewhere in the genome of lambda, on one of its strands. This is a quick test, not an alignment.
- The first reads of a file are not a random sample, because they come from one part of the glass. The method cuts DNA in a special way, so the starts of the reads are not at random places. Do not draw a conclusion on methyl groups from the extract.
