# setpoint

The simulation of A2, Chapter 2. A steady load pushes a body away from its temperature at rest, and the body answers. How near to rest does it stay?

This is a teaching model with made-up numbers. It is no medical instrument, and it gives no advice about a fever, about heat or about cold.

## The model

The distance x from rest, in °C, changes at the rate

    dx/dt = load - leak x - gain x

- The load is steady. Hard work warms the body, and cold air cools it.
- The leak is the heat that flows out without any order from the body. It grows with the distance.
- The gain is the answer of the body for each °C of distance, such as sweat or shivering.

The program solves this equation with `lib/ode`. It holds the load until x no longer changes, and reads the distance that remains. Then it takes the load away and measures how long the way back takes. It does not use the two exact results, which the text proves:

- the distance that remains is load/(leak + gain), so more gain makes it smaller and never zero;
- after the load, the distance falls as e^(-(leak + gain) t), so half of it is gone after ln(2)/(leak + gain).

The numbers are made up and belong to no person. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./A2/setpoint -out A2/setpoint/out
```

Flags: `-rest` (37), the temperature at rest in °C; `-load` (2), in °C for each hour, below zero for a load that cools; `-leak` (0.5) and `-gain` (3.5), in °C for each hour and each °C from rest; `-on` (6) and `-off` (6), the hours with the load and after it, for `course.csv`; and `-out`. With no `-out`, the program only prints its result.

## Output

- `result.txt`: the text that the program prints.
- `course.csv`: the load and the temperature in time, with the answer and without it.
- `gains.csv`: for six gains, the distance that remains, the value of load/(leak + gain) and the minutes to half of the way back.
- `summary.json`: the main numbers.

| Gain | Distance that remains | Half of the way back |
| --- | --- | --- |
| 0 (no answer) | 4 °C | 83.2 minutes |
| 0.5 | 2 °C | 41.6 minutes |
| 1.5 | 1 °C | 20.8 minutes |
| 3.5 (standard) | 0.5 °C | 10.4 minutes |
| 7.5 | 0.25 °C | 5.2 minutes |
| 15.5 | 0.125 °C | 2.6 minutes |

In each row leak and gain together are twice those of the row above. So the distance is half as large, and the way back takes half the time.

## Tests

The tests have no chance in them.

- The distance that remains, found by waiting, is load/(leak + gain) within 1e-10 of its value, for 75 loops with loads that warm and that cool.
- Worked by hand: 2/(0.5 + 3.5) = 0.5 °C with the answer, and 2/0.5 = 4 °C without it.
- The gain is doubled nine times. Each time the distance is smaller, and it is never zero.
- The heat ledger: what the load brought in is what leaked out, what the answer took out and what is still there, within 1e-12.
- With no load, each quarter of an hour takes away the same share, from three starts. The time for half of the way is ln(2)/(leak + gain).
- The whole course agrees with the exact solution within 1e-8.

## Things to change

- Run `-gain 7`. The answer is twice as strong, and 0.267 °C remain. That is more than half of 0.5, because the leak did not change.
- Run `-load -2`. Cold air now cools the body, and it stays at 36.5 °C, as far below rest as it was above.
- Run `-leak 0.1`. A warm coat holds the heat in. With the answer 0.556 °C remain, and without it the body would be 20 °C too warm.

## What the model leaves out

The answer comes at once. A real sensor and a real answer need time, and a strong answer that comes late can swing to and fro. The answer has no limit here, but a body can make only so much sweat. The whole body has one temperature, and real skin is cooler than the inside. The temperature at rest stays the same, although in a real body it moves with the time of day and in a fever. Some loops of the body also add up the error over time, and such a loop can bring it to zero under a steady load. The mathematics holds for this model, and whether a body follows it is a question for measurements.
