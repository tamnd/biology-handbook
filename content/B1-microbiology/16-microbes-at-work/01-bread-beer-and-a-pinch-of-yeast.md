---
title: Bread, beer and a pinch of yeast
---

It is November 1883 in Copenhagen. In a cellar of the Carlsberg brewery stands a large vat with fresh wort, the sweet liquid from malted barley. Someone pours in the yeast, as brewers have done for centuries. But every cell of this yeast descends from one single cell, which Emil Christian Hansen had picked out a few months earlier [@walther2014].

Nobody in the cellar could see a difference. Why was it worth the trouble?

## One sugar, two things to sell

Baker and brewer work with the same species, baker's yeast *Saccharomyces cerevisiae*. Volume F12, Everyday Biology, tells what it does in a dough. When no oxygen is at hand, or when there is much sugar, yeast lives by [[fermentation>]]: it splits one glucose into two molecules of ethanol and two of carbon dioxide.

$$ \mathrm{C_6H_{12}O_6 \rightarrow 2C_2H_5OH + 2CO_2} $$

The baker wants the gas and lets the alcohol leave in the oven. The brewer wants the alcohol and lets most of the gas go. The yeast makes both because this reaction gives it energy to grow. Ethanol and gas are its waste.

::: example ex:b1-16-one-gram-of-sugar (What comes out of one gram of glucose?)
One mole of glucose has a mass of \qty{180.2}{g}. It gives two moles of ethanol, $2 \times 46.07 = 92.1$ grams, and two moles of carbon dioxide, $2 \times 44.01 = 88.0$ grams.

*For one gram.* $92.1/180.2 = 0.511$ grams of ethanol and $88.0/180.2 = 0.488$ grams of gas.

*The volume of the gas.* A mole of gas fills about \qty{24.5}{L} at \qty{25}{°C} and the pressure of the air. So one gram of glucose gives $2 \times 24.5/180.2 = 0.272$ litres.

*A litre of wort* with \qty{80}{g} of sugar, an example number, gives at best $80 \times 0.511 = 40.9$ grams of ethanol and $80 \times 0.272 = 21.8$ litres of gas.
:::

One litre of liquid gives off more than twenty litres of gas, and in a closed bottle the pressure can burst the glass. So never close a vessel in which something ferments.

## The trouble with old yeast

A brewer saves yeast from one brew for the next. The custom has one weakness. Whatever else gets into the vat is saved too.

In Hansen's days beer sometimes turned bitter and cloudy, and brewers spoke of beer sickness. Louis Pasteur had looked for bacteria as the cause. Hansen had a second suspect: another yeast, which looks much the same under the microscope.

::: evidence ev:b1-16-hansen-yeast (Can a yeast itself make a beer sick?)
*Question.* Does the bad taste come from the good yeast itself, or from a second yeast that hides in it?

*Method.* Hansen thinned yeast in liquid until a small portion held about one cell. He let such cells grow in sterile wort, each in its own flask. From the yeast of the brewery came four such lines.

*Control.* The lines were compared with each other. A fault of the wort or of the cellar would show with each line.

*Result.* One of the four lines gave good beer. Others gave the bitter or cloudy beer that brewers feared. The good line went into full production in 1883 under the name "Unterhefe No. 1" [@walther2014].

*Rules out.* That all yeast of a vat is one thing which is well or ill. The fault stayed with the line.

*Open.* We know the test from later papers and not from Hansen's own reports.
:::

This was a [[pure-culture]] (Chapter 2, Microbes come from microbes). Hansen had not made a new yeast. He had chosen one out of many that were there. Why does a small guest among them matter so much? Growth answers this.

::: example ex:b1-16-the-guest-in-the-vat (A guest that grows a little faster)
Take made-up numbers. In a vat one cell in 1,000 is a wild yeast. In each brew the brewer's yeast doubles four times, and the wild yeast five times. The brewer keeps some of the mixed yeast for the next brew.

*In one brew* the share of the guest beside the host grows by $2^5/2^4 = 2$. So it doubles.

*After ten brews* it has grown by $2^{10} = 1024$. The ratio was 1 to 999 at the start. Now it is $1024/999$, so about one cell in two is wild.

*After five brews* the ratio is only $32/999$, or about 3 percent. The brewer may taste nothing yet.
:::

So a brewery has two defences. It starts from a pure line, and it goes back to that line after some brews, before a guest has time.

## From one cell to a vat

How do you fill a vat from one cell? You move it to a larger vessel each time the food runs low, as @fig:b1-16-pure-yeast shows.

::: mechanism mech:b1-16-scale-up (From one cell to a working yeast)
1. One cell is set apart in a sterile medium. All others are left behind.
2. It grows into a small colony or a flask of cells. The line is tested, and a part of it is stored in the cold.
3. The flask goes into a larger closed vessel with sterile food and air. With air, yeast gets more energy from each sugar, so it makes more cells and less alcohol.
4. The cells go into the vat with wort. They use up the oxygen in it, and then they ferment.
5. Some yeast of this vat starts the next one. After a set number of rounds the brewery goes back to the stored line of step 2.

::: figure fig:b1-16-pure-yeast {fig=b1-16-pure-yeast width=1 alt="Five panels. 1: a drop with one oval cell in the accent colour, and four grey cells left outside. 2: a flask with some cells and a small tube, the store. 3: a closed vessel with a stirrer and air bubbles. 4: a tall vat with many cells and rising gas. 5: a second vat. A long arrow runs from the last panel back to the store."}
From one cell to a vat. The accent colour marks the line that comes from the first cell. The cells are drawn much too large.
:::
:::

How many doublings is that? A vat of \qty{100}{L} with ten million cells in each millilitre, an example number, holds $100 \times 1000 \times 10^{7} = 10^{12}$ cells. From one cell that takes $\log_2 10^{12} = 39.9$, so about 40 doublings. Each copy of the DNA can carry a new [[mutation>]], so a pure line slowly gets variety again. The stored sample hardly divides in the cold, so it is the closest thing to the first cell.

::: check chk:b1-16-half-the-sugar
A brewer wants a beer with half the alcohol and uses the same yeast. What should be changed in the wort, and what happens to the volume of the gas?
:::

::: check chk:b1-16-four-lines
Suppose that all four of Hansen's lines had given the same sick beer. Which two explanations would you then have to test next?
:::
