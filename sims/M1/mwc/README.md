# mwc

The simulation of M1, Chapter 9. Haemoglobin loads oxygen in the lung and gives it up in a muscle. How can four sites that change together do this better than sites that change one by one?

## The model

The two-state model of Monod, Wyman and Changeux (`monod1965`). A protein has n equal sites. The whole molecule is either in the tense state T, which holds the ligand weakly (dissociation constant KT), or in the relaxed state R, which holds it tightly (KR). With no ligand there are L molecules in T for each one in R. With the ligand x the weights of the states are

    R: (1 + x/KR)^n        T: L (1 + x/KT)^n

In R a site is full with the share x/(KR + x), and in T with x/(KT + x). The bound share of the whole is the mean of the two, by the weights.

The Hill slope is the slope of ln(Y/(1 - Y)) against ln x, where Y is the bound share. It equals n v/(m (n - m)), where m is the mean number of ligands on a molecule and v the variance of this number. The variance is largest when each molecule has either 0 or n ligands, and then the slope is n. So the slope cannot be above n.

The default numbers are for human haemoglobin and oxygen: n = 4, L = 70,000, KR = 1.6 mmHg and KT = 128.8 mmHg. Rapp and Yifrach (`rapp2017`, Table 1, the row "Imai") fitted them to a published curve. They say that the curves of their table were measured under similar physiological conditions at room temperature, about 25 °C. The three pressures 100, 40 and 20 mmHg, for the lung, for tissue at rest and for a working muscle, are round values chosen for this program.

There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./M1/mwc -out M1/mwc/out
```

Flags: `-n` (4), `-l` (70000), `-kr` (1.6), `-kt` (128.8, and `Inf` for a tense state that binds nothing) and `-out`. With no `-out`, the program prints one line.

## Output

Pressures are in mmHg (1 mmHg = 133 Pa), and shares go from 0 to 1.

- `curves.csv`: for each 0.5 mmHg up to 120, the bound share, the curves of the two states on their own, a protein with one state and the same half point, the share of the molecules in R, and the Hill slope.
- `delivery.csv`: the bound share at the three pressures and the oxygen that leaves on the way, for the two-state protein, for one state with the same half point, and for the relaxed state only.
- `summary.json`: the main numbers.

With the default numbers half of the sites are full at 27.6 mmHg. The Hill slope is 2.73 there and at most 2.77. The sites are full to 96.2 percent at 100 mmHg, 73.6 percent at 40 and 30.1 percent at 20. So 66 percent of the sites give up their oxygen between 100 and 20 mmHg. A protein with one state and the same half point gives up 36 percent.

## Tests

The tests have no chance in them. A result may be off by the rounding of a few steps, 1e-12.

- When the tense state is absent (L = 0), the curve is the hyperbola x/(KR + x) and the Hill slope is 1, for 1 to 12 sites.
- The Hill slope is never above n and never below 1, in 216,384 cases: 12 values of n, 16 of L, 7 of KT and 161 of x.
- The formula of the slope agrees within 1e-6 with the slope measured on the curve between two close points.
- Worked by hand: two sites, L = 4, a tense state that binds nothing, and x = KR. Each state has the weight 4, so half of the molecules are in R, and half of their sites are full. The bound share is 1/4.
- Worked by hand: four sites, KR = 1, KT = 100 and L = 10,000. Half of the sites are full at x = 10, and the Hill slope there is 364/121 = 3.008. No other L gives more at half saturation.
- The bound share is that of equation 2 of the paper of 1965, with the constants of its Figure 3 for horse haemoglobin, L = 9054 and c = KR/KT = 0.014.
- The Hill slope at half saturation agrees with the value that Rapp and Yifrach calculated for the same constants, 2.74 within 0.04.

The same paper (S1 Fig) prints 2.76 as the largest Hill slope at half saturation for KR/KT = 0.01. The model gives 3.01, as the case worked by hand shows. We do not know the reason for the difference, and the tests do not use that number.

## Things to change

- Run `-l 700000`. In this model acid and 2,3-bisphosphoglycerate act by raising L. The curve moves to the right: half of the sites are full at 51.6 mmHg.
- Run `-l 0`. The tense state is gone. The protein is full to 92.6 percent at 20 mmHg, so it hardly gives up any oxygen.
- Run `-n 1`. A single site has the Hill slope 1 at each pressure.

## What the model leaves out

A real molecule has more than two shapes, and its four chains are of two kinds, alpha and beta, with sites that differ a little. The constants depend on the temperature, the acid and the 2,3-bisphosphoglycerate, and one row of a table stands for one set of conditions. Other sets of the three constants can fit the same curve almost as well. The program gives a state of rest and says nothing about the time that blood stays in the muscle.

The paper of 1965 is not open. We read the copy of a course page on 2026-12-29.
