# predprey

The simulation of F5, Chapter 9. Hunters live on prey. Why do both numbers go up and down, and what does fishing do to them?

## The model

With x prey and y hunters:

    dx/dt = a x - b x y      the prey grow, and hunters eat them
    dy/dt = d x y - c y      the hunters grow on the prey, and die

These are the equations of Lotka and Volterra. Both numbers go round for ever, and along each round one quantity stays the same:

    V = d x - c ln x + b y - a ln y

The program solves the equations with the rule of Runge and Kutta in `lib/ode` and does not use V. So the change of V shows the error of the method. The means over one round are c/d prey and a/b hunters, the level at rest, for a round of any size.

Fishing takes both species at one rate e for each head. Then a becomes a - e, and c becomes c + e. The prey gain on average, and the hunters lose. This is the result of Volterra.

The numbers are made up and belong to no species: a = 1, b = 0.02, c = 0.5 and d = 0.001, with years as the unit of time. The start is 1,000 prey and 50 hunters. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./F5/predprey -out F5/predprey/out
```

Flags: `-a` (1), `-b` (0.02), `-c` (0.5), `-d` (0.001), `-prey` (1000), `-hunters` (50), `-fishing` (0), `-years` (40), `-step` (0.02, in years) and `-out`. With no `-out`, the program prints one line.

## Output

- `course.csv`: both numbers and V in time.
- `loops.csv`: three rounds in the plane of the two numbers, from 1.2, 2 and 4 times the prey at rest.
- `drift.csv`: the largest change of V for steps from 0.4 to 0.0125 years, each half of the one before.
- `fishing.csv`: the mean of both species and the time of a round for six rates of fishing.
- `summary.json`: the main numbers.

One round takes 9.23 years. The prey go from 203 to 1,000 and the hunters from 27 to 83. The hunters reach their peak 1.69 years after the prey. The means over a round are 500 prey and 50 hunters. In 40 years V changes by at most 3.6e-10, and its value is -5.37. With fishing at the rate 0.2 the means are 700 prey and 40 hunters.

## Tests

The tests have no chance in them.

- V stays constant within 1e-8 in 100 years with steps of 0.01 years, for three starts. Half the step makes its change at least 14 times smaller.
- Worked by hand: 500 prey and 50 hunters do not change. At 1,000 prey and 50 hunters the prey stand still, and the hunters gain 25 each year.
- The means over one round are c/d and a/b within 1e-6, for four rounds and three rates of fishing.
- A round closes within 1e-6. A tiny round takes 2 pi/sqrt(a c) = 8.89 years, and larger rounds take longer.

## Things to change

- Run `-fishing 0.2`. The mean of the prey goes up from 500 to 700, and that of the hunters goes down from 50 to 40.
- Run `-prey 3000`. The round is much larger and takes 12.67 years. The prey fall to 7.5 and the hunters to 4.0, and the means stay at 500 and 50.
- Run `-step 0.5 -years 400`. The step is too long: V now changes by 0.003.

## What the model leaves out

The prey have no limit of their own, and a hunter eats twice as much when there are twice as many prey. With a limit for the prey, the numbers come to rest. With hunters that get full as well, they may settle on one round. Here any push moves them to a new round, and nothing brings them back. The numbers are smooth, so 4 hunters never become 0 by bad luck. There are no seasons, no ages, no places to hide and no third species.
