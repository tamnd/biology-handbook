---
title: A number needs a unit
---

Before we count digits, we must be sure a number means anything at all. A bare number in biology almost never does. "The cell is 10" says nothing: ten what? Ten micrometres across, ten picograms in mass, ten minutes old, ten thousand to a droplet? A measured quantity is always two things joined: a plain number and a unit that says what one of the thing is. Write the quantity and you must write both.

$$ \text{quantity} = \text{number} \times \text{unit}. $$

A length of \qty{1.7}{m} is the number 1.7 times the unit metre: it says the length is 1.7 of the standard metre laid end to end. Change the unit and the number changes with it, though the length itself does not: the same height is \qty{1.7}{m}, or \qty{170}{cm}, or \qty{1700}{mm}. The three say one thing. This is why a number with no unit cannot be right or wrong: it is not yet a statement about the world.

Science fixes the units so that a measurement made in one laboratory means the same in another. The agreed set is the International System of Units, the SI [@bipm2019]. It is built on a few base units, and biology leans on these:

| Quantity | Unit | Symbol |
| --- | --- | --- |
| length | metre | m |
| mass | kilogram | kg |
| time | second | s |
| amount of substance | mole | mol |
| temperature | kelvin | K |

From these come the units for everything else, by multiplying and dividing. A volume is a length cubed, so its unit is the cubic metre, $\mathrm{m^3}$; in the laboratory the litre, $\mathrm{L}$, one-thousandth of a cubic metre, is handier. A concentration is an amount in a volume, with the unit $\mathrm{mol/L}$. A speed is a length in a time, $\mathrm{m/s}$. You do not have to learn a new unit for each new quantity; you build it from the base units, and the way you build it often tells you what the quantity is.

The units also guard your arithmetic. Units multiply and cancel like numbers, and a result whose units come out wrong is a result with a mistake in it. If you divide a mass in kilograms by a volume in cubic metres, the answer is in $\mathrm{kg/m^3}$, a density, and if you were trying to find a density that is a good sign. If instead the units come out as $\mathrm{kg \cdot m^3}$, you multiplied where you should have divided. Carrying the units through a calculation is the cheapest check there is, and you should never drop them.

::: example ex:f1-02-density-of-a-cell (The units lead the way)
A cell has a mass of about \qty{1}{ng} and a volume of about \qty{1000}{\micro m^3}. Its density is mass over volume. Keep the units:
$$ \frac{\qty{1e-12}{kg}}{\qty{1e-15}{m^3}} = \qty{1e3}{kg/m^3}. $$
The answer comes out in $\mathrm{kg/m^3}$, the unit of a density, so the shape of the calculation is right. The number, $10^{3}$, is the density of water, which is just what a cell should be: a cell is mostly water, and it neither floats high nor sinks fast in it.
:::

With the unit in place, a number is a real statement, and we can ask the next question: how large is it, and how many of its digits do we believe? The size comes first, in @sec:the-powers-of-ten, and then the digits, in @sec:how-many-digits-are-real.

::: check chk:f1-02-bare-number
A classmate writes in a report: "the diameter was 8". Give two different quantities about a cell that "8" could stand for, each with a sensible unit, and say why the report cannot be checked as it stands.
:::

::: check chk:f1-02-unit-check
You divide a distance in metres by a speed in metres per second. Work out the units of the answer, and say what kind of quantity it is.
:::
