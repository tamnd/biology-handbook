# Four grasses on a slope over water, alone and together

This data set tells how much hay four grasses of European meadows gave at eleven heights above the ground water, once with each grass in a strip of its own and once with all four mixed. The data are for Volume L1, Chapter 4, its figure of the two niches and an exercise.

## Where the numbers come from

Heinz Ellenberg made the experiment in Hohenheim, Germany, in 1952 and 1953. A tank of 7 by 10 metres was filled with soil whose surface sloped, over water that stood level. So the grasses at the low end had wet feet, and those at the high end stood 140 cm above the water. Andy Hector and co-workers took the yields from the old papers and put them in the supplement S4 of their paper of 2012 (`CITATION.md`).

This extract keeps the year 1953 and the loam bed. In 1953 the strips with one grass were 0.5 m wide and the strip with the mixture 1.5 m. The mixture was sown with equal shares of the four grasses.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/yields.csv` | 44, eleven depths for each of four grasses | `grass`; `water_depth_cm`, from the surface of the soil down to the ground water, where -5 means 5 cm of water above the soil; `alone_g_per_m2`, dry mass of the grass in the strip where it grew by itself; `mixed_g_per_m2`, dry mass of the same grass in the mixture, for each square metre of the mixture |

The yields are rounded to whole grams.

## Main result

| Grass | Best depth by itself | Best depth in the mixture |
| --- | --- | --- |
| Meadow foxtail, *Alopecurus pratensis* | -5 cm, 2,280 g | -5 cm, 1,533 g |
| Cock's-foot, *Dactylis glomerata* | 110 cm, 1,276 g | 65 cm, 127 g |
| False oat-grass, *Arrhenatherum elatius* | 125 cm, 3,130 g | 125 cm, 1,765 g |
| Upright brome, *Bromus erectus* | 50 cm, 440 g | 35 cm, 21 g |

`python3 -I fetch.py --summary` prints these lines, with no network.

## Limits

- **One tank.** Each depth has one strip of each kind, so nobody can say how much of a difference is chance.
- **A quarter of the seed.** In the mixture each grass had one quarter of the places. Compare the mixture with a quarter of the yield by itself, or compare the shapes of the curves.
- **Two things change along the slope.** Where the water is deep the soil is thick. Maik Bartelheimer and Peter Poschlod named this fault in 2016 and made a test without it.
- **Yield is not a population.** One summer of hay does not show that a grass can stay for many years.
