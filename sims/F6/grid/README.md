# grid

The simulation of F6, Chapter 12. The Game of Life: one short rule for each square, and shapes that travel. A flag shows what goes wrong when the program changes the grid that it still reads.

## The model

The world is a grid of squares. A square lives or is empty, and it has up to eight neighbours. A living square lives on when 2 or 3 neighbours live. An empty square comes to life when 3 neighbours live. All other squares are empty in the next step. Outside the grid nothing lives. There is no chance in the rule.

All squares take the step at the same time. So the program reads the old grid and writes the answers into a new one. With `-in-place` it writes into the grid that it still reads. Then a square counts neighbours that have already changed.

The mathematician John Conway made this rule. It is a model of no real animal.

## Run

```sh
cd sims
go run ./F6/grid -out F6/grid/out
go run ./F6/grid -in-place
```

Flags: `-start` (glider), and it can be `blinker`, `block` or `random`; `-rows` (8) and `-columns` (8); `-steps` (4); `-in-place`, which turns the fault on; `-share` (30), how many squares of 100 live in a random start; `-seed` (20270101) for the random start; and `-out`. With no `-out`, the program prints the result and writes no file.

## Output

- `result.txt`: the worlds side by side, `#` for a living square. Of more than 10 steps the program draws the first world and the last one.
- `cells.csv`: each living square in each step.
- `counts.csv`: for each step, the living squares, the same number with the fault, and how many squares are wrong with the fault.
- `summary.json`: the main numbers.

The glider has five living squares. After 4 steps it has the same shape again, 1 row down and 1 column to the right. With the fault, 2 squares are wrong after the first step. After the second step a block of 4 squares is left, and it never moves.

## Tests

- The glider has its shape again after 4 steps, moved by one square in each direction, and after 40 steps it has moved by 10. In the steps between it has another shape.
- The glider, turned and in a mirror, flies to each of the four corners.
- Known shapes: a block stays, a blinker comes back after 2 steps, and a pulsar after 3.
- The rule has no better direction: first turn the world and then take the step, or the other way round, and the result is the same. The test tries 50 random worlds. With the fault the results differ in all 50.
- The right step does not change the grid that it reads, and the fault does.

## Things to change

- Run it with `-in-place`, and then with `-in-place -start blinker`. Both end as a block.
- Run it with `-steps 40`. The glider comes to the corner of the grid and ends there as a block, because nothing lives outside.
- Run it with `-start random -rows 20 -columns 30 -steps 20`. Of 167 living squares 70 are left.

## What the model leaves out

It leaves out nearly all of biology. No square eats, ages or has young, and each square knows only its eight neighbours. The model shows one thing: a pattern that nobody wrote into the rule can come out of it.
