---
title: When the partner is scarce
---

In front of you is a rack of small tubes. Into each you have put the same small amount of a dye, and more and more of a protein that holds it. You know what you put in, and you do not know what is free. Yet the formula of @sec:the-dissociation-constant asks for the *free* partner.

With oxygen and myoglobin this gave no trouble. The gas above the solution replaced each oxygen that was bound. In a closed tube nothing is replaced. What the protein takes is missing in the water.

## What you add is not what is free

Think of a hundred chairs and ten thousand guests. The guests who sit down are hardly missed. Now think of a hundred chairs and a hundred guests. If 60 sit, only 40 still walk about.

Let $P_\mathrm{t}$ and $L_\mathrm{t}$ be the total concentrations, that is, what you put in, and $x$ the concentration of the complex. Each complex has used up one protein and one ligand. So $P_\mathrm{t} - x$ of the protein is free, and $L_\mathrm{t} - x$ of the ligand. So the definition says that $K_\mathrm{d}\,x = (P_\mathrm{t} - x)(L_\mathrm{t} - x)$. Multiply out and bring all to one side:

$$ x^2 - (P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})\,x + P_\mathrm{t} L_\mathrm{t} = 0. $$

Such an equation has two solutions, and a tube has one amount of complex. The complex cannot be less than nothing, and it cannot be more than the scarcer of the two partners. Is there always one solution in that range, and never two?

::: proposition prop:m1-08-one-root (One tube, one answer)
Let $P_\mathrm{t}$, $L_\mathrm{t}$ and $K_\mathrm{d}$ be above zero. Then the equation $x^2 - (P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})\,x + P_\mathrm{t} L_\mathrm{t} = 0$ has exactly one solution between zero and the smaller of $P_\mathrm{t}$ and $L_\mathrm{t}$. It is
$$ x = \frac{(P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d}) - \sqrt{(P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})^2 - 4 P_\mathrm{t} L_\mathrm{t}}}{2}. $$
:::

::: proof
Call the left side $f(x)$, the smaller total $m$ and the larger one $M$. At zero, $f(0) = mM$, which is above zero. At $m$, $f(m) = m^2 - (m + M + K_\mathrm{d})\,m + mM = -K_\mathrm{d}\,m$, which is below zero. The curve of $f$ has no gap, so it crosses zero somewhere between $0$ and $m$. The product of the two solutions of such an equation is its last term, $mM$. The first solution is smaller than $m$, so the second is larger than $M$, and that is outside the range. So there is exactly one inside. It is the smaller of the two, and that is the one with the minus sign before the root.
:::

The second solution would need more complex than there is of either partner. It is a number that the algebra makes and no tube can hold.

## The short formula and the exact one

::: example ex:m1-08-five-and-five (Half as good as it looks)
You mix \qty{5}{µmol/L} of protein with \qty{5}{µmol/L} of ligand. The dissociation constant is \qty{1}{µmol/L}. How much of the ligand is bound?

*Short formula, with the total in the place of the free protein.* $5/(5 + 1) = 0.83$.

*Exact equation.* The sum is $5 + 5 + 1 = 11$, and the root is $\sqrt{11^2 - 4 \times 5 \times 5} = 4.583$. So $x = (11 - 4.583)/2 = 3.21$, and $3.21/5 = 0.64$ of the ligand is bound.

*Test.* Free are $5 - 3.21 = 1.79$ of each, and $1.79 \times 1.79/3.21 = 1.0$, as it must be.
:::

::: simulation sim:m1-08-bind (Where half is bound) {sim=bind}
The program `bind` mixes a protein with its ligand and solves the exact quadratic equation for the complex. It draws the bound share for three amounts of protein, at 0.01, 1 and 10 times $K_\mathrm{d}$, and writes the curves to `sims/M1/bind/out/`. The numbers are made up. With $K_\mathrm{d} = 1$ µmol/L, half of the protein is bound at 1.005 µmol/L, 1.5 µmol/L and 6 µmol/L of total ligand. In each of these cases the free ligand is 1 µmol/L. A person who reads the last curve as if no ligand were used up takes 6 µmol/L for $K_\mathrm{d}$ and is wrong by a factor of 6.

*What it leaves out.* The mixture is at rest, and the program does not say how long you must wait for that. Each protein has one site. The ligand does not stick to the wall of the tube, all protein molecules are intact, and no point has an error of measurement.

*What to change.* In the folder `sims`, run `go run ./M1/bind -protein 100 -ligand 60`. The complex is 58.6 µmol/L, so nearly each ligand molecule is bound. Then change `-kd` from 1 to 0.1, and see how little the complex changes. What does this say about a measurement of $K_\mathrm{d}$ with so much protein?
:::

When may you use the short formula? When the partner that you watch is so scarce that it takes away hardly any of the other. A good habit is to keep it at a tenth of $K_\mathrm{d}$ or less.

@fig:m1-08-scarce-partner shows three rows of tubes. In each row the protein rises, and the ligand stays at one value. With a trace of ligand you get the curve that you know, and its half point lies at $K_\mathrm{d}$. With more ligand the curve moves to the right, although $K_\mathrm{d}$ is the same in all three.

::: figure fig:m1-08-scarce-partner {fig=m1-08-scarce-partner width=1 alt="Share of the ligand that is bound, 0 to 1, against the total protein, 0 to 40 micromoles in a litre. Three curves. With 0.1 of ligand the curve rises steeply, with its half point at 1.05. With 5 of ligand the half point is at 3.5. With 20 the curve is nearly a straight line up to 20 and then bends to the flat, with the half point at 11."}
One dissociation constant, three curves. The constant is \qty{1}{µmol/L}, and the total ligand is 0.1, 5 or \qty{20}{µmol/L}. Dots mark where half of the ligand is bound. The curves are calculated from the exact equation.
:::

## The half point moves, and you know by how much

At the half point, half of the ligand is bound and half is free, so the pairs and the free ligands have the same concentration. The definition then says that the *free* protein equals $K_\mathrm{d}$. The total protein is the free one plus the bound one:

$$ P_\mathrm{t}(\text{half}) = K_\mathrm{d} + \frac{L_\mathrm{t}}{2}. $$

In words: the half point sits to the right of $K_\mathrm{d}$ by half of the ligand that you put in. In the figure that is $1 + 5/2 = 3.5$ for the middle curve.

Now suppose that a pair has $K_\mathrm{d} = \qty{1}{nmol/L}$, and your machine needs \qty{100}{nmol/L} of ligand to see anything. The half point lies at $1 + 50 = 51$. For a pair that holds ten times as tightly it lies at $0.1 + 50 = 50.1$. Such a test has not measured the constant. It has counted the ligand.

That can be put to use. If the ligand is far above $K_\mathrm{d}$, each protein that you add is caught, until the ligand runs out. The curve is a straight line with a corner, and the corner stands where the working pockets are as many as the ligands. So a biochemist first uses much ligand to learn what share of the protein works, and then little ligand to learn $K_\mathrm{d}$.

::: check chk:m1-08-chairs
You use \qty{0.2}{nmol/L} of a marked ligand and \qty{0}{nmol/L} to \qty{500}{nmol/L} of protein. The half point is at \qty{20}{nmol/L}. Do you need the exact equation?
:::

::: check chk:m1-08-shifted-half
With \qty{10}{µmol/L} of ligand the half point is at \qty{12}{µmol/L} of total protein. What is $K_\mathrm{d}$? What would you do to get a better value?
:::
