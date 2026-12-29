---
title: Each layer takes its share
---

Take three flat jars of blue water, all alike, and set them one behind the other in a red beam. The first jar takes half of the light. How much does the second one take?

Many people say: the other half, and then nothing is left for the third. But the second jar holds the same dye as the first. It meets less light, and it takes half of *what arrives*. So a quarter of the light comes out of the second jar, and an eighth out of the third.

## Equal shares, not equal amounts

@fig:f7-08-stack-of-layers follows the beam. Each layer multiplies the light by the same number. Here the number is one half.

::: figure fig:f7-08-stack-of-layers {fig=f7-08-stack-of-layers width=1 alt="Above, a yellow beam goes through three equal blue layers and gets half as wide in each. Below left, four bars show the share of light after 0, 1, 2 and 3 layers: 1, 0.5, 0.25 and 0.125. Below right, four points on a straight line show the power of ten that is lost: 0, 0.3, 0.6 and 0.9."}
A stack of equal layers, each of which lets half of the light through. The width of the beam stands for the amount of light. The shares fall along a curve, and their logarithms lie on a straight line.
:::

The steps between the bars get smaller and smaller, although each layer holds the same amount of dye. We want a number that goes up by the same step with each layer. Multiplying again and again is the work of powers, so the tool is a logarithm. You know this step from pH, where a power of ten becomes a plain number (Volume F2, Acids and bases).

