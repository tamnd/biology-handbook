---
title: Where did the ten kilograms go?
---

Hold a bottle of cooking oil. A litre of it weighs a little over nine hundred grams, and you can see it, pour it and drop it on the floor. The fat of an animal is much the same substance. When an animal has used up a kilogram of it, there must be a kilogram of something somewhere else. Atoms do not vanish in a reaction (Volume F2, Balance). So the question of the 150 experts is a question of chemistry, and you can answer it with a pencil.

## What a fat is made of

Almost all fat in the body, and almost all oil in a bottle, is one kind of molecule. Volume F3 built it: three [[fatty-acid|fatty acids]], each joined to one glycerol by an [[ester]] bond.

::: definition def:m2-11-triacylglycerol (Triacylglycerol) {lean="none: a name of a class of molecules, not a statement of mathematics"}
A **triacylglycerol** is one glycerol with three fatty acids joined to it by ester bonds. *Fat* in this chapter means triacylglycerol, solid or liquid. A blood test may call it *triglyceride*.
:::

The three fatty acids are seldom the same, so a real fat is a mixture. For a balance you need one formula, and it can be a mean. A usual mean for human fat is $\mathrm{C_{55}H_{104}O_6}$ [@meerman2014]. Look at its six oxygen atoms among 55 carbons. A fat is mostly carbon and hydrogen, almost like petrol, and nearly all the oxygen that burns it must come from outside.

## Balance it

Burn one molecule of it completely. All carbon leaves as carbon dioxide and all hydrogen as water:

$$ \mathrm{C_{55}H_{104}O_6 + 78\,O_2 \rightarrow 55\,CO_2 + 52\,H_2O}. $$

Count the oxygen to see that 78 is right. On the right stand $110 + 52 = 162$ oxygen atoms. Six come from the fat, so 156 come from the air, and those are 78 molecules.

::: example ex:m2-11-ten-kilograms (From ten kilograms of fat to what?)
*Moles of fat.* The molar mass is \qty{861.4}{g/mol}. Ten kilograms are $10000/861.4 = 11.61$ moles.

*Oxygen.* $11.61 \times 78 = 905.5$ moles, and with \qty{32.00}{g/mol} that is \qty{29.0}{kg}.

*Carbon dioxide.* $11.61 \times 55 = 638.5$ moles, and with \qty{44.01}{g/mol} that is \qty{28.1}{kg}.

*Water.* $11.61 \times 52 = 603.7$ moles, and with \qty{18.02}{g/mol} that is \qty{10.9}{kg}.

*Check.* In: $10.0 + 29.0 = 39.0$. Out: $28.1 + 10.9 = 39.0$ kilograms.
:::

That is the balance that Ruben Meerman and Andrew Brown printed in 2014 [@meerman2014]. The oxygen weighs almost three times as much as the fat, and most of what comes out is a gas.

But the 28 kilograms are not all "the fat". Most of that mass is oxygen from the air. So ask a sharper question: of the atoms that were in the fat, how many leave each way? All 55 carbon atoms leave in the gas, and all 104 hydrogen atoms in the water. The six oxygen atoms can go either way. Meerman and Brown shared them two to one, as oxygen is shared in $\mathrm{CO_2}$ and $\mathrm{H_2O}$: four with the carbon and two with the hydrogen. Then 84 percent of the mass of the fat leaves as carbon dioxide and 16 percent as water. For ten kilograms that is 8.4 and 1.6 kilograms, as in @fig:m2-11-two-scales.

::: figure fig:m2-11-two-scales {fig=m2-11-two-scales width=1 alt="Two balances with level beams. Balance a: on the left pan a coloured block, 10 kilograms of fat, and a white block, 29 kilograms of oxygen. On the right pan a block of 28 kilograms of carbon dioxide, less than a third of it coloured, and a block of 11 kilograms of water, about a seventh of it coloured. Balance b: on the left pan 10 kilograms of fat, on the right pan 8.4 kilograms as gas and 1.6 kilograms as water, all coloured."}
The mass of ten kilograms of fat, before and after. The colour marks atoms that came from the fat, and white marks oxygen from the air. The area of a block goes with its mass.
:::

So most of the fat goes *out through the nose and mouth*. The lungs are the main organ through which its matter leaves the body. The water leaves too, in breath, urine and sweat, mixed with all the other water that comes and goes.

This is a balance of atoms and no plan for anybody. It says what fat becomes when it is burned. It does not say how much fat a body should have.

::: check chk:m2-11-heavier-out
The carbon dioxide and the water weigh almost four times as much as the fat. A friend says that this breaks the law that mass is kept. What do you answer?
:::

::: simulation sim:m2-11-fatloss (Where the atoms of fat go) {sim=fatloss}
The program `fatloss` burns a fat with oxygen and counts the atoms. The formula $\mathrm{C_{55}H_{104}O_6}$ stands for the mixture in the human body [@meerman2014]. One molecule takes 78 molecules of oxygen and gives 55 of carbon dioxide and 52 of water. So 10 kg of fat take 28.97 kg of oxygen and give 28.10 kg of carbon dioxide and 10.87 kg of water. Of the fat's own mass, 84.1 percent leaves as carbon dioxide and 15.9 percent as water. This last count needs a rule for the six oxygen atoms of the fat. Carbon dioxide and body water exchange their oxygen [@lifson1949], so no atom belongs to one of them. The rule of the authors gives four atoms to carbon dioxide and two to water. The program writes its tables to `sims/M2/fatloss/out/`.

