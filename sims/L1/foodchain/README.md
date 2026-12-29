# foodchain

The simulation of L1, Chapter 15. Grass is eaten by insects, insects by birds, and birds by a hawk. How much of the energy that the grass built reaches the hawk, and where is the rest?

## The model

Step 1 is the plants, and they build the same amount of energy into their bodies each day. Each step above them eats the step below. A step loses each day one part in L of the energy that it holds, where L is the mean life of the energy in it, in days. Of what a step loses,

- the share e = 0.1 is built into the bodies of the next step;
- the share h = 0.3 is given off as heat by the next step, which uses it to live;
- the rest is dead matter: bodies that nobody eats, and dung.

All that the last step loses is dead matter. Decomposers use up the dead matter and give it off as heat. So the energy that the plants built is at each moment heat, dead matter or living stock.

When the chain is at rest, step n builds e^(n-1) of what the plants build. Each step holds what it builds in a day, times L.

The numbers are made up. The plants build 20,000 kJ on one square metre in a year. The mean lives are 365, 365, 1,095 and 3,650 days, and 1,095 days for dead matter. The ground is bare at the start. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./L1/foodchain -out L1/foodchain/out
```

Flags: `-made` (20000), `-efficiency` (0.1; one number, or one for each step above the plants, with commas), `-heat` (0.3), `-life` (365,365,1095,3650), `-dead` (1095), `-years` (100) and `-out`. The mean lives set the number of steps. With no `-out`, the program prints one line for each step and one for the books.

## Output

- `steps.csv`: what each step builds in the last year and what it holds, beside the values at rest.
- `books.csv`: where the energy is after each year.
- `days.csv`: the first ten days, one by one, to follow by hand.
- `efficiency.csv`: five steps with the efficiencies 0.05, 0.1, 0.15, 0.2 and 0.3.
- `summary.json`: the main numbers.

| Step | Builds in year 100, kJ | Percent of the plants | Holds, kJ |
| --- | --- | --- | --- |
| 1 | 20,000 | 100 | 20,000 |
| 2 | 2,000 | 10 | 2,000 |
| 3 | 200 | 1 | 600 |
| 4 | 20 | 0.1 | 200 |

In 100 years the plants build 2,000,000 kJ. The eaters give off 658,500 kJ of it as heat and the decomposers 1,278,680 kJ. In dead matter there are 40,020 kJ, and in living bodies 22,800 kJ. These four add up to 2,000,000.

## Tests

The tests have no chance in them.

- What the plants have built is heat, dead matter or living stock at the end of each day, within 1 part in 10^11. With powers of two the books agree to the last bit.
- At rest step n builds the product of the efficiencies below it and holds what it builds in a day times the mean life. As much energy leaves as heat each day as the plants build.
- The stock of the plants follows its closed form.
- Two days worked by hand.
- When the plants live for 3 days and the eaters for 60, the eaters hold more than the plants and still build less.

## Things to change

- Run `-efficiency 0.2`. Step 4 builds 160 kJ, eight times as much, because 2 x 2 x 2 is 8.
- Run `-efficiency 0.2 -life 3,60,365,1825 -made 5000`, a chain that begins with tiny plants of open water. They hold 41 kJ and their eaters 164 kJ, four times as much, but the eaters build one fifth of what the plants build. The stock can stand on its head and the flow cannot.
- Run `-years 5`. The chain is not at rest yet: step 4 builds 10.7 kJ in the last year, about half of its 20.
- Run `-efficiency 0.05,0.2,0.1`. The order of the shares does not matter for step 4: it builds 20 kJ again.

## What the model leaves out

Each step eats only the step below it. Real animals eat from more than one step, and many live on dead matter and are eaten themselves. The share that is passed on is the same each day and each year. In nature it differs from place to place and from step to step. No step can eat the one below it to nothing, because the eaters here do not change how fast their food is lost. The seasons are missing. The heat that the plants give off in their own living is not counted: the program starts with what they build.
