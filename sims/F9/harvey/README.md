# harvey

The simulation of F9, Chapter 2. How much blood does a heart send out in one hour? William Harvey made this sum in 1628, and the program makes it again.

## The model

Two numbers go in: the strokes of the heart in one minute and the blood of one stroke. The program multiplies them, and gives the litres of one minute, one hour and one day. Beside them it puts the blood that a body holds and the food and drink of a day. There is no chance in this program.

The first numbers are round values of today for a heart at rest: 70 strokes a minute, 70 mL at each stroke, and 5 L of blood in the body. The 3 L of food and drink are a round number that we chose. Harvey's own numbers were lower. The program makes four of his sums too, with 1,000 strokes in half an hour and with his units.

The program is a sum and no test of health. It says nothing about the heart of a person.

## Run

```sh
cd sims
go run ./F9/harvey -out F9/harvey/out
```

Flags, the numbers that you may change: `-strokes` (70), in one minute; `-stroke` (70), the millilitres of one stroke; `-blood` (5), the litres that the body holds; `-food` (3), the litres of food and drink in a day; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the sums in words.
- `flow.csv`: the litres after each minute of one hour, for a figure.
- `harvey1628.csv`: four sums of Harvey in pounds and ounces.
- `summary.json`: the main numbers.

| Time | Strokes | Litres | Times the blood of the body |
| --- | --- | --- | --- |
| 1 minute | 70 | 4.9 | 1.0 |
| 1 hour | 4,200 | 294 | 58.8 |
| 1 day | 100,800 | 7,056 | 1411.2 |

As much blood as the body holds goes through the heart in 61 seconds. With only 1.19 mL at each stroke, it would still go through in one hour.

## Tests

- 70 strokes a minute of 70 mL are exactly 294 L in one hour.
- The four sums of Harvey agree with those that he printed: 10 pounds 5 ounces, 20 pounds 10 ounces, 41 pounds 8 ounces, and 83 pounds 4 ounces. They were read in the English of Robert Willis (1847).
- Half the blood at twice as many strokes gives the same flow, and 60 minutes together give one hour.
- The program does not draw Harvey's conclusion when the numbers do not support it.

## Things to change

- Run it with `-stroke 3.7`. This is about one drachm, Harvey's smallest stroke of these four. The heart still sends out 15.54 L in one hour, 3.1 times the blood of the body.
- Run it with `-stroke 1`. Now one hour gives 4.2 L, less than the 5 L of the body. One day still gives 100.8 L, far more than the food.

## What the model leaves out

The heart makes the same stroke each time. A real heart sends out more blood in a person who moves, and the values differ from person to person. The program counts the left side of the heart only. The right side sends the same blood through the lungs. The sum shows that the blood must come back. It does not show the way that it takes.