::: definition def:f7-08-absorbance (Absorbance) {lean="none: a definition; its rule for a stack of layers is a proposition of its own"}
The **absorbance** of a sample is minus the logarithm to base ten of the share $T$ of the light that gets through:
$$ A = -\log_{10} T. $$ {#eq:f7-08-absorbance}
It has no unit.
:::

In words: the absorbance counts how many factors of ten the light has lost. When a tenth gets through, $A = 1$. When a hundredth gets through, $A = 2$. One half is $A = 0.301$, for $10^{-0.301} = 0.5$.

| Absorbance $A$ | 0 | 0.1 | 0.3 | 0.6 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Share $T$ that gets through | 1 | 0.79 | 0.50 | 0.25 | 0.10 | 0.01 | 0.001 |

For the stack of jars the absorbances are 0.301, 0.602 and 0.903. Each jar adds 0.301. That is no accident of the number one half.

::: proposition prop:f7-08-absorbances-add (Absorbances add)
Let layer $i$ of a stack let the share $T_i > 0$ of the light through that reaches it, however much that is. Let no light be scattered or made on the way. With $A_i = -\log_{10} T_i$, a stack of $n$ layers has the absorbance $A_1 + A_2 + \dots + A_n$. So twice the path through the same solution gives twice the absorbance.
:::

::: proof
Send the amount $I_0$ of light into the stack. Behind the first layer there is $I_0 T_1$. The second layer lets the share $T_2$ of this through, so behind it there is $I_0 T_1 T_2$. Go on in this way to the last layer. Behind it there is $I_0 T_1 T_2 \cdots T_n$, and the share for the whole stack is
$$ T = T_1 T_2 \cdots T_n. $$
Each $T_i$ is above 0, so each has a logarithm. The logarithm of a product is the sum of the logarithms:
$$ -\log_{10} T = -\log_{10} T_1 - \log_{10} T_2 - \dots - \log_{10} T_n = A_1 + A_2 + \dots + A_n. $$
For the last sentence, cut the double path in the middle. The two halves are two layers of the same solution and the same length. They have the same absorbance $A$, and the stack has $A + A = 2A$.
:::

This is mathematics. No proof can say whether the tube in your hand obeys the assumptions, and Section 3 is about tubes that do not.

## Three names, three parts

The law of this chapter carries two names, and there are three persons in its story [@gerward2007].

*Pierre Bouguer* wrote in 1729 about light that goes through layers of a clear body. Bouguer saw that equal layers take equal *shares*, so that the light falls by the same factor each time. Bouguer drew the curve and gave no short formula.

*Johann Heinrich Lambert* gave the formula in 1760, with the calculus. So the rule for the *length of the path* belongs to these two.

*August Beer* asked in 1852 about the *amount of dye*. The question was how a strong solution compares with a weak one.

::: experiment xp:f7-08-beer (Beer's red light in coloured salts)
Beer sent red light through solutions of coloured salts in water, in tubes of known length. Beer measured the share that came through for solutions of different strength. The share stayed the same as long as the concentration times the length stayed the same: half the strength in twice the length gave the same darkness. So from one weak solution you can calculate a strong one [@beer1852; @gerward2007; @mayerhofer2020].
:::

Beer did not write the formula that carries this name. The two parts stood in one equation only about 1913 [@mayerhofer2020].

::: law law:f7-08-beer-lambert (The law of Beer and Lambert) {evidence=xp:f7-08-beer lean="none: an empirical law; its rule for layers is a proposition of its own"}
The **law of Beer and Lambert** says that the absorbance of a solution is proportional to the concentration $c$ of the dissolved substance and to the length $\ell$ of the way through it:
$$ A = \varepsilon\, c\, \ell. $$ {#eq:f7-08-beer-lambert}
It holds for light of one colour, for a clear solution that is not too strong, and for a substance that does not change when it is diluted.
:::

The factor $\varepsilon$ (epsilon) is the **molar absorption coefficient**. It says how strongly one mole in one litre absorbs over one centimetre. It belongs to one substance *and* one colour of light: a dye that takes red strongly may take almost no blue.

## How much protein is in the tube?

Proteins are clear to the eye. But ultraviolet light has shorter waves than violet, and some rings in a protein take it up at a wavelength of \qty{280}{nm}. These are the rings of tryptophan and, more weakly, of tyrosine. A [[disulfide-bond>|disulfide bond]] adds a little. Nick Pace and co-workers collected 116 measured values for 80 proteins and found the share of each [@pace1995]:

| What absorbs at 280 nm | Part of $\varepsilon$ in L/(mol cm) |
| --- | --- |
| one tryptophan | 5,500 |
| one tyrosine | 1,490 |
| one disulfide bond | 125 |

So you can calculate the coefficient of a pure protein from its sequence.

::: example ex:f7-08-lysozyme (From a sequence and one reading to a concentration)
Lysozyme from the egg white of a hen has 6 tryptophans, 3 tyrosines and 4 disulfide bonds [@uniprotlysozymehen]. A clear solution of it shows $A = 0.53$ at 280 nm in a cuvette of \qty{1}{cm}. This reading is made up.

*Step 1. The coefficient.*
$$ 6 \times 5500 + 3 \times 1490 + 4 \times 125 = 37970. $$
So $\varepsilon$ is 37,970 litres per mole and centimetre.

*Step 2. The concentration.* Solve @eq:f7-08-beer-lambert for $c$. The absorbance is divided by $\varepsilon$ and by the path:
$$ \frac{0.53}{37970 \times 1} = 1.4 \times 10^{-5}, $$
in moles per litre. That is \qty{14}{\micro mol/L}.

*Step 3. In grams.* A mole of lysozyme is \qty{14305}{g}, so a litre holds $1.4 \times 10^{-5} \times 14305 = 0.20$ grams.

*Step 4. Does it make sense?* The share is $T = 10^{-0.53} = 0.30$. About a third of the light arrives, and the instrument can measure that well.
:::

What did we measure? Light at 280 nm, and nothing else. The step to "lysozyme" needs assumptions: that the protein is pure, that no DNA is in the tube, and that the coefficient is right.

::: check chk:f7-08-no-tryptophan
A protein of 100 amino acids has no tryptophan, 1 tyrosine and no disulfide bond. Its solution shows $A = 0.07$ at 280 nm, and the same mass of lysozyme in each litre shows $A = 1.3$. Is the first tube almost empty?
:::
