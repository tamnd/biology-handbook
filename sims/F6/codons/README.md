# codons

The simulation of F6, Chapter 8. A strand of DNA goes in, and a protein comes out. What happens to the protein when one letter changes, or when one letter is lost?

## The model

A cell reads a gene in groups of three letters, the codons. The table of the code says what each codon stands for: one of 20 amino acids, or a stop. The program reads the strand in the same way. It also makes the other strand, the reverse complement, and reads both strands with a shift of 0, 1 and 2 letters. These are the six ways to read a piece of DNA. There is no chance in this program.

The strand is the gene *cro* of phage lambda, 201 letters, in the file `cro.fasta`. It is the piece from letter 38,041 to letter 38,241 of the record J02459.1. The table and the reading are in the package `lib/seq`.

## Run

```sh
cd sims
go run ./F6/codons -out F6/codons/out
```

Flags: `-change 4T` puts a T at letter 4; `-lose 10` takes letter 10 away; `-from` and `-letters` choose a piece of the strand; `-file` reads a FASTA file of your own; and `-out`. The first letter has the number 1. With no `-out`, the program prints the result and writes no file.

## Output

- `result.txt`: the six proteins and the table of the code, with a count for each codon.
- `readings.csv`: for each of the six ways to read, the number of codons, the number of stops, and the protein.
- `codons.csv`: the 64 codons, their meaning, and how often the gene uses them.
- `summary.json`: the main numbers.

The gene gives 66 amino acids and one stop, and the stop is the last codon. The other five ways to read it have from 1 to 5 stops, all of them inside. Of the 64 codons, 61 stand for amino acids and 3 are stops. The gene uses 37 of the 64.

## Tests

- The protein is the one of the protein database UniProt, entry P03040, with 66 amino acids.
- The gene is in the genome at the place that the file names.
- The 64 codons are 61 for amino acids and 3 stops.
- The reverse complement of the reverse complement is the strand again. The test in `lib/seq` tries all 5,461 strands of up to 6 letters and 200 random ones.
- There are 549 ways to change one letter of a codon that stands for an amino acid. By the known count, 134 keep the amino acid, 392 give another one, and 23 give a stop.
- One letter that changes can touch one amino acid only. One letter that is lost moves all codons after it.

## Things to change

- Run it with `-change 4T`. The second codon GAA becomes TAA, a stop. The protein ends after 1 amino acid.
- Run it with `-change 6G`. The second codon becomes GAG, and it stands for the same amino acid. The protein does not change.
- Run it with `-lose 10`. All codons after this place are new, and a stop comes after 4 amino acids.

## What the model leaves out

A cell does not start at the first letter of a file. It needs signs in the DNA that say where a gene starts. In animals and plants the message is also cut and joined before it is read. The program knows the standard code only, and a few living things and mitochondria use a code that differs in some codons.
