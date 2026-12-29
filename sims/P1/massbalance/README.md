# massbalance

The simulation of P1, Chapter 1. A dry bean seed of 0.4 g becomes a plant with many grams of dry matter. Where does this mass come from, and what goes back to the air?

## The model

All dry matter is counted as sugar units, CH2O. The leaves make one unit from one molecule of carbon dioxide and one of water, and set free one molecule of oxygen. Respiration is the same step backwards. With the round masses 12, 1 and 16 for carbon, hydrogen and oxygen:

CO2 + H2O → CH2O + O2, by mass 44 g + 18 g = 30 g + 32 g

The program goes hour by hour and counts whole molecules, in nanomoles. The masses are whole numbers of nanograms, so the account of a day closes with no rounding.

- **The seed.** One tenth of the seed is living tissue. The rest is stores, which move into the free sugar evenly over the first 10 days.
- **The leaves.** They open after 8 days, and half of the tissue is leaf. One gram of leaf has 0.025 m², and the plant covers 0.05 m² of ground. A layer of leaves takes a part of the light away from the next one, as exp(-0.7 L) for L layers.
- **Upkeep.** All tissue uses sugar in each hour, by day and by night: 0.02 g for each gram in a day.
- **Growth.** One twentieth of the free sugar goes into growth in each hour. Three quarters of it become tissue, and one quarter is respired.

The numbers of the bean are round and made up. They give a plant of a size that is possible, and they do not describe one variety.

## Run

```sh
cd sims
go run ./P1/massbalance -out P1/massbalance/out
```

Flags: `-days` (60); `-light` (12), the hours of light in a day, an even number; `-seed` (0.4), the dry mass of the seed in g; `-rate` (15), the carbon dioxide that a leaf takes in full light, in µmol for each m² and second; `-upkeep` (0.02), the sugar for the upkeep of one g of tissue in a day, in g; and `-out`. With no `-out`, the program prints the account in a few lines. A plant with no sugar left for its upkeep has starved, and the account ends on that day.

## Output

- `daily.csv`: one row for each day. It has the carbon dioxide and water that go in, and the sugar and oxygen that the leaves make. Then come the sugar that is respired in light and in the dark, the carbon dioxide and water that go back, and the oxygen that is used. The last columns are the dry mass at the end of the day and the gap in ng.
- `hourly.csv`: the carbon dioxide in and back in each hour of day 30, or of the last day when the run is shorter.
- `summary.json`: the totals.

The account of the 60 days:

| | Sugar | Carbon dioxide | Water | Oxygen |
| --- | --- | --- | --- | --- |
| The leaves | make 43.15 g | take 63.28 g | take 25.89 g | set free 46.02 g |
| Respiration | uses 17.79 g | gives 26.09 g | gives 10.67 g | uses 18.97 g |

The difference of the two sugar numbers is 25.36 g. With the 0.4 g of the seed, the plant has 25.76 g of dry matter. Respiration uses 41 percent of the sugar that the leaves make, and 48 percent of this respiration is in the dark. The plant is lightest after day 8, with 0.319 g, because until then it lives on the seed. On day 30, carbon dioxide goes in at 89 to 92 mg in each hour of light, and 11 to 19 mg go back in each of the 24 hours.

## Tests

The model has no chance in it, so each test makes one run for each case.

- One mole of each molecule has 44, 18, 30 and 32 g, and each kind of atom is on both sides of the rule.
- The account of each day closes to 0 ng, for 230 days of six plants. The flows come from the two reactions, and the gain comes from the stores, the free sugar and the tissue. Each day starts with what the last one left.
- A missing sugar unit of one nanomole shows as a gap, so the check above can fail.
- Worked by hand: a seed of 1 g in the dark with no upkeep becomes 0.775 g of dry matter and gives 0.33 g of carbon dioxide. The program gives 0.775002 g and 0.329997 g, and the limit is 0.0001 g.
- Worked by hand: 1 mg of tissue takes 0.675 µmol of carbon dioxide in an hour of light, and a closed cover of leaves takes 3,857 µmol.
- The plant gets lighter on each day before the leaves open and on each day in the dark. Respiration goes on in each hour, and no sugar is made in the dark.
- The files in `out/` are the output of the program, byte for byte.

## Things to change

- `-light 0`: the plant never gets heavier, and it starves on day 12 with 0.281 g.
- `-light 8` and `-light 16`: 12.3 g and 39 g.
- `-rate 3`: weak light. The plant has 0.814 g after 60 days.
- `-upkeep 0.04`: 19.2 g. Upkeep that costs twice as much takes away one quarter of the plant.

## What the model leaves out

Minerals are left out, and so are protein and fat, which cost more sugar than starch does. Far more water goes through the plant from the soil to the air than the account shows: the program counts only the water that becomes sugar and the water that respiration gives back. No leaf falls, there are no flowers and no pods, and the parts of the plant keep the same shares. Each day has the same light and warmth. The leaves make sugar at one steady rate in light, and the rate of respiration does not depend on the temperature. The numbers are made up, so use the model for the way of the account and not as data about beans.
