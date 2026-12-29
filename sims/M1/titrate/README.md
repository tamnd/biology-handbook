# titrate

The simulation of M1, Chapter 2. An amino acid or a peptide gains and loses protons as the pH changes. What charge does it have at each pH, and at which pH is the mean charge zero?

## The model

A group is a part of the molecule that can lose a proton. An acid group has the charge 0 with its proton and -1 without it. A base group has the charge +1 with its proton and 0 without it. In a share 1/(1 + 10^(pKa - pH)) of the molecules the group has lost its proton. The mean charge is the sum over all groups.

The mean charge falls when the pH rises, so it is zero at one pH only. This is the isoelectric point. The program finds it by halving an interval of pH. There is no chance in the model, so there is no seed.

| Group | pKa | Source |
| --- | --- | --- |
| glycine, carboxyl group | 2.34 | Merck Index (1996), as quoted by PubChem, compound 750 |
| glycine, amino group | 9.60 | the same |
| carboxyl end of a peptide | 3.67 | `thurlkill2006` |
| aspartate | 3.67 | `thurlkill2006` |
| glutamate | 4.25 | `thurlkill2006` |
| histidine | 6.54 | `thurlkill2006` |
| amino end of a peptide | 8.00 | `thurlkill2006` |
| cysteine | 8.55 | `thurlkill2006` |
| tyrosine | 9.84 | `thurlkill2006` |
| lysine | 10.40 | `thurlkill2006` |
| arginine | 13.8 | `fitch2015` |

Thurlkill and co-workers measured short peptides of alanine at 25 °C in 0.1 M KCl. They leave out arginine. Free glycine has other values than the ends of a peptide, because its two groups stand close to each other.

The peptide of the default run is human angiotensin II, DRVYIHPF, residues 25 to 32 of the entry P01019 of UniProt. It is a hormone that raises the blood pressure. It has three base groups and three acid groups.

## Run

```sh
cd sims
go run ./M1/titrate -out M1/titrate/out
```

Flags: `-sequence` (DRVYIHPF), a peptide in one-letter code from the amino end; `-ph` (7.4), the pH of the printed line; and `-out`. In place of a sequence you can give your own pKa values: `-acids 2.34 -bases 9.60` is glycine. With no `-out`, the program prints one line.

## Output

- `curves.csv`: the mean charge of glycine and of the peptide, for each 0.05 from pH 0 to 14.
- `groups.csv`: the mean charge of each group of the peptide, for the same values of pH.
- `summary.json`: the groups, the isoelectric points and the charges at three values of pH.

The isoelectric point of glycine is 5.97. At pH 7.4 its mean charge is -0.0063, so nearly all molecules have one plus and one minus. The isoelectric point of angiotensin II is 7.27. Its mean charge is +2.96 at pH 2, -0.08 at pH 7.4 and -2.01 at pH 12.

## Tests

The tests have no chance in them. A result may be off by the rounding of a few steps, 1e-12.

- Glycine with the pKa values 2.34 and 9.60 has its isoelectric point at 5.97.
- For one acid group and one base group the point is the mean of the two pKa values. The test takes 1,600 pairs from 0 to 13.65.
- Worked by hand: at pH 3.34, one unit above the pKa of its carboxyl group, 10 of 11 molecules of glycine have lost this proton. So the charge is 1 - 10/11 = 0.0909.
- The charge falls at each step of pH. In strong acid it is the number of base groups, and in strong base it is minus the number of acid groups.
- For the default peptide the charge is also the mean over all 64 states of the molecule, each with its own chance.

## Things to change

- Run `-sequence DRVYIAPF`. Alanine stands in place of histidine, and the isoelectric point falls from 7.27 to 5.98.
- Run `-sequence KKKK`. Four lysines move the point to 10.88.
- Run `-ph 6.54`. This is the pKa of histidine, and half of the molecules have a charge on this side chain.

## What the model leaves out

Each group keeps its pKa. In a real molecule the charges act on each other, and a group inside a folded protein can have a pKa that is several units away from the value of the table. The model has no salt and no temperature. A mean charge of zero does not say that each molecule has no charge: at each moment some have +1 and some have -1. The histidine of the table is the base group of its side chain, and its second proton, which leaves only in strong base, is not in the model.
