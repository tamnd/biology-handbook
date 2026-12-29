# onebase

The simulation of G2, Chapter 9. One base of a coding sequence changes. How often does the protein stay the same, how often does it get another amino acid, and how often does it end too early?

## The model

The standard code has 61 codons for amino acids. Each codon has 9 neighbours that differ in one base, so there are 549 changes. A change is

- *silent*, if the new codon stands for the same amino acid,
- *missense*, if it stands for another amino acid,
- *nonsense*, if it is a stop.

The program makes all 549 changes and counts them. It does the same with the codons of one gene. Then it takes bases of the gene by chance and changes each of them, and it compares the shares with the exact ones. Each random change starts from the healthy gene, so two changes never meet in one gene.

By default each of the three other bases is as likely as the next. With `-transition 4`, a change between A and G or between C and T is four times as likely as each of the two other changes. This number is an example and not a measured one.

## The gene

`hbb.fasta` is the coding sequence of human beta-globin, 444 bases with the stop, from the transcript ENST00000335295.4 of Ensembl release 116 (`ensembl2026`). It was read on 2026-12-29 from <https://rest.ensembl.org/sequence/id/ENST00000335295?type=cds>. A test checks that it gives the protein of the UniProt entry P68871.

## Run

```sh
cd sims
go run ./G2/onebase -out G2/onebase/out
```

Flags: `-file` (a coding sequence in FASTA from the start codon to the stop; without it, beta-globin), `-changes` (10000), `-transition` (1), `-seed` (20270101), `-change` (one change to look at, such as `20T`) and `-out`.

## Output

- `result.txt`: what the program prints.
- `code.csv`: all 549 changes, with the codon, the new codon, the two amino acids and the class.
- `classes.csv`: the counts of the classes at each base of the codon, for the code and for the gene.
- `random.csv`: the shares in the random run after 10, 12, 15 and more changes, up to the last one.
- `summary.json`: the main numbers.

Of the 549 changes 134 are silent, 392 missense and 23 nonsense. Beta-globin has 147 codons before its stop and 1,323 changes: 323 silent, 966 missense and 34 nonsense. The 10,000 random changes of the default run give 2,427 silent, 7,330 missense and 243 nonsense ones, or 24.27, 73.30 and 2.43 percent. The exact shares are 24.41, 73.02 and 2.57 percent.

## Tests

- The three classes are 134, 392 and 23, and they add up to 549. Each of the three bases of the codon has 183 changes.
- The 23 nonsense changes are counted from the other side: the 3 stops have 27 neighbours, and 4 of these are stops.
- No change of the middle base is silent.
- The gene gives the 147 amino acids of the UniProt entry.
- The change c.20A>T, which causes sickle cell disease, puts valine in the place of glutamate in codon 7.
- The random run agrees with the exact shares, for the code and for the gene, with and without more transitions. The test adds the chi-square of 20 runs with fixed seeds, 10,000 changes each, and allows 82 with 40 degrees of freedom. A correct program goes over this limit with a chance of about 1 in 10,000.
- With no transitions, the shares are those that a separate script counted.

## Things to change

- Run `-change 20T` and then `-change 52T`. The first is the change of sickle cell disease. The second makes a stop in codon 18.
- Run `-transition 4`. The exact share of silent changes goes up from 24.41 to 30.12 percent, and nonsense goes down from 2.57 to 2.08 percent. Many silent changes of the third base are transitions, such as GAG to GAA.
- Run `-changes 100 -seed 1`, and then with the seeds 2, 3 and 4. See how far a small sample is from the exact shares.

## What the model leaves out

The class says what happens to one codon and nothing about the harm. A silent change can break a splice, and a missense change can be harmless. The program knows neither introns nor splice sites. It has no lost or added bases. In a real genome the chance of a change depends on the bases beside it, and the variants that we find in people have been through selection.
