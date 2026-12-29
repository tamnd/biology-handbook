# The genome of phage lambda

One file, `extract/lambda.fasta`, the record J02459.1 of the European Nucleotide Archive: 48,502 letters of one strand, in lines of 60. Phage lambda is a virus of the bacterium *Escherichia coli* and harmless to people. Its genome was read in full in 1982.

The chapters 8, 9 and 13 of Volume F6 use it. The counts below come from `python3 -I fetch.py --count`.

- A 12,334, C 11,362, G 12,820, T 11,986, and no other letter. G and C together are 49.86 percent.
- The two halves differ: 54.88 percent of G and C in letters 1 to 24,251, and 44.83 percent in letters 24,252 to 48,502.
- An open frame here runs from the first ATG after a stop (or after the start of the strand) to the next stop in the same frame. With 100 codons or more before the stop there are 9, 14 and 14 on the strand of the file and 13, 5 and 12 on the other strand, 67 in all. The longest has 1,132 codons before its stop.
- An open frame is not a gene. Many of the 67 lie on the wrong strand of a gene, and real genes can be shorter or can start with GTG.
