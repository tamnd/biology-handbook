---
title: Heat that parts the strands
---

A small quartz cell with a clear liquid stands in a beam of ultraviolet light. The liquid holds a little DNA. A heater warms it by one degree, everybody waits ten minutes, and somebody writes down how much light gets through. Then the next degree. For half a morning the number hardly moves. Then the DNA begins to swallow more light, and a few degrees later the change is over.

Volume F2 told you what happens: the two strands let go of each other. Bases that lie stacked in a helix absorb less light of \qty{260}{nm} than the same bases when they float free. So the absorbance shows how many pairs are still closed. It rises by about 40 percent in all [@marmur1962].

::: definition def:g2-02-dna-melting (Melting of DNA) {lean="none: a term for a change that heat makes"}
The **melting of DNA** is the parting of its two strands by heat. The *melting temperature* $T_\text{m}$ is the temperature at which the rise of the absorbance has come half way. It belongs to a certain DNA in a certain solution.
:::

No bond of the chains breaks, and nothing becomes liquid. Only the weak forces between the strands give way.

## Read the curves

@fig:g2-02-melting shows such curves.

::: figure fig:g2-02-melting {fig=g2-02-melting width=1 alt="Two charts. Panel a: absorbance against temperature for DNA of E. coli at three salt contents. Each curve rises steeply from 1.0 to about 1.4. The rise lies near 70 degrees Celsius with 0.01 moles of salt in a litre, near 87 with 0.10 and near 99 with 1.0. Panel b: 43 dots of melting temperature against the share of G and C, close to a straight line that rises from about 80 to about 100 degrees."}
(a) DNA of *Escherichia coli* with 0.01, 0.10 and 1.0 moles of potassium chloride in a litre. The absorbance is 1 for cold DNA, and the dashed line marks half of the rise. (b) Melting temperatures of DNA from 43 sources, all in the same salt. The line is the one that the authors gave. Points read from the paper [@marmur1962].
:::

Panel (a) shows one DNA three times. Follow the dashed line and read below it: about \qty{70}{°C}, \qty{87}{°C} and \qty{99}{°C}. With a hundred times more salt it melts nearly thirty degrees higher. Each phosphate carries a negative charge, and the two strands push each other away. In salt water a cloud of positive ions gathers round them and weakens the push.

In panel (b) the salt is always the same, and the DNA changes. More G and C means a higher melting temperature. Part of it is the third hydrogen bond, and part is that G-C pairs stack more firmly on their neighbours [@nelson2021]. Julius Marmur and Paul Doty found a straight line for DNA with 25 to 75 percent G and C [@marmur1962]. Their solution had 0.2 moles of sodium ions in a litre, at pH 7.

::: example ex:g2-02-melting-temperature (Predict a melting temperature)
The rule: start at \qty{69.3}{°C}, and add 0.41 degrees for each percent of G and C.

*Forward.* The DNA of *E. coli* has 50.1 percent G and C. So $69.3 + 0.41 \times 50.1 = 89.8$. The curve of that DNA gave 90.5.

*Backward.* An unknown DNA melts at \qty{85.0}{°C} in this solution. Then $(85.0 - 69.3)/0.41 = 38.3$ percent of its bases are G or C.

*A warning.* The number 69.3 belongs to this salt. With far less salt you need another one, some 20 degrees lower. And the rule is made for long DNA. Pieces of a few dozen pairs melt at lower temperatures.
:::

## Why so sudden?

Ice melts at one temperature, and butter goes soft little by little. DNA is close to ice in this. Why?

Think of one closed pair in the middle of a long helix. It lies between two neighbours and is stacked on both. To open it, you have to break its hydrogen bonds *and* lose two stacks. A pair beside an open one has only one stack to lose, so it opens more easily. Each opening helps the next one. So below a certain temperature nearly all pairs are closed, and a little above it nearly all are open.

::: mechanism mech:g2-02-parting (Parting and finding again)
The four steps of @fig:g2-02-parting, for a piece of DNA that is warmed and cooled again.

1. **Closed.** Far below the melting temperature the pairs are stacked and closed. Here and there a pair opens for a moment and closes again.
2. **A bubble.** Close to the melting temperature a stretch with many A and T opens first. The stretches with many G and C still hold on both sides of it.
3. **Apart.** The bubbles grow and run together, and the last closed stretch lets go. Two single strands float away from each other, and both still have their sequence.
4. **Closing.** The liquid cools to some degrees below the melting temperature and stays there. Most meetings of strands lead to nothing. When a few pairs in the right order meet, they hold long enough for the neighbours to close as well, and the helix shuts from there.

::: figure fig:g2-02-parting {fig=g2-02-parting width=1 alt="Four panels with the same piece of DNA of fourteen pairs, G and C at both ends and A and T in the middle. Panel 1, closed: all pairs are joined. Panel 2, a bubble: the six pairs in the middle are open. Panel 3, apart: two single strands. Panel 4, closing: the lower seven pairs are joined again, and the upper parts still stand open."}
Four steps of parting and closing. The strands are drawn flat, without their winding.
:::
:::

If you cool the liquid quickly, step 4 has no time. The strands grab whatever is near, often a stretch of themselves, and stay in a tangle. Warmth a little below the melting temperature is better, because wrong pairs fall apart again there and only the right ones last.

Does heat wipe out the message of a gene? In 1960 Julius Marmur and Dorothy Lane heated DNA that can change bacteria, as in Chapter 1, above its melting temperature. After quick cooling it had lost most of its power. After slow cooling a good part of the power was there again [@marmurlane1960]. So the message is in each strand, and only the partner had gone.

If a strand finds its partner in a soup of millions of others, you can use one strand to search for the other. Many tools of Chapter 13, Cutting and joining DNA, rest on it. The [[polymerase-chain-reaction>|polymerase chain reaction]] of Volume F7 repeats the steps of heating and cooling some thirty times.

And in your cells? At \qty{37}{°C} your DNA stays closed. Yet each cell must open it to copy or to read it. Proteins open a short stretch at a time and pay for it with chemical energy.

::: check chk:g2-02-two-samples
Two DNA samples are in the same solution. Sample X melts at \qty{82}{°C} and sample Y at \qty{94}{°C}. Which has more A and T, and by about how many percent?
:::

::: check chk:g2-02-steam
Somebody says: "At \qty{100}{°C} DNA is always melted." Use panel (a) of @fig:g2-02-melting to say what is missing in this sentence.
:::
