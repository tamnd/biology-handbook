# logistic

The simulation of F5, Chapter 4. A population grows to a limit. How does it get there, and how large is the error of a program that solves its equation?

## The model

    dN/dt = r N (1 - N/K)

With few cells each cell grows at the rate r. Near the limit K the growth stops. This equation has a closed solution:

    N(t) = K/(1 + (K/N0 - 1) exp(-r t))

So the program can compare three things. The first is the closed solution. The second is the rule of Runge and Kutta in `lib/ode`, which looks at the rate four times in each step. The third is straight steps, in which the rate at the start of a step holds for the whole step. A table that you fill by hand uses straight steps.

The numbers are made up and belong to no species: r = 0.5 for each hour, a limit of 1,000 cells and 10 cells at the start. There is no chance in the model, so there is no seed. The equation is from P.-F. Verhulst (1838).

## Run

```sh
cd sims
go run ./F5/logistic -out F5/logistic/out
```

Flags: `-r` (0.5), `-k` (1000), `-start` (10), `-hours` (24), `-step` (1, in hours) and `-out`. With no `-out`, the program prints one line.

## Output

- `curve.csv`: the closed solution at 241 points in time, with its rate, and growth with no limit from the same start.
- `steps.csv`: the closed solution and both rules after each step.
- `errors.csv`: the largest error of both rules for steps from 2 hours to 1/64 hour, each half of the one before, and how many times the error falls.
- `summary.json`: the main numbers.

With few cells the number doubles in 1.39 hours. Half of the limit is there after 9.19 hours, and there the rate is largest, 125 cells each hour. After 24 hours there are 999.4 cells. With steps of an hour, the largest error is 0.235 cells for the rule of Runge and Kutta and 189 cells for straight steps. Half the step makes the first error 16 times smaller and the second 2 times smaller, when the steps are short.

## Tests

The tests have no chance in them.

- The run agrees with the closed solution within 1e-5 of the limit for steps of 0.1/r, for five sets of numbers. One of them starts above the limit.
- The error of the rule of Runge and Kutta falls by 16 for half the step, and that of straight steps by 2, both within 3 percent from the fifth halving on.
- Worked by hand: the first straight step of an hour ends at 10 + 0.5 x 10 x 0.99 = 14.95 cells. Half of the limit is there after ln(99)/0.5 = 9.19 hours, with the rate 0.5 x 1000/4 = 125 cells each hour.
- The run goes up all the time and never passes the limit.
- Straight steps of 5 hours end in a cycle of four values, which the population does not have.

## Things to change

- Run `-step 0.5`. The largest error of the straight steps falls from 189 to 98 cells, and the other from 0.235 to 0.0175.
- Run `-step 5 -hours 200`. The straight steps jump over the limit and never come to rest. They repeat the values 1158, 701, 1225 and 536 for ever.
- Run `-start 2000`. The population falls to the limit from above.

## What the model leaves out

The number is a smooth quantity, so half a cell counts too, and chance has no part. `F5/birthdeath` has chance. All cells are alike and grow at once in the new medium, with no time to get used to it. The limit stays the same, and the population answers to its own size with no delay. The model says that growth slows, and does not say what runs out.
