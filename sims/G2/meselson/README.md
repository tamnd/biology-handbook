# meselson

The simulation of G2, Chapter 3. Bacteria grow in food with heavy nitrogen and then in food with light nitrogen. Which bands does their DNA make in the tube, if a cell copies DNA in one of three ways?

## The model

A strand is a row of pieces, and each piece is heavy or light. A double helix has two strands. In each round all helices are copied once, and the new pieces take the nitrogen of the food. The three models differ in what happens to the old pieces.

- *Semiconservative*: each new helix gets one old strand and one new strand.
- *Conservative*: the old helix stays whole, and the other helix is all new.
- *Dispersive*: the old strands are cut between all pieces. For each piece a coin decides which of the two new helices gets the old one, and a new piece lies opposite each old one.

The density of a helix is 1.710 g/cm³ plus 0.014 g/cm³ times its heavy share. These two numbers are for the DNA of *E. coli*, from Meselson and Stahl (`meselson1958`). Heating parts the two strands, so the program also gives the weights of the single strands.

Only the third model uses chance.

## Run

```sh
cd sims
go run ./G2/meselson -out G2/meselson/out
```

Flags: `-start` (`heavy` or `light`, the DNA at the start), `-medium` (`HHLLLL`, one letter for each round), `-helices` (1), `-pieces` (100, the pieces of one strand), `-seed` (20270101) and `-out`.

## Output

- `result.txt`: what the program prints, one table for each model. The last column is a drawing of the tube, with light DNA on the left.
- `bands.csv`: for each model and round, the shares of heavy, hybrid and light helices, the share between these, the mean density, and the shares of the strands after heating.
- `summary.json`: the shares after the last round.

With the default flags the hybrid shares of the semiconservative model are 1, 0.5, 0.25 and 0.125 after 1, 2, 3 and 4 rounds in light food. The conservative model has no hybrid at any time, and 0.0625 of its helices are heavy at the end. The dispersive model has one band after each round, and the band moves towards the light side. The mean density is the same in the three models: 1.7170, 1.7135, 1.7117 and 1.7109 g/cm³. So the mean cannot tell the models apart, and the bands can.

## Tests

- After n rounds in light food, for n from 1 to 10, the hybrid share of the semiconservative model is exactly 2/2^n, and all other helices are light.
- Rounds in heavy food before the light food change nothing.
- The conservative model keeps the heavy share 1/2^n and never makes a hybrid.
- No model loses an old piece. In each of them the heavy share of all DNA is 1/2^n after n rounds.
- After one light round the semiconservative and the dispersive model give the same band. The second round parts them, and so does heating after the first round.
- After two light rounds the heavy share of a helix of the dispersive model has the mean 0.25 and the spread 0.025, as 100 tosses of a coin say. The test uses 4,000 helices with a fixed seed and a limit of 4 standard errors. A correct program goes over such a limit with a chance of about 1 in 16,000.
- Light DNA with one round in heavy food and one in light food gives half hybrid and half light DNA.

## Things to change

- Run `-start light -medium HL`. Predict the bands of each model first.
- Run `-medium LLLL -pieces 10`. The dispersive band becomes wide, and after the fourth round 0.1875 of its helices are light.
- Run `-medium LL -pieces 1`. A strand that is not cut can only go as a whole. The dispersive model now gives the bands of the semiconservative one.

## What the model leaves out

All helices are copied at the same moment. In a real culture some cells are ahead and others behind, so a sample between two rounds has mixed bands. The old nitrogen in the cell is used up at once, and no DNA is lost. Real bands have a width, since the molecules move by diffusion and are broken into pieces when they are taken out of the cell. The program draws no width.
