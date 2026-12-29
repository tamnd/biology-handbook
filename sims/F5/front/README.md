# front

The simulation of F5, Chapter 13. Animals wander along a coast and have young. How fast does the edge of their range move?

## The model

The density u is a share of the limit K, and x is the place along the coast:

    du/dt = D d2u/dx2 + r u (1 - u)

This is the equation of R. A. Fisher (1937, doi:10.1111/j.1469-1809.1937.tb02153.x) and of Kolmogorov and co-workers in the same year. The first term is the wandering, and the second is logistic growth. The program solves it on a line of boxes with `lib/grid`. The front is the place where the density is half of the limit.

The speed of the front comes close to 2 sqrt(r D). It does so from below and slowly. At the time t it is about

    2 sqrt(r D) (1 - 3/(4 r t))

This follows from the work of M. Bramson (1983, doi:10.1090/memo/0285), for a start with no animals beyond some place.

The numbers are made up and belong to no species: r = 1 for each year and D = 25 km² for each year, so the limit of the speed is 10 km each year. At the start the first 5 km of the coast are full. There is no chance in the model, so there is no seed. A box has the length 0.25 sqrt(D/r), here 1.25 km.

## Run

```sh
cd sims
go run ./F5/front -out F5/front/out
```

Flags: `-r` (1), `-d` (25), `-years` (50) and `-out`. The product of `-r` and `-years` must be from 5 to 200. With no `-out`, the program prints one line.

## Output

- `profiles.csv`: the density along the coast at the start and at five times.
- `speed.csv`: the place of the front at 50 times, its speed between them, and the speed by the slow approach.
- `summary.json`: the main numbers.

After 50 years the front is at 464 km. In year 10 it moves at 9.04 km each year, and in year 50 at 9.85. That is 98.5 percent of the limit. The slow approach gives 9.85 too.

## Tests

The tests have no chance in them.

- The speed goes up from the time 3/r on and stays below 2 sqrt(r D). At the time 100/r it is within 1 percent of this limit.
- From the time 20/r on, the gap between the speed and the limit agrees with the slow approach within one tenth of the gap.
- Four times the diffusion makes the front twice as fast, and four times the growth does the same in a quarter of the time, both within 1e-9.
- Boxes of half the length change the speed by less than 1 part in 500.
- The density stays between 0 and the limit, falls along the coast, and is nothing at the far end.

## Things to change

- Run `-d 100`. With four times the diffusion, the speed doubles to 19.71 km each year.
- Run `-r 4 -years 12.5`. With four times the growth, the speed is 19.71 km each year too, and the front is half as wide.
- Run `-years 100`. The speed is 9.93 km each year: the last part of the way to the limit takes long.

## What the model leaves out

The coast is one straight line and is the same at each place. Real land has rivers, hills and roads. Each animal wanders in small steps, and in nature a few that travel far can make a range grow much faster. The density is smooth, so far ahead of the front the program counts a millionth of an animal, and this tail pulls the front. With whole animals the front is slower. There are no seasons and no other species.
