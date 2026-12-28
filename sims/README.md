# Simulations

The simulations of Biology 3.0 are Go programs in this module, `github.com/tamnd/biology-handbook/sims` (docs/plan/42-figures-and-code.md and 45-architecture.md). Each one is in `sims/<code>/<name>/` and has:

- `main.go`, a command that writes the data for the figures of the PDF (CSV and JSON) into an output folder;
- the model, in the same package, or in `sims/<code>/<name>/model/` when a moving figure of the site runs it (below);
- a test file that checks the program against a known result: an exact solution, a limit, a conserved total or a published number;
- a short `README.md`: what the program models, how to run it, what it writes and what the tests check.

The code uses the standard library and, when a program needs it, gonum. A random model takes one source of random numbers with a seed that the caller gives, so that each run with one seed gives the same result. A test of a random model says how many runs it makes and how far from the known result it may be.

Run the checks from the root of the handbook:

```sh
cd sims
gofmt -l .
go vet ./...
go test ./...
```

`scripts/ci.sh` runs the same steps. A chapter names a simulation in a `simulation` block with `sim=<name>` (docs/content-format.md), and `bhb check` (K003) checks that `sims/<code>/<name>/` has `main.go`, a test and a `README.md`. A figure program reads the output with `ph.read_table(path)` of the figure kit of bhb (docs/figures.md). Commit the output that a figure reads, and run the command again when the program changes, because the cache of the figures does not follow the data files.

The first pull request of each one adds a row here.

| Simulation | Chapter | Method | Tests |
| --- | --- | --- | --- |
| [`C1/crossing`](C1/crossing/README.md) | C1, 2 | random walk from wall to wall and from the centre of a ball to its surface | the time L²/(2nD) in 1, 2 and 3 dimensions |
| [`E1/drift-beads`](E1/drift-beads/README.md) | E1, 7 | Wright-Fisher draws of a neutral variant (`lib/wf`) | fixed in 20 percent of the runs from a share of 0.2; the variety falls by 1 - 1/n in each generation |
| [`E1/selection-ratio`](E1/selection-ratio/README.md) | E1, 5 | two clones with the relative fitness w, with no chance | the ratio is multiplied by exactly w in each generation, in fractions with no rounding |
| [`E1/luria-delbruck`](E1/luria-delbruck/README.md) | E1, 4 | mutations at random during growth, against mutations that the phage causes | the share with no mutant is e^(-m); the variance over the mean is far above 1, and 1 for the rival |
| [`E1/breeder`](E1/breeder/README.md) | E1, 6 | additive inheritance with truncation selection | the mean response is h2 times the selection differential |
| [`A1/coil`](A1/coil/README.md) | A1, 7 | a tube that turns and grows, from three numbers after Raup, with no chance | the distance from the axis is multiplied by W in each full turn, at each angle, within 1e-12; the turns of a flat shell touch at D = 1/W |
| [`A1/keytree`](A1/keytree/README.md) | A1, 2 | identification keys as trees of yes or no questions, by a rule, in all orders and by chance | no key has a longest path below the logarithm of N in base 2, rounded up, with every key tried for up to 8 species; halving reaches it |
| [`L5/beads`](L5/beads/README.md) | L5, 13 | mark and recapture with beads: the Chapman estimate, by chance and exactly | the mean of the estimate is exactly N when M + C is at least N, and below N by a known amount when it is less, in fractions for all jars of up to 30 beads |
| [`L5/effort`](L5/effort/README.md) | L5, 12 | kinds found against sightings, with equal and with unequal shares | S equally common kinds give S(1 - (1 - 1/S)^n), by every sequence of sightings |
| [`L5/songpicture`](L5/songpicture/README.md) | L5, 7 | a short Fourier transform of three made-up sounds, with no chance | a tone of 4 kHz is one line at 4 kHz; a whistle rises within half a row; a trill has twelve notes |
| [`F12/dough`](F12/dough/README.md) | F12, 1 | cells that double, with and without a limit of sugar, with no chance | 16 times as many after 8 hours; cells and sugar together stay the same; the exact curve of limited growth |
| [`F12/hundred`](F12/hundred/README.md) | F12, 14 | one hundred people with and without a medicine, and trials with two groups | from 4 to 3 in 100 is exactly one quarter less and 1 person in 100; the trials agree with the exact chance |
| [`F12/luck`](F12/luck/README.md) | F12, 16 | charms that do nothing, tested with 30 tosses each | 20 right calls or more come by luck 4.94 times in 100, counted in whole numbers |
| [`F12/bucket`](F12/bucket/README.md) | F12, 7 | young mosquitoes in a bucket that is emptied each week, with measured times | none leaves when they need 7 days or more; the share that leaves in the other cases follows an exact formula |

## Shared packages

A model that several volumes use is a package in `sims/lib/`, with its own tests. A simulation imports it and does not copy it. These packages are here:

| Package | What it holds | Tests |
| --- | --- | --- |
| `lib/ode` | rate equations: Runge-Kutta with a fixed step and with a step that adapts | the logistic curve, the order 4, the constant of Lotka and Volterra |
| `lib/walk` | random walks and diffusion | the mean square displacement 2nDt, the time to reach a distance |
| `lib/ssa` | reactions one event at a time, by the exact method of Gillespie | the Poisson and the binomial distribution, the master equation |
| `lib/wf` | the Wright-Fisher model: drift and selection of one allele | the chance of fixation, the loss of variety |
| `lib/grid` | diffusion and reaction on a grid, with a stable step | an exact solution on a line and on a square, the total, 2nDt |

The other packages of the plan are:

| Package | What it holds | First volumes |
| --- | --- | --- |
| `lib/kinetics` | rates of reactions and of enzymes | F5, M1 |
| `lib/popgen` | alleles in a population: drift, selection, mutation, migration | E2 |
| `lib/pop` | growth of populations, and predators with prey | L2 |
| `lib/epi` | the spread of an infection | H4, H9 |
| `lib/neuro` | the membrane of a nerve cell and its spikes | N1, N7 |
| `lib/seq` | alignment of sequences and trees | F6, G5, E3 |
| `lib/agents` | many agents with simple rules, on a grid or in space | D6, N20 |
| `lib/net` | networks of genes and of reactions | T1 |

## WebAssembly

A moving figure of the site can run a simulation in the page (docs/plan/42-figures-and-code.md). The model of that simulation is a package of its own, `sims/<code>/<name>/model/`, with the tests of the model, and `main.go` is a thin command over it. `sims/web/<code>/` is the bundle of a volume: a command for GOOS=js GOARCH=wasm that puts one object for each simulation on `globalThis.bhbSim`, with no fmt and no encoding/json. Its test builds the bundle as the site builds it, runs it in Node and checks each function against the model run natively, to 1e-12; the test is skipped with no `node` on PATH. The bundles are build output: bhb builds them for the site, and git does not keep `*.wasm`.

| Bundle | Simulations | Functions | Moving figures |
| --- | --- | --- | --- |

A moving figure names its bundle with `sim: <code>` in its `figure.yaml`, and `bhb check` runs the checks of the figure on the bundle in Node (docs/figures.md).
