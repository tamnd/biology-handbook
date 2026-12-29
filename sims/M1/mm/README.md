# mm

The simulation of M1, Chapter 11. An enzyme binds its substrate, and the complex makes the product. How do the four amounts change in time, and when is the law of Michaelis and Menten right?

## The model

    E + S <-> ES -> E + P

The rate of each step is its constant times the amounts of what goes in: k1 [E][S] for the binding, kback [ES] for the way back and kcat [ES] for the step to the product. At the start nothing is bound. The program solves the four equations with the rule of Runge and Kutta in `lib/ode`. It picks a step of a tenth of the time in which the complex can answer. It does not use the law.

The law of Michaelis and Menten follows when the amount of the complex hardly changes: the rate is Vmax [S]/(Km + [S]), with Vmax = kcat times the total enzyme and Km = (kback + kcat)/k1.

The numbers are made up and belong to no enzyme: k1 = 1 for each µM and second, kback = 15 and kcat = 5 for each second, 1 µM of enzyme and 100 µM of substrate. So Km is 20 µM and Vmax is 5 µM/s. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./M1/mm -out M1/mm/out
```

Flags: `-k1` (1), `-kback` (15), `-kcat` (5), `-enzyme` (1), `-substrate` (100), `-seconds` (60) and `-out`. With no `-out`, the program prints one line.

## Output

Amounts are in µM and times in seconds.

- `course.csv`: the free enzyme, the free substrate, the complex and the product at 301 points in time, with the rate and the rate of the law for the free substrate of this moment.
- `start.csv`: the same for the first 0.1 seconds, while the complex forms.
- `rates.csv`: the rate at the peak of the complex, as a share of Vmax, for eight amounts of substrate from 0.1 to 16 Km. The columns are the law, the enzyme of the run, and as much enzyme as Km.
- `summary.json`: the main numbers.

The complex reaches its peak after 0.08 seconds. Then the full equations give 4.16 µM/s, and the law gives 4.17. Half of the product is there after 12.8 seconds. With 20 µM of enzyme and 20 µM of substrate the rate is only 35 percent of Vmax, and the law says 50 percent. So much substrate is bound that the free substrate is far below what was put in.

## Tests

The tests have no chance in them.

- The total enzyme stays the same, and so does the total of substrate, complex and product. For five sets of constants and up to 100,000 steps, the drift is at most 1e-11 of the total, which is rounding error.
- Worked by hand: Km = (15 + 5)/1 = 20 µM and Vmax = 5 µM/s. At 20 µM of substrate the rate is half of Vmax, 2.5 µM/s.
- When the complex stops growing, the law is right for the free substrate of this moment, for each amount of enzyme, within 1e-3. With little enzyme it is also right for the substrate that was put in.
- With little enzyme the whole course follows the exact solution of the law: the substrate falls from s0 to s in the time (s0 - s + Km ln(s0/s))/Vmax. In 3,000 seconds the two times differ by less than 1/kcat = 0.2 seconds, the time that belongs to the substrate held by the complex.
- Half the step changes the course by less than 1e-6 of the substrate.

## Things to change

- Run `-substrate 20`. The substrate equals Km, and the rate is 2.45 µM/s, almost half of Vmax.
- Run `-enzyme 2`. Vmax doubles to 10 µM/s, and Km stays at 20 µM.
- Run `-enzyme 20 -substrate 20`. The law promises 50 µM/s, and the full equations give 35.1.

## What the model leaves out

The step to the product goes one way only. In a real reaction the product can go back, and many products block the enzyme. The enzyme never tires, and the temperature and the pH do not change. A real enzyme has more steps than two. The amounts are so large that chance does not count: with a few molecules in a cell the numbers jump, as in `lib/ssa`.
