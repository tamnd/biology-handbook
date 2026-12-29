---
title: One protein, one mass
---

An old drop of blood on a towel is brown. So is rust, and both have iron in them. The iron of the blood sits in haemoglobin, in a small flat molecule that is called haem. There is little of it. In the nineteenth century Gustav Hüfner found about 0.34 grams of iron in 100 grams of dry haemoglobin from cattle [@lavrinenko2025].

This little number was the first good handle on the size of a protein. It takes one idea: atoms come whole.

## What the iron says

Suppose that a molecule of haemoglobin holds one atom of iron. It cannot hold less than one, or it would not be haemoglobin. Then a mole of haemoglobin holds one mole of iron, and you know the mass of that: \qty{55.85}{g}. This iron is 0.34 percent of the whole.

::: example ex:m1-01-mass-from-iron (The smallest possible mass)
The share of iron is $0.34/100 = 0.0034$. So the mass of the protein that goes with one mole of iron is
$$ \frac{\qty{55.85}{g/mol}}{0.0034} = \qty{16426}{g/mol}. $$
We may keep two or three digits of this, because the 0.34 has only two: about \qty{16400}{g/mol}. A better value for the share of iron, 0.335 percent, gives \qty{16700}{g/mol}. People used this number later [@lavrinenko2025].
:::

This is a smallest mass, and not yet the mass. A molecule with two atoms of iron would be twice as heavy and would have the same 0.34 percent. The share of iron allows 16,700, 33,400, 50,100, 66,800 and so on, and nothing in between (@fig:m1-01-iron). Which is the right one? The iron cannot tell.

::: figure fig:m1-01-iron {fig=m1-01-iron width=1 alt="On the left four drawings of a molecule with one, two, three and four dark dots of iron, each a multiple of the same piece. On the right a chart with the number of iron atoms on the horizontal axis and the molar mass in thousands of grams per mole on the vertical axis. Four points stand at 16.7, 33.4, 50.1 and 66.8. A dashed horizontal line at 67, marked as the mass from osmotic pressure, passes through the point for four iron atoms."}
What the iron allows, and what the second method says. Each point has the same share of iron, 0.335 percent. The dashed line is the mass that Gilbert Adair found from the osmotic pressure. The pieces on the left are signs and not the true shape.
:::

For some decades many chemists took the smallest answer. One iron, one molecule: that is the plainest reading [@lavrinenko2025]. What was missing was a method that counts molecules.

## A method that counts

You met such a method in Volume C1. Put a solution behind a wall that lets water through and holds back the dissolved molecules. Water comes in until the pressure inside stops it. This osmotic pressure follows a law (@law:vant-hoff):
$$ \Pi = c\,R\,T. $$
Here $\Pi$ is the pressure, $c$ the number of moles in a cubic metre, $R = \const{R}$ the gas constant and $T$ the temperature. The law counts particles and does not ask how heavy they are. A big molecule pushes as much as a small one.

So weigh out some protein, dissolve it, and measure the pressure. The pressure tells how many molecules there are. You know the mass, and you divide the mass by the number.

::: example ex:m1-01-osmotic-mass (From a pressure to a mass, with made-up numbers)
A solution holds \qty{10}{g} of a protein in each litre, at \qty{0}{°C}. Its osmotic pressure is \qty{339}{Pa}. What is the molar mass?

First find the number of moles:
$$ c = \frac{\Pi}{R\,T} = \frac{\qty{339}{Pa}}{\const{R} \times \qty{273.15}{K}} = \qty{0.149}{mol/m^3}. $$
A cubic metre of the solution holds \qty{10000}{g} of protein. So
$$ M = \frac{\qty{10000}{g/m^3}}{\qty{0.149}{mol/m^3}} = \qty{67000}{g/mol}. $$

How large is this pressure? A column of water \qty{1}{cm} high presses with \qty{98}{Pa}. So the solution would rise $339/98 = 3.5$ centimetres. If the molecule were four times lighter, there would be four times as many, and the column would stand 14 centimetres high. You can tell the two apart with a ruler.
:::

::: evidence ev:m1-01-adair (How many irons are in one molecule of haemoglobin?)
*Question.* Is the molar mass of haemoglobin 16,700, or two, three or four times as much?

*Method.* Gilbert Adair measured the osmotic pressure of haemoglobin solutions directly, at \qty{0}{°C}, with care to keep the protein whole [@adair1925].

*Control.* The iron is the check. It was weighed in another way and by other people. It allows only whole multiples of 16,700. A method with a large error has no reason to land on one of them.

*Result.* The pressure gave a mass of about \qty{67000}{g/mol} [@lavrinenko2025]. Divided by 16,700 this is 4.0. So there are four atoms of iron in one molecule.

*Rules out.* That the molecule has one iron only, which was the common view. Then the pressure would have been four times as high.

*Open.* The osmotic pressure gives a mean. If some of the molecules had fallen into halves, the mean mass would come out too low, and one such measurement would not show it.
:::

One year later the second check came from Sweden. The Svedberg and Robin Fåhraeus spun a solution of haemoglobin in a fast centrifuge until the molecules settled into a steady slope of concentration [@svedberg1926]. How steep the slope is depends on the mass of one molecule. The answer was again about four times the mass that goes with one iron. Two methods with different weak points agreed, and this is worth more than one method done twice.

## Why one mass was news

Think about what a steady answer means. Suppose that a protein were a loose heap of small molecules, like a drop of glue. A heap has no molar mass: weigh ten drops of glue, and you get ten answers. Haemoglobin gave one, from two methods. A protein is a molecule in the same strict sense as sugar, with one formula. It is only much larger.

Today the mass follows from the sequence. Add the residues of two alpha chains and two beta chains, then four haem groups:
$$ 2 \times 15126 + 2 \times 15867 + 4 \times 616.5 = 64452. $$
So the molar mass is \qty{64450}{g/mol}. Adair was 4 percent above it, with a membrane, a cold room and a ruler for the pressure.

You will meet the letters kDa in papers and on the packets of a laboratory. One dalton is the mass of a particle that has \qty{1}{g/mol}, and a kilodalton, kDa, is a thousand of them. Haemoglobin has 64.5 kDa.

::: check chk:m1-01-half-the-iron
A made-up red protein holds 0.17 percent iron. What is its smallest possible molar mass? What mass does it have if osmotic pressure shows two irons in a molecule?
:::
