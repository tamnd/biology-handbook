# effort

The simulation of L5, Chapter 12. The longer you look, the more kinds you find. When does the list of a place stop growing, and can you compare the lists of two people who looked for different times?

## The model

S kinds live at a place. In each sighting you see one kind, and each kind has a fixed share of the sightings. The sightings do not depend on each other.

- **The even place.** All kinds are equally common. After n sightings the mean number of kinds is S(1 - (1 - 1/S)^n).
- **The uneven place.** The second kind is one half as common as the first, the third is one third as common, and so on. A kind with the share p has been seen after n sightings with the chance 1 - (1 - p)^n, and the mean number of kinds is the sum of these chances.

The program works out both means, and it also sends out 2,000 observers by chance at each place. The number of kinds, the shares and the rate of 20 sightings in an hour are made up. They describe no real place.

## Run

```sh
cd sims
go run ./L5/effort -out L5/effort/out
```

Flags: `-kinds` (50); `-rate` (20), the sightings in one hour; `-hours` (20); `-walks` (2000), the number of observers; `-seed` (20270101); and `-out`. With no `-out`, the program prints a summary of one line.

## Output

- `curves.csv`: for each quarter of an hour, the exact mean, the mean of the 2,000 observers, the numbers between which about 80 percent of them lie, and the list of one observer, at both places.
- `hours.csv`: the new kinds that each hour adds, on average.
- `needed.csv`: the sightings after which the mean list has 50, 80, 90 and 95 percent of the kinds.
- `summary.json`: the main numbers.

| Sightings | Hours | Kinds, even place | Kinds, uneven place |
| --- | --- | --- | --- |
| 20 | 1 | 16.6 | 12.5 |
| 100 | 5 | 43.4 | 31.8 |
| 400 | 20 | 50.0 | 47.4 |

Both places have 50 kinds. The first hour adds 16.6 kinds at the even place and the tenth hour adds 0.4. At the uneven place they add 12.5 and 1.3. For 95 percent of the kinds you need 149 sightings at the even place and 406 at the uneven one. In the uneven place the most common kind has 22 percent of the sightings and the rarest has 0.44 percent.

## Tests

- For up to 5 kinds and up to 6 sightings, the test makes every sequence of sightings and counts the kinds in each. The mean is exactly S(1 - (1 - 1/S)^n), as a fraction with no rounding.
- For an uneven place with few kinds, the test adds up the chances of all sequences of 5 sightings. The mean and the spread agree with the formulas.
- The mean of 4,000 observers agrees with the exact mean after 20, 100 and 400 sightings at both places. It may be off by 4 exact standard errors, at most 0.17 kinds. With a new seed, a correct program would fail one of the six comparisons about once in 2,600 times.
- With the same number of kinds and more than one sighting, the uneven place always shows fewer kinds on average.

## Things to change

- Run it with `-kinds 100`. After 400 sightings the even place shows 98.2 kinds and the uneven place 78.8, so a list of the uneven place is far from complete after 20 hours.
- Run it with `-rate 40`. This is an observer who sees twice as much in an hour. In 20 hours the uneven place shows 49.7 kinds and not 47.4, at the same place with the same animals. So compare two lists at the same number of sightings, and not at the same number of hours.
- Read the row for 5 hours in `curves.csv`: about 80 percent of the observers have 41 to 46 kinds at the even place and 28 to 35 at the uneven one. A difference of a few kinds between two lists can be chance.

## What the model leaves out

Real sightings come in groups: one flock gives many sightings of one kind. Some kinds are easy to see and others hide, so a share of the sightings is not a share of the animals. Kinds come and go with the hour, the season and the weather, and a real list can grow for this reason. An observer also makes mistakes, and each wrong name adds a kind that is not there. The model gives you the true number of kinds. In the field nobody knows it, and you must judge it from the shape of the curve.
