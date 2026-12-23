---
title: Powers of ten
---

Each rung of the [[ladder-of-sizes]] is ten times the one below, so the quick way to name a rung is a power of ten. The number $10^3$ means ten multiplied by itself three times, which is a thousand. The small raised number, the exponent, counts the steps up from one. So $10^6$ is a million, six rungs up, and $10^{-9}$ is a thousand-millionth, nine rungs down. A nanometre is $10^{-9}$ of a metre, and a micrometre is $10^{-6}$ of a metre. The exponent is the rung number, and that is all you need to read the ladder.

Powers of ten multiply by adding their exponents. Ten rungs up and then three more is thirteen rungs up: $10^{10} \times 10^3 = 10^{13}$. This is why the ladder is so strong. A few steps cover an enormous range, because the steps multiply instead of adding. Boeke needed only forty steps to cross from the atom to the galaxies, a span no amount of adding could reach. The same holds for life: from the smallest molecule to the largest whale is about eleven steps, and eleven steps of ten is a factor of a hundred thousand million.

::: definition def:f1-01-order-of-magnitude (Order of magnitude)
The **order of magnitude** of a number is the power of ten nearest to it: the rung of the ladder of sizes on which it sits. Two numbers have the same order of magnitude when one is less than about ten times the other. To give a number to the nearest order of magnitude is to say which power of ten it is close to, and no more.
:::

So *E. coli* at \qty{2}{\micro m} and an animal cell at \qty{15}{\micro m} are of the same order of magnitude: both are near \qty{10}{\micro m}, and 15 is less than ten times 2. A bacterium at \qty{2}{\micro m} and a cat at \qty{0.5}{m} are not: they are more than five orders of magnitude apart. When you estimate, the order of magnitude is the first thing to get right. An answer that names the right power of ten is already useful, even when the leading digit is wrong.

To work in orders of magnitude you draw them on a special scale. @fig:f1-01-log-axis is a ruler marked in powers of ten, with 1, 10, 100 and 1000 set the same distance apart. This is a logarithmic scale. On it, equal steps are equal factors, not equal amounts, so the gap from 1 to 10 is as wide as the gap from 100 to 1000, although one gap adds 9 and the other adds 900. The ladder of sizes is a logarithmic scale stood on its end.

::: figure fig:f1-01-log-axis {fig=f1-01-log-axis width=0.95 alt="A horizontal ruler marked with powers of ten: 1, 10, 100 and 1000, each the same distance apart, with fainter ticks for the numbers between. Equal steps are equal factors of ten. Below the ruler, a low guess of 10 and a high guess of 100 are marked, and their midpoint on the ruler is labelled as the geometric mean, about 30. An arithmetic mean of 55 is shown off to the side as the wrong middle, well to the right of 30."}
A ruler of powers of ten. Equal steps are equal factors. The midpoint between a low guess of 10 and a high guess of 100 sits at their geometric mean, about 30, not at the ordinary average of 55.
:::

Look at the low and high marks under the ruler. A low guess of 10 and a high guess of 100 have their midpoint on the logarithmic scale not at 55, the ordinary average, but at about 30. That midpoint is the geometric mean, the square root of the product: $\sqrt{10 \times 100} \approx 32$. The geometric mean is the honest middle of a range that spans factors [[honest-range>]], because on a scale of factors it sits halfway between the ends. When you guess a quantity with a low and a high limit, the geometric mean [[geometric-mean>]] is your best single value. The next estimate shows it at work.

::: estimate est:f1-01-cells-in-a-body (How many cells are in a person?)
Name two factors: the volume of the body, and the volume of one cell. Divide the first by the second to count the cells. A person of \qty{70}{kg} has about the density of water, so the body volume is
$$ V_\mathrm{body} = \frac{m}{\rho} = \frac{\qty{70}{kg}}{\qty{1000}{kg/m^3}} = \qty{0.07}{m^3}. $$
A cell is harder to pin down, so guess a low and a high limit. A small body cell is about \qty{5}{\micro m} across, and a large one about \qty{20}{\micro m}. Take the geometric mean of the two as the side of a typical cell:
$$ L = \sqrt{\qty{5}{\micro m} \times \qty{20}{\micro m}} = \qty{10}{\micro m}. $$
Treat the cell as a cube of that side, so its volume is
$$ V_\mathrm{cell} = L^3 = \qty{1000}{\micro m^3}. $$
The count of cells is then
$$ N = \frac{\qty{0.07}{m^3}}{\qty{1000}{\micro m^3}} = \qty{7e13}{}. $$
About seventy trillion. The careful count, which leaves out the water and fat between the cells and weights each kind of cell by its true size, is about \qty{3e13}{} [@sender2016]. Our quick guess is high by about a factor of two. For an answer built from two rough factors, that is a good result: the order of magnitude, $10^{13}$, is right. Chapter 11 tells how the careful count was made.
:::

That is the shape of every estimate in this volume. Name the factors, guess each with a low and a high limit, take the geometric mean, multiply, and then ask how wrong the answer can be. The ladder of sizes and the powers of ten are the counting frame that makes it work.

::: check chk:f1-01-same-order
A ribosome is about \qty{25}{nm} and a virus is about \qty{100}{nm}. Are they of the same order of magnitude? Say why.
:::

::: check chk:f1-01-add-exponents
Write \qty{2}{\micro m} and \qty{30}{m} as powers of ten in metres. About how many orders of magnitude separate a bacterium of \qty{2}{\micro m} from a whale of \qty{30}{m}?
:::

::: check chk:f1-01-geometric-middle
Your low guess for a number is 100 and your high guess is 10,000. What is the ordinary average of the two, and what is their geometric mean? Which one is the honest middle on a scale of factors?
:::
