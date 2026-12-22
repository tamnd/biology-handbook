# crossing

How long does a molecule need to cross a cell? The program lets molecules walk at random until they have gone a given distance, counts the steps, and compares the mean time with the law t = L²/(2nD). It is the simulation of C1, Chapter 2.

## The model

A molecule goes one step at each tick, along one axis, forward or back, and each direction has the same chance (package `sims/lib/walk`). There are two questions for each cell of the size L.

- **From wall to wall.** The molecule starts at a flat wall that turns it back, and stops at the wall opposite, at the distance L. This is a walk in 1 dimension, and the law gives L²/(2D).
- **From the centre to the surface.** The cell is a ball of the diameter L. The molecule starts at the centre and stops when it is L/2 away. This is a walk in 3 dimensions, and the law gives (L/2)²/(6D), which is 12 times shorter.

The walk itself has no units. A walk of 40 steps across stands for each cell: only the length and the time of one step differ. So the program walks one time for each question and turns the result into seconds for each cell and molecule. All rows of `cells.csv` then share one error by chance.

**What the model leaves out.** The molecule is a point. The inside of the cell is still and the same everywhere: no membranes, no obstacles, no binding, no streaming and no motors. D is the same at each place and over each distance. A real cell of the size of an egg stirs its contents, so the times for large cells say what diffusion alone would need, and not what the cell does.

## Run

```sh
cd sims
go run ./C1/crossing -out C1/crossing/out
```

Flags: `-seed` (20270101), `-walkers` (4000 molecules for each point), `-r` (40 steps from start to end) and `-out` (the output folder). With no `-out`, the program prints the table of the cells.

## Output

- `law.csv`: for 1, 2 and 3 dimensions and the distances 4 to 64 steps: the mean number of steps with its standard error, the mean square of the distance at the end, their ratio (the law says 1), the median, and the number of steps that 5 per cent of the molecules exceed.
- `cells.csv`: for each cell and molecule: the time of the law, the time of the simulation and its standard error, in seconds, for both questions.
- `msd.csv`: the mean square displacement after 0 to 200 steps, beside the law.
- `summary.json`: the ratios, the slope of the line through log(steps) against log(distance), and the two cells of the text by the law: a protein with D = 10 µm²/s needs 0.42 s to the surface of a cell of radius 5 µm and 4167 s, more than an hour, for a radius of 500 µm.

In 2 and 3 dimensions a molecule on a grid steps a little over the line. The ratio takes the distance that it reached, and not the distance that was asked for.

`out/` has the output of the command above:

- The time from wall to wall is 1.020 ± 0.013 times that of the law, and the time from the centre to the surface 1.001 ± 0.010 times (4000 molecules each; the number after ± is one standard error).
- The slope of log(steps) against log(distance) is 2.00 in 1, 2 and 3 dimensions: ten times the length takes a hundred times as long.
- By the law, with D = 7.7 µm²/s, GFP goes along *E. coli* (2 µm) in 0.26 s. With D = 27 µm²/s it goes across a HeLa cell (20 µm) in 7.4 s, across a human egg (120 µm) in 267 s, and across a frog oocyte (1300 µm) in 31,300 s, almost 9 hours.
- The mean hides much. From wall to wall over 64 steps, half of the molecules need less than about three quarters of the mean, and 5 per cent need more than 2.6 times the mean.

## The numbers that go in

Each D holds for one molecule in one medium. A value for water is not a value for a cell.

| Molecule | Medium | D (µm²/s) | Source |
| --- | --- | --- | --- |
| Oxygen | water, room temperature | 2000 | Kihara et al. 2014, [doi:10.1016/j.bpj.2014.03.031](https://doi.org/10.1016/j.bpj.2014.03.031), by [BNID 114984](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=114984) |
| Glucose | water, 25 °C | 673 | Koch 1996, Annu. Rev. Microbiol. 50, 317, by [BNID 109504](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109504). [BNID 104089](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=104089) gives 600 |
| GFP (S65T) | salt water | 87 | Swaminathan et al. 1997, [doi:10.1016/S0006-3495(97)78835-0](https://doi.org/10.1016/S0006-3495(97)78835-0) |
| GFP (S65T) | cytoplasm of CHO cells (hamster) | 27 | The same paper: 3.2 times slower than in water, so 87/3.2 |
| GFP | cytoplasm of *E. coli* DH5α | 7.7 ± 2.5 | Elowitz et al. 1999, [doi:10.1128/JB.181.1.197-203.1999](https://doi.org/10.1128/JB.181.1.197-203.1999) |

| Cell | Size (µm) | Source |
| --- | --- | --- |
| *E. coli*, width and length | 1 and 2 | [BNID 101788](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101788) and [Cell Biology by the Numbers](https://book.bionumbers.org/how-big-is-an-e-coli-cell-and-what-is-its-mass/). Both change with the growth rate |
| Budding yeast, haploid | 4 | [Cell Biology by the Numbers](https://book.bionumbers.org/how-big-is-a-budding-yeast-cell/) |
| Human red cell, diameter | 7.8 | Fabry 1981, by [BNID 100509](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100509): 7.81 ± 0.63. It is a disc, much thinner than it is wide |
| HeLa cell in a layer | 20 | [Cell Biology by the Numbers](https://book.bionumbers.org/how-big-is-a-human-cell/) |
| Human egg | 120 | The same page |
| Oocyte of *Xenopus laevis*, full-grown | 1300 | Wallace et al. 1981, by [BNID 101663](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101663): 1200 to 1300 |

The papers of Swaminathan and Elowitz were read in their abstracts, and the papers behind a BNID through the page of BioNumbers. A row pairs each cell with each molecule, also where nobody measured that pair: GFP in the cytoplasm of *E. coli* across a human egg is a calculation, not an observation.

## Tests

`go test ./C1/crossing`. The seeds are fixed, and the limit is 4 standard errors: with a new seed, a correct program fails one check with a chance of about 1 in 16,000.

- The ratio of the simulation to the law is 1 in 1, 2 and 3 dimensions, for distances of 5, 20 and 40 steps.
- Two times the length takes four times as long.
- The spread of the times from wall to wall is 0.816 of the mean, within 0.05. The exact value for many steps is √(2/3).
- The table agrees with numbers worked out by hand, and the time from the centre is 1/12 of the time from wall to wall.
- The command writes the files in `out/`, byte for byte.

## Change it

- Make the cell 10 times as large (add a row to `cells`). The time grows 100 times.
- Give the molecule a pull: in `walk.Step`, let it go forward a little more often. For a long way the time then grows as the length, and not as its square. This is why large cells use motors and streaming.
- Look at the slowest molecules in `law.csv` in place of the mean. How long must a cell wait until 95 of 100 molecules have arrived?
