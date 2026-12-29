---
title: The enzyme holds the top of the hill
---

Take a thin wooden stick and bend it over your knee. At first it gives a little. Then there is a moment, with the stick bent as far as it will go, when a hair more breaks it and a hair less lets it spring back. A molecule that reacts passes through such a moment too. Some bonds are half broken, others are half made. This arrangement at the top of the energy barrier is the [[transition-state>|transition state]].

You cannot put it in a bottle. It lasts for less than a millionth of a millionth of a second, about as long as one swing of a bond. Then it falls to one side or to the other.

Now imagine an enzyme for breaking sticks. You want a tool with a groove. Which shape do you give the groove: the shape of the straight stick, or the shape of the bent one?

## The groove for a straight stick

The first thought of most people is the straight stick. The tool then grips a straight stick well and holds it tight. It also holds it *straight*. To bend the stick you now have to work against the stick and against the tool.

The groove for the bent stick is the better tool. A straight stick fits into it badly, touches it at the ends, and is held loosely. When it bends it comes to lie against the groove all along, and the grip gets better the further it bends. The tool pays a part of the bending.

Linus Pauling said this of enzymes in 1946. The active region of an enzyme, he said in a talk, fits closely to the strained form of the substrate at the top of the barrier, and not to its normal form [@pauling1946]. He had no picture of any enzyme. He had thought about where the energy must go.

@fig:m1-10-two-ways-to-hold sets the two tools side by side as energies.

::: figure fig:m1-10-two-ways-to-hold {fig=m1-10-two-ways-to-hold width=1 alt="Two energy diagrams. The grey path in both is the reaction in water, with a hill of 90. Left, holds the substrate: the plum path has a deep well and a top that is lower by the same amount, so the climb is still 90. Right, holds the top: the plum path has a shallow well and a much lower top, and the climb is 40."}
Two imagined enzymes, with made-up numbers in kJ/mol. The grey path is the reaction in water. Left: the enzyme holds the substrate and the top of the hill equally well, by 30. The climb is still 90, and nothing is gained. Right: the enzyme holds the substrate by 10 and the top by 60. The climb is 40.
:::

::: example ex:m1-10-two-enzymes (What does each grip buy?)
The numbers are made up. In water the hill is \qty{90}{kJ/mol} high.

*Enzyme A* lowers the bound substrate by 30 and the top by 30. The climb is $90 - 30 + 30 = 90$. It is as long as before. Once the substrate is bound, the reaction is no faster than in water.

*Enzyme B* lowers the bound substrate by 10 and the top by 60. The climb is $90 - 60 + 10 = 40$. The barrier fell by $90 - 40 = 50$ kJ/mol.

With \qty{5.7}{kJ/mol} for each factor of ten, enzyme B gains $50/5.7 = 8.8$ factors of ten. That is about $10^{8.8} = 6 \times 10^{8}$ times.

*The rule.* Only the *difference* between the two grips counts, $60 - 10 = 50$.
:::

Here is the answer to your second prediction. An enzyme that holds its substrate as tightly as possible, and the transition state no better, does nothing for the speed. It would be a protein that binds things, and no catalyst.

::: principle prin:m1-10-top-of-the-hill (An enzyme holds the transition state best) {scope="one reaction step in an active site, compared with the same step in water, at constant temperature; the idea of a transition state is a model" evidence=ev:m1-10-one-side-chain}
An enzyme speeds up a reaction as far as it binds the transition state more tightly than the substrate. The difference between the two binding energies is the drop of the barrier.
:::

## Take one contact away

How can you test a grip on something that lasts for so short a time? Take one contact out of the enzyme and look at what gets worse: the hold on the substrate, or the speed.

::: evidence ev:m1-10-one-side-chain (Which of the two does a contact hold?)
*Question.* Does a side chain in the active site serve to hold the substrate, or to hold the transition state?

*Method.* Tim Wells and Alan Fersht took an enzyme that ties the amino acid tyrosine to its transfer RNA, with ATP as the source of free energy. One of its side chains, cysteine 35, touches the ATP. They changed the gene so that this side chain was gone. Then they measured how tightly the enzyme held ATP and how fast it worked [@wells1986].

*Control.* The enzyme with its side chain, made and measured in the same way.

*Result.* Without the side chain the enzyme held ATP as tightly as before. But the step on the enzyme was ten times slower. From the rates they worked out that the side chain holds the transition state better by 1.2 kilocalories for each mole, about \qty{5.0}{kJ/mol}, and the ATP itself not at all.

*Rules out.* That the contact helps by holding the substrate. Then the hold on ATP would have become weaker. It also makes a general damage to the protein unlikely, because a damaged protein would hardly hold ATP as well as before.

*Open.* This is one contact in one enzyme. Other side chains of the same enzyme help to hold the substrate as well.
:::

Do the two numbers fit? By our rule \qty{5.0}{kJ/mol} is $5.0/5.7 = 0.88$ of a factor of ten, and $10^{0.88} = 7.6$. The paper says ten, and that agrees within the rounding.

Why does the contact do nothing for ATP itself? The likely answer is in the picture of the stick. In its normal shape ATP lies a little too far away from the side chain. When it begins to change towards the transition state, the gap closes.

## Where the grip comes from

What can a protein offer that water cannot? Here is the short list.

- *The partners are already there.* Two molecules in water must find each other and turn the right way. In the active site both lie side by side.
- *Charges are in place.* In many transition states a charge builds up on one atom. A side chain with the opposite charge stands beside it. Water would first have to turn round, and that costs free energy. The protein paid for the order when it folded.
- *A group can lend a hand.* A side chain can hold a proton for a moment, or even make a bond to the substrate and let it go. Then the reaction takes another path with several low hills. Chapter 12, Inside the active site, follows such a path atom by atom.

How tight is the grip in the end? For OMP decarboxylase the numbers of @sec:enzyme-changes-the-time give an estimate. Half of the enzyme would be filled with the transition state at $5 \times 10^{-24}$ moles in a litre [@radzicka1995]. That is three molecules in a litre of water. The number is worked out from rates and was not measured by binding.

If you can make a stable molecule that *looks* like the transition state, the enzyme should seize it and not let go. Such molecules exist, and some of them are medicines. Chapter 14, Blocking an enzyme, tells their story.

No designer shaped these grooves. Over a long time, cells whose enzyme held the top of the hill a little better grew a little faster and left more descendants. Small gains of a few kilojoules, one after the other, add up to 97.

::: check chk:m1-10-tight-binder
A protein is found that holds urea a thousand times more tightly than urease does. Does it break down urea faster? Explain with the picture of the stick.
:::

::: check chk:m1-10-both-by-forty
An enzyme lowers the bound substrate by \qty{15}{kJ/mol} and the transition state by \qty{55}{kJ/mol}. How many factors of ten does it gain?
:::
