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
| [`F5/logistic`](F5/logistic/README.md) | F5, 4 | growth to a limit: the closed solution, Runge-Kutta (`lib/ode`) and straight steps | the closed solution within 1e-5 of the limit; the errors fall by 16 and by 2 for half the step |
| [`F5/predprey`](F5/predprey/README.md) | F5, 9 | the equations of Lotka and Volterra (`lib/ode`), with fishing | the constant V within 1e-8 in 100 years; the means over a round are c/d and a/b |
| [`F5/outbreak`](F5/outbreak/README.md) | F5, 10 | susceptible, infected and recovered people (`lib/ode`), with no chance | the final share z = 1 - e^(-R0 z), and the peak where the susceptible share is 1/R0 |
| [`F5/birthdeath`](F5/birthdeath/README.md) | F5, 12 | molecules made and lost one at a time in many cells (`lib/ssa`) | the mean and the variance are both k/g, over 100 seeds |
| [`F5/front`](F5/front/README.md) | F5, 13 | diffusion and logistic growth on a line (`lib/grid`) | the speed comes close to 2 sqrt(rD) from below, and the gap is 3/(4rt) of it |
| [`F5/trade`](F5/trade/README.md) | F5, 14 | colonies of cells that divide and die (`lib/ssa`), and a fit of both rates | the means fix b - d only, for 101 pairs of rates; the variances give b + d |
| [`L1/quadrat`](L1/quadrat/README.md) | L1, 1 | squares thrown on plants that stand at random, in families or evenly | the variance over the mean is 1 for plants at random, and has its exact value for the other two fields |
| [`L1/crowd`](L1/crowd/README.md) | L1, 7 | births and deaths with crowding in many ponds, one event at a time (`lib/ssa`) | the growth is fastest at half of the limit, where it is r K/4; empty ponds as the master equation says |
| [`L1/lottery`](L1/lottery/README.md) | L1, 13 | trees that die and are replaced by lot, with no differences between species | all 243 forests of 5 trees in fractions; the chance that two trees differ falls by 1 - 2/(J (J - 1)) at each death |
| [`L1/foodchain`](L1/foodchain/README.md) | L1, 15 | energy that goes up a chain of eaters, day by day, with no chance | step n builds e^(n-1) of what the plants build; plants = heat + dead matter + living stock on each day |
| [`L1/carbonatom`](L1/carbonatom/README.md) | L1, 16 | one carbon atom that goes from pool to pool, with measured pools and flows | the mean stay is the pool over the flow; the share of time in a pool is its share of the carbon |
| [`E4/decay-clock`](E4/decay-clock/README.md) | E4, 1 | parent atoms that decay one by one, and the age that the atoms give | equal numbers of parent and daughter give exactly one half-life; the spread for small crystals has its exact value |
| [`E4/strip-scale`](E4/strip-scale/README.md) | E4, 1 | ages turned into places on a paper strip, with no chance | 300,000 years are 0.66 mm on ten metres, in fractions 150/227; equal times have equal lengths |
| [`E4/last-fossil`](E4/last-fossil/README.md) | E4, 14 | finds at random in the true range of species that all end on one day | the mean gap is L/(n + 1), also with every way to put the finds into cells; the last finds fade out as the exact curve says |
| [`E4/sampling-curve`](E4/sampling-curve/README.md) | E4, 16 | fossils drawn from two worlds that do not change | the mean count is the sum of 1 - (1 - p)^n, by every sequence of draws; it never falls and never passes S; equal samples give the right order when raw counts do not |
| [`P1/massbalance`](P1/massbalance/README.md) | P1, 1 | whole molecules in and out of a growing bean, hour by hour, with respiration and with no chance | 44 g of carbon dioxide and 18 g of water give 30 g of sugar units and 32 g of oxygen; the account of each day closes to 0 ng |
| [`P1/vogel`](P1/vogel/README.md) | P1, 4 | seeds at a fixed angle and at the square root of their number, after Vogel | with the golden angle the numbers of nearest neighbours differ by Fibonacci numbers up to 5,000 seeds; p/q of a turn gives q straight rows |
| [`P1/roothair`](P1/roothair/README.md) | P1, 5 | diffusion through flat soil and through rings around a root, with root hairs as a sink | ten times the distance takes one hundred times as long; a bare root agrees with the exact solution, and the rule for the hairs with a simulation of one hair |
| [`M1/titrate`](M1/titrate/README.md) | M1, 2 | the charge of each group of a peptide against pH, with no chance | glycine with the pKa values 2.34 and 9.60 has its isoelectric point at 5.97; the sum over all 64 states of a peptide |
| [`M1/helix`](M1/helix/README.md) | M1, 4 | the atoms of one residue, turned and moved again and again, with no chance | 3.6 residues of 1.5 Å give a pitch of 5.4 Å; bonds and hydrogen bonds as in a helix of myoglobin |
| [`M1/bind`](M1/bind/README.md) | M1, 8 | the exact quadratic equation of binding, with no chance | with little protein the curve is a hyperbola with its half point at Kd; one root between zero and the smaller total |
| [`M1/mwc`](M1/mwc/README.md) | M1, 9 | the two-state model of Monod, Wyman and Changeux, with no chance | a hyperbola when the tense state is absent; the Hill slope is never above the number of sites |
| [`M1/mm`](M1/mm/README.md) | M1, 11 | enzyme, substrate, complex and product in time (`lib/ode`), with no chance | total enzyme, and substrate with complex and product, stay the same to 1e-11; the exact course of the law with little enzyme |
| [`F6/codons`](F6/codons/README.md) | F6, 8 | reads a gene of phage lambda in groups of three letters, both strands and all shifts (`lib/seq`) | 64 codons are 61 for amino acids and 3 stops; the protein is the known one; the reverse complement taken twice gives the strand back |
| [`F6/frames`](F6/frames/README.md) | F6, 8 | open frames in random DNA (`lib/seq`) | 64/3 = 21.3 codons up to and with the first stop; the number of open frames follows an exact formula, checked against all rows of three codons |
| [`F6/bootstrap`](F6/bootstrap/README.md) | F6, 11 | resamples of a sample of ten penguins, drawn with putting back | the variance of the mean is exactly s²/n over all n^n resamples of small samples, in whole numbers |
| [`F6/drift`](F6/drift/README.md) | F6, 12 | one agent for each copy of a gene, and each copy knows its founder | the mean share stays; the variant is fixed with a chance equal to its share at the start; each founder wins equally often |
| [`F6/grid`](F6/grid/README.md) | F6, 12 | the Game of Life, with a flag for the fault of a grid that is changed in place | a glider has its shape again after 4 steps, moved by one square in each direction; no direction is better than another, and the fault breaks this |
| [`F9/harvey`](F9/harvey/README.md) | F9, 2 | Harvey's sum of the blood that a heart sends out, with no chance | 70 strokes a minute of 70 mL are 294 L in one hour; four sums that Harvey printed in 1628 |
| [`F9/toogood`](F9/toogood/README.md) | F9, 7 | gardeners who count a fixed number of peas, and gardeners who stop when the ratio looks right | the mean of X2 is k - 1 within 1e-12, by every sequence of up to 6 seeds; the mean for those who stop agrees with an exact sum over all cases and is smaller |
| [`F9/boston`](F9/boston/README.md) | F9, 12 | the 850 deaths of Boston in 1721 dealt at random to 6,039 people | a group of 280 has 39.41 deaths in the mean, with the spread of the hypergeometric distribution |
| [`F9/priority`](F9/priority/README.md) | F9, 14 | equal workers on one question, each with a random time | each of n is first in a share 1/n of the runs, with two laws of the times |
| [`G2/meselson`](G2/meselson/README.md) | G2, 3 | three ways to copy DNA, strand by strand and piece by piece | after n rounds in light food the hybrid share of the semiconservative model is 2/2^n; no model loses an old piece |
| [`G2/onebase`](G2/onebase/README.md) | G2, 9 | all changes of one base in the code and in a gene, and then random ones | silent, missense and nonsense changes are 134, 392 and 23, together 549; the random run agrees with the exact shares |
| [`G2/mrna`](G2/mrna/README.md) | G2, 10 | the copies of one message, one at a time (`lib/ssa`) | the steady level is the synthesis over the decay constant, with a Poisson law; the half-life is ln 2 over the decay constant |
| [`G2/lac`](G2/lac/README.md) | G2, 10 | rules for repressor, operator, CAP and inducer, with no chance | one broken repressor gene beside a healthy one changes nothing; a broken operator beside *lacZ* keeps it on whenever glucose is absent |
| [`B1/growth`](B1/growth/README.md) | B1, 6 | cells that wait, double and use up one food, by the relation of Monod, with no chance | the slope of the natural logarithm is ln 2 divided by the doubling time; the exact solution; cells and food together stay the same |
| [`B1/plates`](B1/plates/README.md) | B1, 7 | dilution and plating, where each cell goes with the pipette by chance | the variance of the counts is equal to the mean, so a mean of 100 has a standard deviation of 10; each count comes as often as Poisson says |
| [`B1/heatkill`](B1/heatkill/README.md) | B1, 8 | cells that die by one hit, one after the other, with a time D that the user types | after n decimal reduction times the share 10^(-n) is alive; no cell has a memory; the share of flasks with a living cell |
| [`A2/setpoint`](A2/setpoint/README.md) | A2, 2 | a load, a leak and an answer in proportion to the distance from rest (`lib/ode`) | the distance that remains is load/(leak + gain), for 75 loops; the heat that comes in is all accounted for |
| [`A2/flowfick`](A2/flowfick/README.md) | A2, 10 | the rule of Fick for the output of the heart, and measurements repeated with errors by chance | the rule finds the known flow of 60 model bodies (`lib/ode`); small errors spread by the known rule, over 20 seeds |
| [`A2/airlung`](A2/airlung/README.md) | A2, 12 | the alveolar gas equation, short and full, and the pressure of the air against height | 99.7 mmHg at sea level; a lung as a bag of three gases (`lib/ode`) agrees with the full rule within 1e-9 mmHg |
| [`M2/balance`](M2/balance/README.md) | M2, 4 | the ten steps of glycolysis as a matrix, times the table of elements and charge, with exact numbers and no chance | each step balances each element and the charge, and a proton left out on purpose is found; the net equation comes out of the matrix |
| [`M2/carbon`](M2/carbon/README.md) | M2, 6 | a labelled carbon of an acetyl group in the citric acid cycle, exact and with single molecules | a carbonyl label is gone after the second turn; a methyl label is whole for two turns and then halves in each turn |
| [`M2/yield`](M2/yield/README.md) | M2, 7 | ATP for one glucose from counts of protons, with no chance | 10, 6 and 4 protons give 2.5 and 1.5 ATP, and 30 or 32 for one glucose; the old whole numbers give 36 or 38 |
| [`M2/fatloss`](M2/fatloss/README.md) | M2, 11 | the balance of atoms of a fat that burns with oxygen, with exact numbers and no chance | 10 kg of fat and 29 kg of oxygen give 28 kg of carbon dioxide and 11 kg of water; a second fat worked out by hand |
| [`F7/spin`](F7/spin/README.md) | F7, 5 | balls of three sizes that sink in a turning tube (`lib/ode`), with no chance | the sinking time of a ball at one gravity worked by hand; twice the speed takes a quarter of the time |
| [`F7/cycles`](F7/cycles/README.md) | F7, 9 | DNA molecules copied by chance in each cycle, 1,000 tubes | the mean N(1 + p)^n; the spread between tubes as in the formula; a tenfold dilution costs 3.32 cycles at p = 1 |
| [`F7/drops`](F7/drops/README.md) | F7, 9 | molecules that fall by chance into 20,000 wells, 400 runs | the share of empty wells is e^(-m); 10 wells and 10 molecules give 0.9^10 |
| [`F7/match`](F7/match/README.md) | F7, 14 | made-up spectra of yeast peptides, scored against real and reversed peptides | with random spectra the two halves win equally often; in a mixture the reversed winners are as many as the wrong ones |
| [`F11/whois`](F11/whois/README.md) | F11, 5 | markers of invented people, unrelated and full siblings, in fractions and by chance | two unrelated people agree at k markers with chance (3/8)^k and siblings with (19/32)^k, by every pair and every family; the draws within 4 standard errors |
| [`F11/screen`](F11/screen/README.md) | F11, 4 | a screening test on 100,000 invented people, with one test or two | with 1 percent affected exactly 2/13 of the positives are true; the share rises at each step of 1/1000, in fractions |
| [`F11/fair`](F11/fair/README.md) | F11, 2 | places by lot, by a queue and by a committee that prefers one group | each person stands in C(n - 1, k - 1) of the C(n, k) groups; a lot gives k/n in all 120 orders of 5 names; the queue and the committee do not |
| [`F11/sample`](F11/sample/README.md) | F11, 8 | two groups of invented mice, independent or with litter mates as partners | the variance is 2/n and 2(1 - r)/n within 4 standard errors; the chance to find an effect agrees with studies that are played and tested |

