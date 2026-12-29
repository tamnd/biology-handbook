# vogel

The simulation of P1, Chapter 4. A head of a sunflower shows spirals, and their numbers are often Fibonacci numbers. This program places seeds by one rule after the model of Vogel (1979), and looks for the spirals in the result.

## The model

Seed n stands at n times a fixed angle, at the distance √n from the centre. A circle of radius r holds r² seeds, so the square root gives each seed the same area, wherever it stands.

The golden angle is 180° (3 − √5) = 137.508°. It divides a turn in the golden ratio, and no fraction gives it exactly. An angle that you choose is a fraction p/q of a turn in lowest terms. 137.5°, for example, is 55/144. The program calculates with the whole numbers p and q, so a straight row is exactly straight.

For each seed the program looks for the nearest other seed and writes down the difference of the two numbers. When the difference is 55, the eye joins each 55th seed to a line and sees 55 spirals. The second nearest seed with another difference gives a second set of spirals.

## Run

```sh
cd sims
go run ./P1/vogel -out P1/vogel/out
```

Flags: `-angle` (golden), a part of a turn such as 2/5, or degrees such as 137.5; `-seeds` (500); and `-out`. With no `-out`, the program prints a few lines.

## Output

- `seeds.csv`: for each seed its angle, its distance from the centre, its place, and the difference and distance of the nearest neighbour and of the second one.
- `spirals.csv`: the differences in the outer half of the head, with the number of seeds that have them. `drift_deg` is the angle that a spiral turns from one of its seeds to the next, and its sign is the side to which it turns.
- `compare.csv`: heads with the golden angle, 137°, 138°, 2/5 and 1/4 of a turn, for a figure.
- `angles.csv`: the distance of the two closest seeds of the head for each quarter of a degree from 0.25° to 180°, and for the golden angle.
- `summary.json`: the main numbers.

What the outer half of the head shows:

| Angle | Seeds | Difference of nearest neighbours | Closest two seeds |
| --- | --- | --- | --- |
| golden | 100 | 21 (50 seeds) | 1.60 |
| golden | 200 | 34 (75), 21 (25) | 1.60 |
| golden | 500 | 55 (172), 34 (78) | 1.60 |
| golden | 1,000 | 55 (363), 89 (137) | 1.60 |
| golden | 2,000 | 89 (1,000) | 1.60 |
| 137° | 500 | 21 (250) | 1.05 |
| 138° | 500 | 60 (232), 13 (18) | 1.17 |
| 1/4 | 500 | 4 (250), 4 straight rows | 0.090 |
| 2/5 | 500 | 5 (250), 5 straight rows | 0.112 |
| 3/8 | 500 | 8 (250), 8 straight rows | 0.180 |

The unit of length is the radius of the circle that holds one seed. In a perfect honeycomb with the same area for each seed, the distance would be 1.905. The 34 and the 55 spirals of the golden head turn to opposite sides, by 4.74° and 2.93° from one seed to the next. For 500 seeds, none of the 720 angles in quarters of a degree keeps the two closest seeds as far apart as the golden angle does. The best of them is 137.5°, with 1.58.

A Fibonacci number does not prove the golden angle. The angle 137° gives 21 for each seed of the outer half, and 2/5 gives 5. At those angles the seeds stand closer together.

## Tests

The model has no chance in it, so each test makes one run for each case.

- With the golden angle, the differences of the nearest neighbour and of the second one are Fibonacci numbers for each seed from 3 to 5,000.
- With 138°, 100°, 99.5° and 2/7 of a turn, none of the 500 outer seeds of 1,000 has a nearest neighbour with a Fibonacci number. So the first test is not true for each angle.
- For each fraction p/q in lowest terms with q from 2 to 40, 489 fractions, the seeds stand in exactly q straight rows. For q up to 8 the nearest neighbour is the next seed in the same row.
- The quick search of neighbours agrees with a search of all pairs, for four angles and 400 seeds.
- Worked by hand: 137.5° is 55/144 of a turn, and with 1/4 the seeds 100 and 96 are 10 − √96 apart.
- A circle of radius r holds r² seeds, within one, up to r = 70. The closest pair of the golden head is seeds 1 and 4, at 1.602, for 100 to 5,000 seeds.
- The files in `out/` are the output of the program, byte for byte.

## Things to change

- `-angle 1/4`, then `-angle 3/8`: the rows are straight, and much room between them stays empty.
- `-angle 137.5`: with 500 seeds the head looks like the golden one, with 55 and 34. With `-seeds 5000` the nearest neighbours differ by 144, and the 144 straight rows appear.
- `-seeds 2000`: the outer spirals change from 55 to 89.

## What the model leaves out

The seeds do not grow and all have the same size, and the head does not get wider while seeds are added. In a plant the youngest parts are at the centre, and the older ones move out. Here seed 1 is at the centre. The angle is put in by hand, and the program does not say how a plant comes to it. No plant measures an angle: a new part starts where there is room between the older ones. The angles in real plants vary, and some sunflowers show numbers that are not Fibonacci numbers.

## Sources

- H. Vogel, A better way to construct the sunflower head, *Mathematical Biosciences* 44 (1979), 179 to 189. Known here from its abstract and from texts that cite it.
