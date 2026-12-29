---
title: Binding comes to rest
---

Think of one empty cup on the skin of the yeast cell. Molecules of scent knock about in the water around it, and at some moment one of them falls in. It is held by weak contacts, and after some minutes it shakes loose. The cup is empty again.

One cup is a matter of chance, but 13,000 of them are a crowd that you can count. Two flows run at the same time: free cups that catch a molecule, and full cups that lose one. When the two are equal, the number of full cups stands still.

## Words, boxes and arrows

A molecule that is held by a larger one is its [[ligand>]], and a protein that holds a signal is a [[receptor>]]. We follow three concentrations:

- $L$, the free ligand in the water;
- $C$, the pairs, that is, receptors with a ligand in them;
- $R_\mathrm{T}$, all receptors, free or full. This number stays the same, so the free ones are $R_\mathrm{T} - C$.

*Flow in.* Each free receptor meets ligand more often when there is more ligand. So the flow of new pairs is $k_\mathrm{on}\,L\,(R_\mathrm{T} - C)$, where $k_\mathrm{on}$ is a [[rate-constant>]].

*Flow out.* Each pair has the same chance to break in the next second, whatever happens around it. So the flow is $k_\mathrm{off}\,C$.

The change is what comes in minus what goes out, which is a [[rate-equation]]:

$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_\mathrm{on}\,L\,(R_\mathrm{T} - C) - k_\mathrm{off}\,C. $$ {#eq:f5-06-binding}

Check the units. $C$ is in mol/L, so the left side is in mol/L per second. On the right, $k_\mathrm{off}$ is in 1/s. The product of two concentrations stands beside $k_\mathrm{on}$, so that is in L/(mol s). @fig:f5-06-receptor-flows (a) draws the same sentence.

::: figure fig:f5-06-receptor-flows {fig=f5-06-receptor-flows width=1 alt="a: two boxes, free receptors and pairs, with solid arrows for binding and leaving, and dashed arrows with a plus from ligand and from each box. b: receptors per minute against full receptors out of 1,000. The leaving line rises from 0 to 66. Three binding lines start at 33, 66 and 132 and cross it at 333, 500 and 667."}
Binding as two flows. (a) Boxes and arrows: solid arrows are flows, dashed arrows are influences. (b) The same flows for 1,000 receptors of yeast. The three binding lines are for 11.2, 22.4 and \qty{44.8}{nmol/L} of ligand. Where the lines cross, nothing changes any more.
:::

## Fill a table by hand

For alpha-factor and its receptor the two rate constants have been measured [@raths1988]: $k_\mathrm{on} = \qty{4.9e4}{L/(mol.s)}$ and $k_\mathrm{off} = \qty{1.1e-3}{1/s}$. Take \qty{22.4}{nmol/L} of ligand. Then $k_\mathrm{on} L$ is \qty{1.1e-3}{1/s} as well. That is 0.066 in one minute, for both steps. In words: out of 1,000 free receptors 66 fill up in a minute, and out of 1,000 full ones 66 become empty. Start with 1,000 empty receptors.

| Minute | Full | Free | New pairs, 0.066 of the free | Lost pairs, 0.066 of the full |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 1,000 | 66 | 0 |
| 1 | 66 | 934 | 62 | 4 |
| 2 | 123 | 877 | 58 | 8 |
| 3 | 173 | 827 | 55 | 11 |
| 4 | 216 | 784 | 52 | 14 |

(Rounded for print only.) Go on, and the last two columns meet at 33, when 500 are full and 500 are free.

## The level at rest

You do not need the table to find the level.

::: derivation der:f5-06-level (The level of the pairs at rest) {lean="none: a few lines of algebra with positive rate constants"}
Set the flow in equal to the flow out:
$$ k_\mathrm{on} L\,(R_\mathrm{T} - C) = k_\mathrm{off}\,C. $$
Divide both sides by $k_\mathrm{on}$ and write $K_\mathrm{d} = k_\mathrm{off}/k_\mathrm{on}$:
$$ L\,(R_\mathrm{T} - C) = K_\mathrm{d}\,C. $$
Multiply out the left side, and bring both terms with $C$ to the right:
$$ L\,R_\mathrm{T} = K_\mathrm{d}\,C + L\,C = (K_\mathrm{d} + L)\,C. $$
Divide by $K_\mathrm{d} + L$:
$$ C = R_\mathrm{T}\,\frac{L}{K_\mathrm{d} + L}. $$ {#eq:f5-06-level}
:::

The number $K_\mathrm{d}$ is the [[dissociation-constant>]] of the pair. It is a concentration.

Try three cases.

- *Little ligand.* When $L$ is much smaller than $K_\mathrm{d}$, the bottom is nearly $K_\mathrm{d}$, and $C \approx R_\mathrm{T} L/K_\mathrm{d}$. Twice the ligand gives twice the pairs: a straight line.
- *As much as $K_\mathrm{d}$.* Then the share is $L/(L + L)$, one half.
- *Much ligand.* When $L$ is much larger than $K_\mathrm{d}$, the fraction is nearly 1, and nearly all receptors are full. More ligand finds no free place.

So the bend has a plain cause: the receptors are limited, and a full one cannot take a second ligand.

## Two ways to one number

A laboratory can test this. The constant $K_\mathrm{d}$ can be found from the two rates and also from the level at rest, with no clock at all. If the model is right, both must agree.

::: evidence ev:f5-06-two-ways (Do the rates and the level at rest give the same constant?)
*Question.* Does alpha-factor bind to its receptor as one ligand to one cup, with all cups alike?

*Method.* S. K. Raths and co-workers made alpha-factor radioactive. They followed how fast it bound to yeast cells of kind *a* and how fast it left. In a separate test they measured how much was bound at rest for many concentrations [@raths1988].

*Control.* Scent without a label and related peptides competed for the same cups. So the counts came from the receptor.

*Result.* The rates were \qty{4.9e4}{L/(mol.s)} and \qty{1.1e-3}{1/s}, so their ratio is \qty{2.2e-8}{mol/L}. The level at rest gave \qty{2.3e-8}{mol/L}. The cups did not influence each other.

*Rules out.* A cup that needs two ligands, or cups that help each other much, would have given a level curve of another shape.

*Open.* An earlier paper had \qty{6e-9}{mol/L}, and a later one also found half of the receptors bound at about \qty{6}{nmol/L} [@yi2003]. The cells and the methods were not the same, and which difference matters is not settled here.
:::

## What we left out

The equation treats $L$ as a fixed number. But each pair takes one ligand out of the water. Does that matter?

::: estimate est:f5-06-ligand-used (Do the cells drink up the scent?)
Take a cloudy culture with $10^7$ cells in each millilitre, which is $10^{10}$ in a litre. Half of the 13,000 receptors are full, so the pairs in one litre are $10^{10} \times 6500 = 6.5 \times 10^{13}$. Divide by the Avogadro constant: $6.5 \times 10^{13} / \const{N_A} = \qty{1.1e-10}{mol}$. In one litre that is \qty{0.11}{nmol/L}, one part in 200 of the \qty{22}{nmol/L} in the water. The model may keep $L$ fixed.
:::

With a thousand times as many cells this would fail. An assumption of this kind comes back in @sec:when-the-enzyme-shortcut-fails, and there it breaks.

::: check chk:f5-06-still-moving
At rest the number of full receptors does not change. Does a single receptor still change? Which two numbers are equal?
:::

::: check chk:f5-06-three-quarters
At which ligand concentration, in units of $K_\mathrm{d}$, are three quarters of the receptors full? And nine tenths?
:::