*What it leaves out.* This is a balance of atoms, and it gives no advice on weight or diet. It has no body, no energy and no time in it. It says in which form the atoms leave, and not what makes them leave: a person who breathes faster burns no more fat. In a body some carbon can also leave in other forms, such as ketone bodies.

*What to change.* In the folder `sims`, run `go run ./M2/fatloss -rule 0`, so that all six oxygen atoms go to water. The share of carbon dioxide falls to 76.7 percent, and with `-rule 1` it rises to 87.8. Most of the mass leaves as carbon dioxide with each rule. Then run it with `-fat C57H104O6`, the main fat of olive oil, and see how little the masses change.
:::

## How much is in a breath?

Nobody sees the gas leave. How much is it?

::: estimate est:m2-11-a-night-of-breath (What leaves while you sleep?)
*A number to start from.* Meerman and Brown give about 590 grams of carbon dioxide a day for a person of 75 kilograms at rest [@meerman2018].

*Eight hours.* $590 \times 8/24 \approx 197$ grams.

*The carbon in it.* Of 44 grams of carbon dioxide 12 are carbon. So $197 \times 12/44 \approx 54$ grams of carbon leave in one night.

*Read it with care.* Not all this carbon was fat. Some was sugar and some was protein. The food of the next day brings carbon back, and in a person of steady weight as much comes in as goes out.
:::

Can one tell from outside whether fat or sugar is burned? Yes, from the gases. For each fat molecule 55 carbon dioxide molecules come out and 78 oxygen molecules go in, and $55/78 = 0.71$. For glucose the equation is $\mathrm{C_6H_{12}O_6 + 6\,O_2 \rightarrow 6\,CO_2 + 6\,H_2O}$, and the ratio is $6/6 = 1.00$. This ratio of gases is called the *respiratory quotient*. Sugar already carries much oxygen of its own, and fat has little.

::: lab lab:m2-11-mass-of-a-fat (Which fat makes more water, olive oil or butter?) {kind=data data=fatty-acids-of-two-foods minutes=45}
*Question.* 100 grams of olive fat and 100 grams of butter fat are burned completely. Which one gives more water?

*Your prediction.* Olive oil is rich in oleic acid, with 18 carbon atoms and one double bond. Butter has more short chains and fewer double bonds. Write down which one gives more water, and by how much.

*Steps.*

1. *With a pencil.* Let one molecule stand for each fat. Olive oil: one palmitic and two oleic acids on glycerol, $\mathrm{C_{55}H_{102}O_6}$. Butter: one butyric acid with 4 carbon atoms, one myristic with 14 and one palmitic with 16, $\mathrm{C_{37}H_{70}O_6}$. Balance both equations. Calculate the water from 100 grams of each.
2. *With a computer.* Open `fatty-acids.csv`. It lists the grams of each fatty acid in 100 grams of the food, as measured by the United States Department of Agriculture [@usda2020].
3. Turn grams into moles. A fatty acid with $n$ carbon atoms and $d$ double bonds is $\mathrm{C}_n\mathrm{H}_{2n-2d}\mathrm{O_2}$. Find the mean number of carbon and of hydrogen atoms for one acid.
4. Three mean acids and one glycerol, $\mathrm{C_3H_8O_3}$, less three water, make the mean fat. Balance it, and calculate the water again.

| Fatty acid | Formula | Olive oil, g in 100 g | Butter, g in 100 g |
| --- | --- | --- | --- |
| butyric | C₄H₈O₂ | 0 | 2.04 |
| myristic | C₁₄H₂₈O₂ | 0.01 | 7.15 |
| palmitic | C₁₆H₃₂O₂ | 12.1 | 21.2 |
| stearic | C₁₈H₃₆O₂ | 2.59 | 7.42 |
| oleic and like it | C₁₈H₃₄O₂ | 67.8 | 15.0 |
| linoleic and like it | C₁₈H₃₂O₂ | 8.40 | 2.25 |
| all others in the file | many | 2.6 | 10.3 |

*From grams to an answer.* The pencil gives 106.9 grams of water for olive oil and 103.2 grams for butter, so olive oil seems to win. The full file gives 105.9 and 105.7 grams. That is a tie. Shorter chains have more oxygen in each gram, and this lowers the water. Fewer double bonds mean more hydrogen, and this raises it. In butter both are true, and they cancel.

*What could be wrong.* One molecule was a poor picture of butter, which has more than twenty fatty acids. The food tables are means of 36 samples of oil and 13 of butter, and a cow on grass gives another fat than a cow on hay.
:::

::: check chk:m2-11-which-gas
A mouse sits in a glass vessel. In one hour it takes in 0.100 litres of oxygen and gives out 0.075 litres of carbon dioxide. Is it burning mostly sugar or mostly fat? Which substance have you left out?
:::

You know now what goes in and what comes out. The equation has one arrow, and in a living cell there is no flame. A fat droplet lies in one cell, the oxygen is used in another, and between them lie a blood vessel, two membranes and a long row of steps.
