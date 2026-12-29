# match

The simulation of F7, Chapter 14. A program compares each spectrum with a list of peptides and names the best one. Some of these names are wrong. How can the reader count the wrong names without knowing which ones they are?

## The model

The spectra are made up. The peptides are real: the program cuts two proteins of baker's yeast, Hsp104 (UniProt P31539) and Pgk1 (P00560), after each K and R that has no P behind it, as the enzyme trypsin does. It keeps the 73 peptides of 7 to 20 amino acids. The sequences come from UniProt under the licence CC BY 4.0, and they are in `peptides.go`.

For each real peptide the list also has a reversed one. The last letter stays, and the others stand in the opposite order. ALLDEVVK becomes VVEDLLAK. The reversed peptide has the same length and the same mass, and it is not in the two proteins.

When a peptide breaks at one bond, it gives a front piece (b) and a back piece (y). The program adds up the masses of the amino acids and so knows the place of each piece. It makes two sorts of spectra with 60 peaks each:

- in a random spectrum all peaks lie at random places between 0 and 2,500 Da;
- a true spectrum comes from one real peptide. Each piece is seen with the chance 0.3, up to 0.1 Da off its place, and random peaks fill the rest.

The score of a peptide is the number of its pieces that have a peak within 0.5 Da. Each peak counts once. The peptide with the highest score wins, and chance decides between equals.

A reversed winner is wrong for sure. A wrong winner falls on the real half or on the reversed half with about the same chance. So the number of reversed winners tells about how many of the real winners are wrong. It does not tell which ones. The program made the spectra and knows the truth, so it can print both numbers side by side.

The seed of the random numbers is 20270101. With one seed, each run gives the same result.

## Run

```sh
cd sims
go run ./F7/match -out F7/match/out
```

Flags: `-spectra` (10000), `-true` (0.5), `-seen` (0.3), `-peaks` (60), `-seed` (20270101) and `-out`. With no `-out` the program only prints.

## Output

- Two tables on the screen, for 10,000 random spectra and for a mixture in which half of 10,000 spectra are true. Each line has the real winners with at least one score, the reversed ones, and how many of the real ones are wrong in truth.
- `scores.csv`: both tables. The first column is 0 for the random spectra and 1 for the mixture.
- `peptides.csv`: the 73 real peptides with their protein, the reversed peptide and the mass.
- `spectrum.csv`: one true spectrum of ALLDEVVK, with the name of each peak that lies at the place of a piece.
- `summary.json`: the main numbers.

With random spectra the real half wins 5,016 times and the reversed half 4,984 times, and all winners are wrong. In the mixture 3,581 real winners have a score of 5 or more. There are 174 reversed winners beside them, and 171 of the real ones are wrong in truth. At a score of 6 it is 36 reversed against 24 wrong: two small counts differ more by chance. From a score of 7 on, there are 2,095 real winners and 6 reversed ones, and 1 real winner is wrong.

## Tests

Each test has a fixed seed, so it gives the same result each time.

- With random spectra the two halves win equally often. The test takes 100 lists with shuffled letters and 600 spectra for each, and the share of the reversed winners is one half within 4 standard errors.
- The list of yeast has a small lean of its own: in two runs of 200,000 random spectra the reversed half won 50.4 and 50.3 percent. The test takes 40,000 spectra and permits 4 standard errors with the spread from list to list in them. Each winner must count as wrong.
- In mixtures with 20, 50 and 80 percent true spectra, the number of reversed winners agrees with the number of wrong ones among the real winners at each score, within 4 standard errors.
- When each piece is seen, the right peptide wins each time.
- The masses of the peptide PEPTIDE and of its pieces b2 and y1 are the known ones, within 0.001 Da. The two proteins have the length and the mass that UniProt gives.
- One peak counts once, also when two pieces of a peptide weigh almost the same.

## Things to change

- Run `-spectra 100000`. At a score of 6 there are now 220 reversed winners and 230 wrong ones. The two numbers agree better, as a share, when they are larger.
- Run `-true 0.1`. At a score of 5 there are 187 reversed winners for 861 real ones, about one in five. With half of the spectra true it was one in twenty. The same score means less when there are fewer true spectra.
- Run `-peaks 200`. More random peaks hit a piece by chance. A score of 7 now leaves 1,355 reversed winners, and the score must be 11 before they are at most 1 percent of the real ones.

## What the model leaves out

In a real spectrum the peaks have heights, and strong and weak peaks do not count the same. The random peaks here lie anywhere, and real ones lie only at masses that atoms can make. Peptides carry more than one charge, lose water or ammonia, and hold changed amino acids. A real machine weighs the whole peptide first, so the search compares only peptides of nearly the same mass, and here each spectrum is compared with all 146. Real lists have many thousand peptides of thousands of proteins. A wrong name can also be a real peptide that resembles the true one. Such an error falls on the real half more often, and the reversed half does not count it.