## Shared packages

A model that several volumes use is a package in `sims/lib/`, with its own tests. A simulation imports it and does not copy it. These packages are here:

| Package | What it holds | Tests |
| --- | --- | --- |
| `lib/ode` | rate equations: Runge-Kutta with a fixed step and with a step that adapts | the logistic curve, the order 4, the constant of Lotka and Volterra |
| `lib/walk` | random walks and diffusion | the mean square displacement 2nDt, the time to reach a distance |
| `lib/ssa` | reactions one event at a time, by the exact method of Gillespie | the Poisson and the binomial distribution, the master equation |
| `lib/wf` | the Wright-Fisher model: drift and selection of one allele | the chance of fixation, the loss of variety |
| `lib/grid` | diffusion and reaction on a grid, with a stable step | an exact solution on a line and on a square, the total, 2nDt |
| `lib/kinetics` | rates of reactions and of enzymes: logistic growth, Hill, Michaelis and Menten, making and loss, births and deaths for `lib/ssa` | the logistic curve solves its equation; the doses for 90 and 10 percent have the ratio 81^(1/n); the exact mean and variance of births and deaths |
| `lib/seq` | DNA as text: codons and their meaning, the reverse complement, open frames, FASTA files, random strands | 61 codons and 3 stops, the reverse complement taken twice, the open frames of phage lambda |

