# quadrat

The simulation of L1, Chapter 1. You throw a square on a field and count the plants in it, again and again. What do the counts say about how the plants stand?

## The model

Three fields of 100 m by 100 m have 4 plants on each square metre, 40,000 in all:

- random: chance picks the place of each plant, with no regard to the others;
- clumped: the plants stand in families of 10. Chance picks the middle of each family, and its plants stand round it with a standard deviation of 0.3 m in each direction;
- even: the ground is cut into cells of half a metre, and one plant stands at a random place in each cell.

The same squares fall on all three fields. A field has no edge: a plant or a square that passes one side comes in again at the other side.

For plants at random the variance of the counts equals their mean. The ratio of variance to mean is then 1. It is above 1 for clumps and below 1 for the even field. The exact ratios follow from the chance that two plants fall in one square. With the side a of the square, the area A of the field, families of m plants and the spread s:

    random    1 - a²/A
    clumped   1 + (m - 1) g² - m a²/A,    g = erf(z) - (1 - e^(-z²))/(z sqrt(pi)),    z = a/(2 s)
    even      1 - (1 - c/(3 a))²          for cells of the side c, not longer than a

The small part a²/A is there because the number of plants in the field is fixed. It is 0.0001 for a square of one metre. The numbers are made up and belong to no plant. One seed gives one result.

## Run

```sh
cd sims
go run ./L1/quadrat -out L1/quadrat/out
```

Flags: `-side` (100), `-density` (4), `-size` (1), `-squares` (1000), `-family` (10), `-spread` (0.3), `-seed` (1) and `-out`. With no `-out`, the program prints one line for each field.

## Output

- `plants.csv`: the plants in one corner of 8 m by 8 m of each field.
- `throws.csv`: the first 20 squares, with the counts in the three fields.
- `counts.csv`: how many squares hold n plants, and how many the Poisson distribution expects.
- `sizes.csv`: the ratio for squares from 0.1 m to 5 m, as a mean over 20 fields, beside the exact value.
- `summary.json`: the main numbers.

| Field | Mean of 1,000 squares | Variance | Variance over mean | Exact ratio |
| --- | --- | --- | --- | --- |
| random | 3.93 | 3.86 | 0.98 | 1.00 |
| clumped | 4.01 | 19.27 | 4.81 | 4.97 |
| even | 3.95 | 1.28 | 0.32 | 0.31 |

The exact mean is 4 in each field.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- For each kind of field and for five sizes of the square, the variance over the mean has its exact value over 200 fields with 200 squares each.
- Worked by hand: the ratio of the even field is 11/36 for the default square. It is 10 when a family of 10 stands on one point.
- One square on each of 8,000 random fields: the counts follow the binomial distribution, with a chi-squared below 35.6 for 10 degrees of freedom.
- The count of a square is the same as a look at each plant, also for squares that pass the edge.

## Things to change

- Run `-squares 20`, then `-squares 20 -seed 2`. With 20 squares the ratio of the random field is 1.02 and then 1.43. Few squares say little about the ratio.
- Run `-size 0.2`. The three ratios are 1.02, 1.22 and 0.88: a small square sees almost no pattern.
- Run `-size 5`. The ratios are 0.98, 8.48 and 0.07: a large square sees whole families, and the even field looks more even.
- Run `-spread 3`. The families are now so wide that they lie over each other, and the ratio of the clumped field is 1.06.

## What the model leaves out

The ground is the same at each place. In a real field wet and dry spots make clumps too, so a ratio above 1 does not say what made the clumps. All plants are points of one size, and the person who counts misses none. Real fields have edges, paths and places where a square cannot fall.
