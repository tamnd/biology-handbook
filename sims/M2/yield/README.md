# yield

The simulation of M2, Chapter 7. How many ATP can a cell make from one glucose? Old books say 38 or 36, newer ones 32 or 30. The program counts protons and shows where each number comes from.

## The model

One glucose gives 2 ATP and 2 NADH in the cytosol, 2 NADH when pyruvate becomes acetyl-CoA, and 6 NADH, 2 FADH2 and 2 GTP in two turns of the citric acid cycle. The GTP counts as ATP. So 4 ATP need no proton. The 12 carriers hold 24 electrons, all that glucose can give.

The respiratory chain moves 10 protons for one NADH and 6 for one FADH2. The protons come back through ATP synthase. With 4 protons for one ATP, 3 for the enzyme and 1 for transport, one NADH gives 2.5 ATP and one FADH2 gives 1.5.

**The shuttle.** The electrons of the 2 NADH in the cytosol reach the chain by one of two ways. The malate-aspartate shuttle hands them over as NADH, and the glycerol 3-phosphate shuttle hands them over as FADH2.

**The ring.** ATP synthase has a ring of equal parts. Each part takes one proton through in a full turn, and a turn makes 3 ATP. A ring of 8, as in cattle, needs 8/3 = 2.67 protons for one ATP (`watt2010`, where the authors expect the same ring in all animals with a backbone). With 1 proton for transport this is 11/3 = 3.67, and not 4. So the count from the ring is a little higher than the usual 30 and 32. The whole number 4 would need a ring of 9. The program prints both and does not choose: the 10, the 6 and the 1 are models too.

**The leak.** Some protons come back through the membrane without ATP synthase. The program takes this share from the protons.

**The old count.** Before protons were counted, one took whole numbers of ATP for each carrier: 3 for NADH and 2 for FADH2.

There is no chance in the model, and the program calculates with fractions.

## Run

```sh
cd sims
go run ./M2/yield -out M2/yield/out
```

Flags: `-nadh` (10) and `-fadh2` (6), the protons moved; `-atp` (4), the protons for one ATP in the count with whole numbers; `-ring` (8) and `-transport` (1) for the count from the ring; `-leak` (0), a share such as `0.2`; and `-out`. The program prints both shuttles side by side.

## Output

- `counts.csv`: ATP for one carrier and for one glucose, with both shuttles, for the three counts.
- `leak.csv`: ATP for one glucose when 0, 5, 10, 20, 30 and 50 percent of the protons leak back.
- `summary.json`: the settings and the main numbers.

With the default settings:

| Count | ATP for NADH | ATP for FADH2 | One glucose, glycerol 3-phosphate shuttle | One glucose, malate-aspartate shuttle |
| --- | --- | --- | --- | --- |
| 4 protons for one ATP | 2.5 | 1.5 | 30 | 32 |
| ring of 8, 3.67 protons for one ATP | 2.73 | 1.64 | 32.36 | 34.55 |
| the old whole numbers | 3 | 2 | 36 | 38 |

## Tests

- The carriers hold 24 electrons, 4 for each of the 6 O2 that burn one glucose.
- 10, 6 and 4 protons give 2.5 and 1.5 ATP, and 32 or 30 for one glucose, equal as fractions.
- The old whole numbers 3 and 2 give 38 or 36.
- A ring of 8 needs 8/3 protons, the 2.7 of Watt and co-workers, and 11/3 with transport. One glucose then gives 380/11 or 356/11 ATP. A ring of 9 gives the 4 of the usual count. Each larger ring gives less ATP.
- A leak takes its share from the ATP of the chain and nothing from the other 4. When all protons leak back, 4 ATP are left.

## Things to change

- Run `-leak 0.2`. A fifth of the protons is lost, and the yield falls by less than a fifth. Which ATP does the leak not touch?
- Run `-ring 10`, the size of the ring in yeast. One ATP then costs 4.33 protons. The program still moves the 10 protons of a mammal for each NADH, so it shows what the ring does and not the yield of a yeast cell.
- Run `-transport 0`. How much of the yield does the transport cost?

## What the model leaves out

The yield is the most that these counts permit. In a cell the gradient also does other work: it takes in phosphate and pyruvate, and it pays for the malate-aspartate shuttle, which brings in a proton with each pair of electrons. The GTP that is made in the matrix pays no transport here. Glucose that a cell uses to build something gives no ATP in this way. The number of protons for each NADH has been measured several times with results that differ, and the chapter tells how.
