---
title: A range, not a point
---

A single number, however carefully rounded, still hides one thing: how far off it might be. Thirty trillion is better than 37.2 trillion because it does not claim a second digit, but it is still a bare point, and a reader cannot see from it whether the true count is likely within a trillion or within ten. The honest way to carry that is to give two numbers instead of one: a low and a high, with the true value somewhere between.

::: definition def:f1-02-honest-range (Honest range)
An **honest range** is a pair of values, a low and a high, between which you are confident the true value lies, given in place of a single number. It replaces a false point with an honest width. A range of $2 \times 10^{13}$ to $4 \times 10^{13}$ says plainly: the count is near thirty trillion, it is certainly not three trillion and not three hundred trillion, and beyond that we do not pretend to know.
:::

A range is not a confession of failure; it is the measurement told in full. When Sender and his co-workers reported the cell count, they did not stop at a point. They carried the slop of every step, the drop of blood, the total blood volume, the size of this tissue and that, all the way through the sum, so that the final figure arrived with a width around it [@sender2016]. The width is the real result as much as the middle is. @fig:f1-02-honest-range shows the difference between the two ways of reporting, and the evidence block gathers what is known about the count.

::: figure fig:f1-02-honest-range {fig=f1-02-honest-range width=0.85 alt="Two ways to report the cell count, one above the other on the same scale of trillions from 0 to 40. The upper way is a single sharp point at 37.2 trillion, labelled a false point: it claims a digit nobody knows. The lower way is a shaded band from about 20 to 40 trillion with a tick at 30 in the middle, labelled an honest range: a low, a middle and a high."}
Two ways to report one count. Above, a lone point at 37.2 trillion claims to know a second and third digit. Below, a band from about $2 \times 10^{13}$ to $4 \times 10^{13}$ says what is known and admits the rest. The band is the honest report.
:::

::: evidence ev:f1-02-how-many-cells (How many cells are in a human body?)
*Question.* How many cells make up one human body, and how well can that number be known?

*Method.* Two groups added the cells of the body tissue by tissue. Each found, for every kind of tissue, the typical size of its cells and how much of that tissue a reference body holds, then summed over all tissues. The largest term by far is the red blood cells, counted from a sample of blood scaled up to the whole blood volume [@bianconi2013; @sender2016].

*Observation.* There is no control group here, because this is a census, not an experiment: you cannot count a body against a body with no cells. The check on the number is instead that two independent sums, with different tissue data, agree to within a factor of about two.

*Result.* The 2013 sum reached $3.72 \times 10^{13}$ cells and gave no overall width [@bianconi2013]. The 2016 sum reached about $3.0 \times 10^{13}$ and carried an uncertainty through every step, so that the honest reading is roughly $2 \times 10^{13}$ to $4 \times 10^{13}$ cells for a reference adult [@sender2016]. The same 2016 work found the bacteria of the body to number about $3.8 \times 10^{13}$, close to the human cells, not ten times more.

*Rules out.* The counts rule out the old textbook figure of $10^{14}$, one hundred trillion, which is several times too high, and they rule out the ten-to-one bacteria story: the ratio is near one to one.

*Open.* No single exact count exists, because bodies differ in size, in blood volume and in how packed each tissue is. The number for any one person lies somewhere in the range; a second significant figure has no fixed value.
:::

How can we be sure the true count is near thirty trillion and not, say, three trillion or three hundred? Because a rough estimate, made from the mass of the body and the mass of one cell, lands in the same place. An estimate that agrees with a careful measurement to within a factor of two is strong support for the order of magnitude, even though neither pins the digits.

::: estimate est:f1-02-cells-from-mass (Thirty trillion from the weight of a body)
A body has a mass of about \qty{70}{kg}. A middling cell is about \qty{10}{\micro m} across, so its volume is roughly
$$ (\qty{10}{\micro m})^3 = (\qty{1e-5}{m})^3 = \qty{1e-15}{m^3}, $$
and a cell, being mostly water at about \qty{1000}{kg/m^3}, has a mass of about
$$ \qty{1000}{kg/m^3} \times \qty{1e-15}{m^3} = \qty{1e-12}{kg}, $$
one nanogram. The number of cells is the body mass divided by the mass of one cell:
$$ N \approx \frac{\qty{70}{kg}}{\qty{1e-12}{kg}} = 7 \times 10^{13}. $$
This is within a factor of about two of the measured $3 \times 10^{13}$. The estimate is crude: cells are not all the same size, and the small red cells are more common than the average, which would raise the count, while the body is not solid cells, which would lower it. But it is more than enough to say that the answer is tens of trillions, $10^{13}$ and not $10^{12}$ or $10^{14}$. The order of magnitude is solid; the leading digit is reasonable; the digits beyond it are not for either method to give.
:::

Notice what the estimate does and does not do. It fixes the power of ten firmly and the leading digit loosely, and it says nothing at all about a second digit. That is exactly the shape of honest knowledge here, and it is why thirty trillion, or better the range $2$ to $4 \times 10^{13}$, is the right answer and 37.2 trillion is not. (The full craft of turning a rough estimate into a stated range, and of combining a low guess and a high guess, waits for Chapter 3.)

This answers your first Predict question. Trust the 30 trillion over the 37.2 trillion, because the plainer number, and better still the range behind it, matches what the measurement can actually know.

::: check chk:f1-02-read-a-range
A paper reports a cell count as $3.0 \times 10^{13}$ with a range of $2 \times 10^{13}$ to $4 \times 10^{13}$. A reader says "so they do not know the answer at all". Say in one or two sentences why that reader is wrong.
:::

::: check chk:f1-02-estimate-agrees
The estimate from body mass gave $7 \times 10^{13}$ and the measurement gave $3 \times 10^{13}$. These differ by more than a factor of two. Why is this disagreement still counted as good agreement in this chapter, and what would count as real disagreement?
:::
