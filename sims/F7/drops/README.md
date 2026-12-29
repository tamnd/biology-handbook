# drops

The simulation of F7, Chapter 9. Molecules fall by chance into 20,000 small wells. The reader sees only which wells are empty. How well can the reader tell how many molecules there were?

## The model

Each molecule takes each of w wells with the same chance, independently of the others. After N molecules the expected share of empty wells is (1 - 1/w)^N. With m = N/w molecules for each well and many wells, this is close to e^(-m). So the reader computes the mean back from the empty wells:

    m = -ln(share of empty wells)

This also counts the molecules that share a well with others. For a well with light says only "one or more".

The program makes 400 runs for each mean, in two ways. In the first way each run has the same number of molecules, and the answers differ only because the molecules fall differently. In the second way each sample is taken by chance from a large and well mixed tube. The number of molecules then differs from run to run too, by the rule of Poisson. A person who asks what is in the tube has both kinds of spread.

The seed of the random numbers is 20270101. With one seed, each run gives the same result.

## Run

```sh
cd sims
go run ./F7/drops -out F7/drops/out
```

Flags: `-wells` (20000), `-means` (0.1,0.5,0.69,1,2,4,6), `-runs` (400), `-seed` (20270101) and `-out`. With no `-out` the program only prints.

## Output

- The table on the screen: for each mean the number of molecules, the share of empty wells, e^(-m), the mean that the reader computes back, and its spread (one standard deviation) in both ways.
- `wells.csv`: the same table with more digits and with the exact share (1 - 1/w)^N.
- `counts.csv`: how many wells hold 0, 1, 2 and more molecules in one run for each mean, beside the number by the rule of Poisson.
- `summary.json`: the main numbers.

At a mean of 0.69 half of the wells are empty: 50.17 percent. The reader gets 0.6898 back, with a spread of 0.004 from the wells and 0.007 with the chance of the sample. At a mean of 6 only 0.25 percent of the wells are empty, about 50 of 20,000. The spread is then 0.14.

## Tests

Each test has a fixed seed, so it gives the same result each time.

- The share of empty wells is e^(-m) for five means, with 300 runs each, within 4 standard errors. At m = 0.69 it is one half.
- The reader gets the mean back within 4 standard errors. The spread agrees with the known one, the root of (e^m - 1 - m)/w, and with a sample by chance the root of (e^m - 1)/w, within 17 percent.
- With 10 wells and 10 molecules the share is (9/10)^10 = 0.3487 and not e^(-1) = 0.3679. The test makes 100,000 runs.
- With ten times as many wells, the difference between (1 - 1/w)^N and e^(-m) is ten times as small.
- No molecule is lost. The samples by chance have the mean and the variance of the rule of Poisson.

## Things to change

- Run `-wells 200`. At a mean of 0.69 the spread is ten times as large, 0.040 in place of 0.004, because there are 100 times fewer wells.
- Run `-wells 1000 -means 8`. In most runs no well is empty, and such a run has no answer: the program counts it and leaves it out. The other runs have at least one empty well by luck, and their answers are too low, about 6.8.
- Run `-means 0.01`. Only one well in a hundred has a molecule. With a sample by chance the spread is 0.0007, which is 7 percent of the answer, because the sample has only about 200 molecules.

## What the model leaves out

Real wells and droplets are not all equal in size, and a larger one catches more molecules. Some molecules do not give light although they are in a well, and some wells give light with no molecule in them: a real measurement needs wells with no sample to count these. Molecules can stick together or to the wall. Droplets can break or flow together. The program knows for sure which well is empty, and a machine must set a limit between dark and bright.
