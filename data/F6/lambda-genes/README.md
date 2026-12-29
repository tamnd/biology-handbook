# The genes of phage lambda in its record

One table, `extract/genes.csv`, 66 rows and 4 columns: the pieces of the record J02459.1 that carry the key CDS, the code of a protein. The letters are those of `../lambda-genome/extract/lambda.fasta`.

Chapter 8 of Volume F6 uses it to test a search for open frames. The counts below come from `python3 -I fetch.py --count`.

| Column | What it holds |
| --- | --- |
| strand | `+` for the strand of the record (43 rows), `-` for the other strand (23 rows) |
| first, last | the first and the last letter, counted from 1 on the strand of the record. On the strand `-` the gene begins at `last` |
| name | the gene name of the record, or the first word of its product |

- The last three letters of each gene are a stop codon. 58 genes begin with ATG and 8 with GTG.
- Before the stop the genes have from 28 to 1,132 codons, and 48 of them have 100 or more.
- The names are copied with their faults. The record gives the names orf206b, xis, kil, ral, rexb, cII and Nin to several genes. The gene of the repressor cI, for example, is the row 37227 to 37940 with the name rexb. Use the places, not the names.
