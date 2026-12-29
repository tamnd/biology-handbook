---
title: Oxygen in red meat
---

Cut a thick piece of fresh beef in two and look at the new face. It is dark, more purple than red. Leave it on the plate and look again after half an hour. The face is now bright red. Butchers call this blooming.

The red and the purple are two states of one protein, myoglobin. In the air of the room, oxygen goes into the outer layer of the meat and settles in the pockets of the myoglobin there. Myoglobin without oxygen is purple, and myoglobin with oxygen is bright red [@knecht2021]. (Old meat turns grey-brown. In that third state the iron has lost an electron and holds no oxygen.)

## Held, and not changed

A molecule that a protein holds is its [[ligand>]], a word that you met with the receptors of Volume C1. Oxygen is the ligand of myoglobin. We write Mb for the protein and use two arrows, because the step goes both ways:

$$ \mathrm{Mb + O_2 \rightleftharpoons MbO_2}. $$

To *bind* a ligand means to hold it in a fixed place by contacts that can open again. Three things follow.

First, the ligand comes out as it went in, and the protein is ready for the next one. A step that turns the ligand into something else is more than binding (Chapter 10, How enzymes speed up reactions).

Second, there is a fixed number of places. One myoglobin has one place for oxygen. When all places are taken, more oxygen in the water changes nothing.

Third, holding is never all or nothing for a crowd. Each pocket is full at one moment and empty at another. What stays the same is the *share* of the pockets that are full.

::: definition def:m1-08-fractional-saturation (Fractional saturation) {lean="none: a term of chemistry, not a statement of mathematics"}
The **fractional saturation** of a protein is the number of its binding places that hold a ligand, divided by the number of all its binding places. Its symbol is $Y$. It runs from 0, when all are empty, to 1, when all are full.
:::

Take a hundred myoglobins and suppose that 80 of them hold an oxygen. Then $Y = 80/100 = 0.8$. Think of a crowd at a snack bar: the people change all the time, and still 80 of the 100 seats are taken.

## The colour counts the pockets

You cannot look into the pockets one by one. But the two states have two colours, so a solution with $Y = 0.5$ has a colour that lies half way between. A [[spectroscopy]] machine, as you met in Volume F3, turns this into a number.

So put a solution of myoglobin under a gas with a little oxygen. Wait until the colour is steady, and read $Y$. Take a gas with more oxygen, wait, and read again. The [[partial-pressure]] of oxygen in the gas is what you set, and $Y$ is what you read.

::: evidence ev:m1-08-horse-curve (How does myoglobin fill up?)
*Question.* As the pressure of oxygen rises, does myoglobin fill along a straight line, all at once at some pressure, or in another way?

*Method.* Kenneth Schenkman and co-workers put myoglobin of the horse under 16 mixtures of oxygen and nitrogen, each with a known share of oxygen. After each change they waited for balance and measured the light that came through at many wavelengths [@schenkman1997].

*Control.* A part of the myoglobin always goes over to the brown state, which holds no oxygen. They measured this part from its own colour and corrected for it. They also repeated the whole curve at five temperatures and at three values of pH.

*Result.* The share of full pockets rose fast at first and then more and more slowly. At \qty{37}{°C} and pH 7.0, half of the pockets were full at \qty{2.39}{mmHg}. One short formula with this one number fitted all points: the pressure, divided by the pressure plus 2.39.

*Rules out.* A straight line, for then twice the pressure would always give twice the share. It also rules out a switch that throws all pockets open at one pressure.

*Open.* The protein stood in a clean solution in a glass. Whether it has the same half point inside a living fibre, among all the other proteins, is a question of its own.
:::

@fig:m1-08-binding-curve shows the curve.

::: figure fig:m1-08-binding-curve {fig=m1-08-binding-curve width=1 alt="Left, share of full pockets, 0 to 1, against the partial pressure of oxygen, 0 to 40 mmHg. The curve rises steeply and bends over towards 1. Dashed lines mark the half point at 2.39. Right, three squares of 25 pockets: at 2.39 mmHg 12 are full, at 10 mmHg 20, at 30 mmHg 23."}
The binding curve of horse myoglobin at \qty{37}{°C} and pH 7.0, drawn from the formula and the half point of Schenkman and co-workers [@schenkman1997]. The squares show 25 pockets at three pressures. A filled dot is a pocket with oxygen. Which pockets are full changes from moment to moment.
:::

## One curve, one number

::: definition def:m1-08-binding-curve (Binding curve) {lean="none: a term of chemistry, not a statement of mathematics"}
A **binding curve** shows the fractional saturation of a protein against the amount of free ligand around it, at one temperature and one pH. The amount is a concentration, or a partial pressure for a gas.
:::

In words, the curve of myoglobin says this:

> the share of full pockets is the pressure of oxygen, divided by the pressure of oxygen plus the pressure that fills half.

The pressure that fills half has its own name, $P_{50}$, read "P fifty". With $P$ for the partial pressure of oxygen, the sentence becomes

$$ Y = \frac{P}{P + P_{50}}. $$

::: example ex:m1-08-four-pressures (Filling myoglobin step by step)
Take horse myoglobin at \qty{37}{°C}, half full at \qty{2.39}{mmHg}.

*At* \qty{1}{mmHg}: $Y = 1/(1 + 2.39) = 0.295$. Three pockets in ten are full.

*At* \qty{2.39}{mmHg}: $Y = 2.39/(2.39 + 2.39) = 0.5$.

*At* \qty{10}{mmHg}: $Y = 10/(10 + 2.39) = 0.807$.

*At* \qty{100}{mmHg}, about the pressure in the blood that leaves your lungs: $Y = 100/(100 + 2.39) = 0.977$.

*Compare.* From 1 to 10 the pressure filled 51 of 100 pockets, and from 10 to 100 only 17 more. The first oxygens find many empty pockets. The later ones find most of them taken.
:::

So a low pressure fills much of the myoglobin, and even a high pressure leaves a few pockets empty. The curve comes closer and closer to 1 and does not reach it, for some oxygen is always leaving its pocket.

The blood protein haemoglobin also binds oxygen, and Volume F2 showed its curve, which has the shape of an S. Myoglobin has no S. It has one pocket in each molecule. Chapter 9, Haemoglobin takes turns, asks what changes when four pockets sit in one protein.

::: check chk:m1-08-wrapped-meat
A piece of red meat is wrapped in foil that lets no air through. The tissue still uses up oxygen for some time. Which way does the reaction $\mathrm{Mb + O_2 \rightleftharpoons MbO_2}$ go, and which colour do you expect?
:::

::: check chk:m1-08-line-or-curve
A friend measures only two points, at 0.1 and at \qty{0.2}{mmHg}, finds that $Y$ doubles, and says: "It is a straight line." What do you answer?
:::