The other packages of the plan are:

| Package | What it holds | First volumes |
| --- | --- | --- |
| `lib/popgen` | alleles in a population: drift, selection, mutation, migration | E2 |
| `lib/pop` | growth of populations, and predators with prey | L2 |
| `lib/epi` | the spread of an infection | H4, H9 |
| `lib/neuro` | the membrane of a nerve cell and its spikes | N1, N7 |
| `lib/seq`, more of it | alignment of sequences and trees | G5, E3 |
| `lib/agents` | many agents with simple rules, on a grid or in space | D6, N20 |
| `lib/net` | networks of genes and of reactions | T1 |

## WebAssembly

A moving figure of the site can run a simulation in the page (docs/plan/42-figures-and-code.md). The model of that simulation is a package of its own, `sims/<code>/<name>/model/`, with the tests of the model, and `main.go` is a thin command over it. `sims/web/<code>/` is the bundle of a volume: a command for GOOS=js GOARCH=wasm that puts one object for each simulation on `globalThis.bhbSim`, with no fmt and no encoding/json. Its test builds the bundle as the site builds it, runs it in Node and checks each function against the model run natively, to 1e-12; the test is skipped with no `node` on PATH. The bundles are build output: bhb builds them for the site, and git does not keep `*.wasm`.

| Bundle | Simulations | Functions | Moving figures |
| --- | --- | --- | --- |

A moving figure names its bundle with `sim: <code>` in its `figure.yaml`, and `bhb check` runs the checks of the figure on the bundle in Node (docs/figures.md).
