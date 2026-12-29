---
title: The account of atoms
---

A shopkeeper who does the accounts does not ask how each coin travelled. What came in must equal what went out plus what is in the drawer. A leaf can be treated in the same way. Carbon dioxide and water come in. Sugar stays, and oxygen goes out. The coins are atoms, and no atom is made or lost on the way. Volume F2 calls this [[conservation-of-mass>|conservation of mass]].

## The equation

Take a sugar with six carbon atoms, such as glucose, $\mathrm{C_6H_{12}O_6}$. Its six carbon atoms need six molecules of carbon dioxide, for each of them has one. Its twelve hydrogen atoms need six molecules of water. Now count the oxygen that came in: twelve atoms with the gas and six with the water, together eighteen. The sugar holds six of them. Twelve are left, and they leave as six molecules of oxygen gas.
$$ 6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2} $$

::: proposition prop:p1-01-atoms-balance (The atoms balance)
In $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}$ the numbers of carbon, hydrogen and oxygen atoms are the same on both sides. No smaller whole numbers in front of the four formulas do it.
:::

::: proof
*The count.* Carbon: $6$ on the left and $6$ on the right. Hydrogen: $6 \times 2 = 12$ on both sides. Oxygen: $6 \times 2 + 6 = 18$ on the left and $6 + 6 \times 2 = 18$ on the right.

*No smaller numbers.* Let the four numbers be $a$, $b$, $c$ and $d$, whole and above zero, in the order of the equation. Carbon asks for $a = 6c$. Hydrogen asks for $2b = 12c$, so $b = 6c$. Oxygen asks for $2a + b = 6c + 2d$. That is $18c = 6c + 2d$, so $d = 6c$. The smallest whole number above zero for $c$ is 1, and it gives 6, 6, 1 and 6.
:::

This equation says what goes in and what comes out. It does not say that six and six molecules meet in one place. The chloroplast works in many small steps, and glucose is not even the first sugar that it makes.

## From atoms to grams

A balance does not count atoms. It weighs. An atom of carbon has about 12 times the mass of an atom of hydrogen, and an atom of oxygen 16 times. So one molecule of carbon dioxide has the relative mass $12 + 2 \times 16 = 44$, and one of water $2 + 16 = 18$. Oxygen gas has $2 \times 16 = 32$.

Divide the equation by six. For one carbon atom, one unit of sugar, $\mathrm{CH_2O}$, is made, with the relative mass $12 + 2 + 16 = 30$.

::: example ex:p1-01-four-masses (Four masses that close)
A plant takes in \qty{44}{g} of carbon dioxide and \qty{18}{g} of water. It builds \qty{30}{g} of sugar and gives off \qty{32}{g} of oxygen:
$$ \qty{44}{g} + \qty{18}{g} = \qty{62}{g}, \qquad \qty{30}{g} + \qty{32}{g} = \qty{62}{g}. $$
So for each gram of sugar the plant took in
$$ \frac{\qty{44}{g}}{30} = \qty{1.47}{g} $$
of carbon dioxide, and
$$ \frac{\qty{18}{g}}{30} = \qty{0.60}{g} $$
of water. It gave back \qty{1.07}{g} of oxygen, because $1.47 + 0.60 - 1.00 = 1.07$.
:::

Now test the equation on real plants. The periwinkles of de Saussure took up 431 cubic centimetres of carbon dioxide. The volume of a gas tells how many molecules it has.

::: example ex:p1-01-test-with-periwinkles (Does the equation fit the periwinkles?)
One [[mole>]] of a gas fills about 24 litres at 20 °C. We do not know the warmth of that room, so this is an assumption. The jar lost
$$ n = \frac{\qty{0.431}{L}}{\qty{24.0}{L/mol}} = \qty{0.0180}{mol} $$
of carbon dioxide. Each mole of it gives \qty{30}{g} of sugar, so the equation predicts a gain in dry mass of
$$ m = \qty{0.0180}{mol} \times \qty{30}{g/mol} = \qty{0.54}{g}. $$
De Saussure's balance showed about \qty{0.53}{g} [@desaussure1804]. The equation was not known in 1804, and the old numbers fit it within a few percent.
:::

::: simulation sim:p1-01-massbalance (The account of a growing bean) {sim=massbalance}
The program `massbalance` counts the molecules that go into a bean and come out of it, hour by hour for 60 days. By mass, 44 g of carbon dioxide and 18 g of water make 30 g of sugar units and 32 g of oxygen, and respiration goes the other way. The numbers of the bean are made up, and it gets heavier than the bean of @fig:p1-01-sixty-days, which is another example. The program writes the account to `sims/P1/massbalance/out/`. A dry seed of 0.4 g becomes 25.8 g of dry plant. The leaves take in 63.3 g of carbon dioxide and 25.9 g of water, and make 43.1 g of sugar and 46.0 g of oxygen. Respiration uses 17.8 g of this sugar, almost half of it in the dark. The account closes on each day, to the last nanogram.

*What it leaves out.* All dry matter counts as sugar, so minerals, protein and fat are missing. Much more water passes through a plant into the air than the account shows. No leaf falls, there are no pods, and each day has the same light and warmth.

*What to change.* In the folder `sims`, run `go run ./P1/massbalance -light 0`. In the dark the plant gets lighter each day, and on day 12 it has no sugar left. It then weighs 0.281 g. Then run it with `-light 16`. Before you look, say if four more hours of light add one third to the plant, or more.
:::

## What came from where

Now you can answer the question of the chapter in numbers. In \qty{30}{g} of sugar there are \qty{12}{g} of carbon, \qty{2}{g} of hydrogen and \qty{16}{g} of oxygen. The carbon can only have come from the gas, and the hydrogen only from the water. For the oxygen there are two sources, and the count of atoms cannot tell them apart. The next section can.

Light has no atoms, so it is not in the account. A sunny day does not add a gram that a balance could show. Light drives the change, as a hand winds up a spring. The spring does not become heavier in any way that you could weigh, and it can now do work. Sugar and oxygen together can give back as heat what the light put in. You see it each time that a log burns.

::: check chk:p1-01-ninety-grams
A plant has built \qty{90}{g} of sugar. How many grams of carbon dioxide and of water did it take in, and how many grams of oxygen did it give off?
:::

::: check chk:p1-01-smoke-and-ash
A dry log of \qty{10}{kg} burns and leaves \qty{0.1}{kg} of ash. Where are the other \qty{9.9}{kg}? Is the mass of the smoke and gases more than \qty{9.9}{kg}, the same or less?
:::
