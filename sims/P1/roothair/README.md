# roothair

The simulation of P1, Chapter 5. A nutrient such as phosphate moves through still soil by diffusion. How long does it take to reach the root, and what do root hairs change?

## The model

The soil is cut into thin boxes, and nutrient goes from box to box by the law of Fick. The surface of the root takes up all that arrives. All amounts are shares of what the soil holds at the start. The program has two modes.

**distance.** A flat layer of soil lies on the root. The program measures the time until half of the nutrient of the layer has arrived, for layers of 1, 2, 5 and 10 times a distance. The exact time is 0.1967 L²/D for a layer of thickness L and a diffusion coefficient D. A box is one twentieth of the nearest distance wide in all four layers.

**root.** A round root stands in soil, one time bare and one time with root hairs. The boxes are rings around it. In the rings that the hairs reach, each hair is a thin cylinder that takes nutrient from its own share of the soil. With N hairs on each mm of root, the share at the distance r from the middle of the root has the radius s = √(2r/N). A hair of radius a then takes the part 2D / (s² (ln(s/a) − 3/4)) of the nutrient in its share in each day.

The numbers for the root:

| Number | Value | Where it comes from |
| --- | --- | --- |
| diffusion coefficient of phosphate in soil | 0.00864 mm² in a day, which is 1 × 10⁻⁹ cm² in a second | Brown and others (2013) |
| radius of a bean root | 0.145 mm | Leitner and others (2010), Table 2 |
| root hairs | 49 on each mm of root | the same table, 490 on each cm |
| radius of a hair | 0.005 mm | the same table |
| length of a hair | 0.5 mm | a round number; Jochua and others found 0.19 to 0.78 mm in common bean |
| time | 5 days | the life of a hair in Brown and others (2013), for barley |

## Run

```sh
cd sims
go run ./P1/roothair -out P1/roothair/out
```

Flags: `-mode` (both), or distance, or root; `-d` (0.00864), the diffusion coefficient in mm² for each day; `-distance` (0.1), the nearest distance in mm; `-days` (5); `-radius` (0.145), `-hairs` (49), `-length` (0.5) and `-hairradius` (0.005) for the root; and `-out`. With no `-out`, the program prints a few lines.

## Output

- `distance.csv`: for each distance the time to half in days, the exact time, and the ratio to the first one.
- `profile.csv`: the share of the nutrient that is left at each distance from the root after the last day, with and without hairs.
- `taken.csv`: the nutrient that the root has taken, at 50 equal steps of time, as cm³ of emptied soil for each metre of root.
- `summary.json`: the main numbers.

| Distance | Time to half |
| --- | --- |
| 0.1 mm | 5.47 hours |
| 0.2 mm | 21.9 hours |
| 0.5 mm | 5.69 days |
| 1 mm | 22.8 days |

Ten times the distance takes 99.94 times as long. The exact ratio is 100, and the rest is the error of the boxes in the nearest layer.

After 5 days a metre of bare root has taken the nutrient of 0.329 cm³ of soil. With hairs it is 1.23 cm³. Half of the nutrient is gone at 0.13 mm from the bare root, and at 0.47 mm from the root with hairs. The hairs give the root 1.84 times the surface and 3.73 times the nutrient. The gain is larger than the surface says, because the hairs stand in soil that the bare root cannot empty in this time.

## Tests

The model has no chance in it, so each test makes one run for each case.

- Ten times the distance takes one hundred times as long, for three diffusion coefficients, within 5 parts in 1,000. The boxes have the same width in the two runs, so the far layer has ten times as many of them. Each time agrees with the exact one within the same limit.
- What is left and what was taken add up to the start, within 1 part in 10¹¹, for the flat layer and the root with and without hairs. No box goes below zero or above its start.
- The bare root agrees with the exact solution for a cylinder in soil without end, from the series of Carslaw and Jaeger for short times, within 5 parts in 1,000.
- The rule for the hairs agrees with a simulation of one hair in its own cylinder of soil, at the foot, the middle and the tip of the hairs. The limit is 5 percent, and the largest difference is 3.9 percent.
- Longer hairs and denser hairs take more, and hairs of the length zero change nothing.
- Rings of half the width change the result by less than 5 parts in 1,000.
- The files in `out/` are the output of the program, byte for byte.

## Things to change

- `-mode root -length 0.2`: 1.63 times the nutrient. With `-length 0.8` it is 6.38 times.
- `-mode root -hairs 98`: twice as many hairs take 1.58 cm³ in place of 1.23. They share the same soil, so the nutrient does not double.
- `-mode root -d 0.0864`: a nutrient that moves ten times as fast. The hairs then give 2.34 times the nutrient.
- `-mode distance -d 86.4`: 1 × 10⁻⁵ cm² in a second, of the size for small molecules in water. The distance of 1 mm takes 3.28 minutes.

## What the model leaves out

Water flows to the root when the leaves lose water, and it carries nutrient along. Here nothing flows. The surface takes up all that arrives, and a real one has a limit. Root and hairs are there from the start and do not grow. No other root is near, the soil is the same on all sides, and its minerals set free no new nutrient. The space that the hairs fill is not taken away from the soil. The fungi that live with most roots reach much further than hairs do, and they are not here.

## Sources

- D. Leitner and others, A dynamic model of nutrient uptake by root hairs, *New Phytologist* 185 (2010), 792 to 802.
- L. K. Brown and others, A conceptual model of root hair ideotypes for future agricultural environments, *Annals of Botany* 112 (2013), 317 to 330.
- C. Jochua, J. Burridge, S. Beebe and J. Lynch, a poster of the Dry Grain Pulses programme on the root hairs of common bean: <http://crsps.net/wp-content/downloads/Dry%20Grain%20Pulses/Inventoried%2010.1.13/4-2012-5-787.pdf>.
- H. S. Carslaw and J. C. Jaeger, *Conduction of Heat in Solids*, for the series in the test.
