# bind

The simulation of M1, Chapter 8. You mix a protein and its partner, the ligand. How much of the protein is bound?

## The model

One protein molecule binds one ligand molecule, and the mixture has come to rest. The dissociation constant is Kd = [P][L]/[PL], with the free amounts in it. You know only the two totals p and l. With the complex c, the free amounts are p - c and l - c, and c is a root of

    c*c - (p + l + Kd)*c + p*l = 0

The equation has two roots, and only the smaller one lies between zero and the smaller total. The program calculates this root in a form that keeps its digits.

When there is little protein, almost no ligand is used up. The share of bound protein is then the hyperbola l/(Kd + l), and half is bound at l = Kd. In general half is bound when the free ligand is Kd. The bound ligand is then p/2, so the total ligand is Kd + p/2.

All numbers are made up. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./M1/bind -out M1/bind/out
```

Flags: `-kd` (1), `-protein` (1) and `-ligand` (1), all in µM, and `-out`. With no `-out`, the program prints one line for one tube. The files hold three curves, with protein at 0.01, 1 and 10 times Kd, and use only `-kd`.

## Output

Amounts are in µM, and shares go from 0 to 1.

- `curves.csv`: for total ligand from Kd/1000 to 1000 Kd, the hyperbola, and for each of the three amounts of protein the bound share and the free ligand.
- `half.csv`: for each amount of protein, the total ligand at which half is bound, the free ligand at this point, and the bound share when the total ligand is Kd.
- `summary.json`: the main numbers.

With Kd = 1 µM, half of the protein is bound at 1.005 µM of ligand for 0.01 µM of protein, at 1.5 µM for 1 µM, and at 6 µM for 10 µM. If you read the half point of the last curve as Kd, you are wrong by a factor of 6. At a total ligand of 1 µM the bound share is 50 percent, 38 percent and 9 percent.

## Tests

- With little protein the curve is the hyperbola, with its half point at Kd. The two differ by at most p/Kd: the bound ligand is at most p, and the slope of the hyperbola is at most 1/Kd. The test takes protein down to 1e-8 of Kd, for three values of Kd and 1,201 amounts of ligand.
- Worked by hand: 2 µM of protein, 3 µM of ligand and Kd = 2 µM give c*c - 7c + 6 = 0, with the roots 1 and 6. The complex is 1 µM.
- The half point, found on the curve, is Kd + p/2 within 1e-10.
- For 100,000 random tubes the root lies between zero and the smaller total and solves the equation within 1e-12. The quadratic falls on this whole interval, so there is no second root in it.

## Things to change

- Run `-protein 10 -ligand 6`. Half of the protein is bound, although the ligand is six times Kd.
- Run `-protein 100 -ligand 60`. The complex is 58.6 µM: nearly each ligand molecule is bound, and the curve counts molecules and says little about Kd.
- Run `-protein 0.01 -ligand 1`. The bound share is almost the 50 percent of the hyperbola.

## What the model leaves out

The mixture is at rest: the program does not say how long you must wait. A slow partner can need hours. Each protein has one site, and the ligand binds to nothing else, not to the wall of the tube and not to other proteins. All protein molecules are intact. In a real measurement each point also has an error. For several sites that act on each other, see `M1/mwc`.
