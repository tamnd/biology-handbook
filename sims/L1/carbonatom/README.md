# carbonatom

The simulation of L1, Chapter 16. One carbon atom goes from the air into a leaf, into the soil and back, or into the sea. Where does it spend its time?

## The model

There are five pools. The table gives the carbon in billions of tonnes, and what flows out in billions of tonnes a year.

| Pool | Carbon | Flow out | Goes to |
| --- | --- | --- | --- |
| air | 591 | 167 | plants 113, surface of the sea 54 |
| plants | 450 | 113 | air 61, soil 52 |
| soil | 1,700 | 52 | air 52 |
| surface of the sea | 900 | 329 | air 54, deep sea 275 |
| deep sea | 37,100 | 275 | surface of the sea 275 |

An atom does not remember how long it has been in a pool. In each short time it has the same chance to leave, the flow out divided by the pool. So its mean stay is the pool divided by the flow, the residence time. When it leaves, each way out has a chance in proportion to its flow. The program draws each stay and each way by chance. One seed gives one result.

## Where the numbers come from

The pools and the flows are those of the natural carbon cycle about the year 1750, before industry. They are from Figure 5.12 of the Sixth Assessment Report of the IPCC (Canadell and co-workers 2021, doi:10.1017/9781009157896.007, `refs/canadell2021.yaml`). The program makes four choices:

- The figure gives one number, 111.1, for all that land gives back to the air. The program splits it. Plants keep the share 0.46 of photosynthesis as growth, the mean of more than 200 studies of forests, and this becomes the flow from plants to soil: 52 of 113. The studies range from 0.22 to 0.79 (Collalti and Prentice 2019, doi:10.1093/treephys/tpz034, `refs/collalti2019.yaml`; the abstract was read).
- The small flows of rivers, volcanoes, rocks and sediments are left out, 2.5 or less each. The rest is rounded so that as much comes into each pool as goes out.
- Between the surface and the deep sea the figure has 275 up, and down 264 with sinking water and 11 with sinking remains of life. The program takes 275 each way.
- The soil is without the 1,200 of permafrost.

The carbon that people have added since 1750 is not in the model. The figure gives 279 more in the air for 2010 to 2019.

## Run

```sh
cd sims
go run ./L1/carbonatom -out L1/carbonatom/out
```

Flags: `-years` (1000000), `-start` (air; or plants, soil, surface, deep), `-plants` (450), `-atoms` (10000), `-seed` (1) and `-out`. With no `-out`, the program prints one line for each pool.

## Output

- `pools.csv`: each pool with its residence time, and the stays, the mean stay and the share of the time of the one atom.
- `flows.csv`: each flow, and the chance that an atom takes this way out.
- `diary.csv`: the first 30 stays of the atom.
- `where.csv`: where 10,000 atoms are that all start in one pool, beside the exact shares.
- `summary.json`: the main numbers.

One atom in one million years:

| Pool | Residence time, years | Mean stay, years | Percent of the time | Percent of the carbon |
| --- | --- | --- | --- | --- |
| air | 3.54 | 3.52 | 1.36 | 1.45 |
| plants | 3.98 | 3.87 | 0.99 | 1.10 |
| soil | 32.7 | 32.6 | 3.87 | 4.17 |
| surface of the sea | 2.74 | 2.74 | 2.23 | 2.21 |
| deep sea | 135 | 134 | 91.55 | 91.06 |

The atom leaves the air 3,852 times. Half of the times it is back within 16 years, but the mean is 256 years, because some ways go through the deep sea. The exact mean is the carbon outside the air divided by the flow out of the air, 40,150/167 = 240 years.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- As much carbon comes into each pool as goes out, and the residence times are those worked by hand.
- Over 20 million years the mean stay in each pool is the pool divided by the flow, and the share e^(-1) of the stays is longer than that.
- With 2,000 atoms for 20,000 years each, the share of time in each pool is the share of the carbon in it.
- The mean time away from the air is 240.4 years, as worked by hand.
- 200,000 atoms from each pool are where the equations of the flows say after 1, 10, 100 and 1,000 years. The test compares the counts whose expected number is at least 100.

## Things to change

- Run `-years 1000`. In this short walk the atom is in the deep sea for 98 percent of the time and never enters a plant. One atom needs a long time to show the shares.
- Run `-seed 2`. The shares of the time change a little: 1.48 percent for air and 90.9 for the deep sea.
- Run `-plants 225`. With half the carbon in plants and the same flows, a stay in a plant is half as long, 1.99 years. The atom spends 0.50 percent of the time there, not 0.99.
- Run `-start deep`. The long walk has almost the same shares: the start is forgotten.

## What the model leaves out

A pool here is well mixed: an old atom and a new one have the same chance to leave. In a real forest a leaf lives for a year and a trunk for a century, and a part of the soil holds its carbon for thousands of years. The water of the deep sea is not mixed either. The flows never change with the seasons, the climate or the amount of carbon in the air. Rivers, rocks and the living things of the sea are missing.

The residence time of one atom is not the time for which extra carbon dioxide stays in the air. When an atom from the air goes into the sea, another one comes out. The extra amount falls much more slowly than the atoms change places.
