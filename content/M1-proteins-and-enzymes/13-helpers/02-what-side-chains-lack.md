---
title: What side chains lack
---

Open a small toolbox: a hammer, a screwdriver, pliers, a saw. You can do much with it, but not solder a wire. The twenty [[side-chain|side chains]] are a toolbox like that. Chapter 12, Inside the active site, shows what they can do. They hold a substrate, move protons, bring an electron pair and steady a charge. This section is about the things that they do badly. @fig:m1-13-jobs shows four of them.

## Four jobs that need a helper

*Hand over two electrons.* When a cell burns food, electrons go from the food to a carrier, most often two at a time. A side chain has no good place to put them. Cysteine is the exception: two cysteines can give up two electrons and form a bond between their sulfurs, and some enzymes use this. But an electron pair with a hydrogen, a [[hydride-transfer|hydride]], has no home on any of the twenty. The nicotinamide ring of $\mathrm{NAD^+}$ and the [[flavin]] ring take it.

*Take a pair for a moment.* Some reactions break a bond between two carbons, and the electron pair of the bond stays behind on one of them. That makes a [[carbanion]], which costs much energy unless the pair can spread out. What is needed is a ring with a positive nitrogen close by, a place into which a pair can flow and from which it can come back. No side chain offers it to carbon. In F3 you saw [[pyridoxal-phosphate|pyridoxal phosphate]] do this. Thiamine diphosphate does it too, and it has a section of its own below.

*Carry a group from here to there.* A side chain is tied to its protein. A group that is to go from one enzyme to another needs a carrier that can walk. [[acetyl-coa|Acetyl-CoA]] carries two carbons, and [[s-adenosylmethionine|S-adenosylmethionine]] carries one.

*Pull hard with a small charge.* The positive side chains, lysine and arginine, have one positive charge, spread over a bulky group. A zinc ion has two charges in one small ball. It can hold a water molecule in the active site and pull at its electrons. And iron and copper can do what zinc cannot: they change their charge by one and so pass electrons one by one.

::: figure fig:m1-13-jobs {fig=m1-13-jobs width=1 alt="Four panels. One: a six-sided ring with a positive nitrogen takes a hydrogen with two electrons, drawn as two red dots. Two: a five-sided ring with a sulfur and a positive nitrogen; a red arrow brings an electron pair into the ring. Three: a long handle with a sulfur at its end carries a group of two carbons from one plum enzyme to another. Four: a grey zinc ion with two plus signs, held by three plum arms, pulls at a water molecule."}
Four jobs that side chains do badly and helpers do well. (a) The ring of $\mathrm{NAD^+}$ takes a hydrogen with two electrons. (b) The ring of thiamine takes an electron pair and gives it back. (c) Coenzyme A carries a group between two enzymes. (d) A metal ion pulls at a water molecule. The enzyme is plum, the electrons red. Not to scale.
:::

Each helper is good at one kind of chemistry, and not at one reaction. So it can serve in many enzymes, and the protein around it decides which reaction it does there.

## Two families and one more word

Metal ions are one family of cofactors. The organic molecules are the other, and they have the old word to themselves.

::: definition def:m1-13-coenzyme (Coenzyme) {lean="none: a term of chemistry, not a statement of mathematics"}
A **coenzyme** is a cofactor that is a small organic molecule. It takes up electrons, atoms or a group in one step of the work and gives them up in another.
:::

Some coenzymes come and go. $\mathrm{NAD^+}$ enters an enzyme together with the substrate, takes its hydride and leaves again. Others stay in the protein for as long as it lives, because they are held tightly or are joined to it by a bond.

::: definition def:m1-13-prosthetic (Prosthetic group) {lean="none: a term of chemistry, not a statement of mathematics"}
A **prosthetic group** is a cofactor that stays on its protein from round to round, held so tightly that it does not come off in normal work.
:::

The haem of [[haemoglobin>|haemoglobin]] is one: a flat ring with an iron ion in its centre. Haem also sits in catalase, which breaks down hydrogen peroxide, and in the cytochromes, which pass electrons on. It is one and the same helper in three proteins with three jobs. The difference lies in what the protein puts around the ring and which places on the iron it leaves free [@nelson2021].

::: compare cmp:m1-13-comes-and-stays (Two ways to be a helper)
| | Comes and goes | Stays |
| --- | --- | --- |
| Examples | $\mathrm{NAD^+}$, coenzyme A | haem, biotin, most FAD |
| Where it is put right again | in another enzyme | in the same enzyme |
| What passes through a fine filter | most of the helper | hardly any |
| What it is good for | links two enzymes | is there at every round |
:::

The border is not sharp. Between a helper that leaves after each round and one that never leaves lies every degree of tightness, and one coenzyme may be loose in one enzyme and tight in another.

## Loose or tight: how do we find out?

Put the enzyme into a bag with fine pores and hang the bag in a large jar of water. This is dialysis. Small molecules leave the bag through the pores until they are as thin inside as outside, and proteins stay in. A loose helper goes, a tight one stays.

Eduard Buchner and Wilhelm Antoni did this with yeast juice in 1905. They hung it for 24 hours at 0 °C against 1,300 cubic centimetres of water. Afterwards the juice made 0.02 grams of carbon dioxide from sugar. They evaporated the water from the jar and gave its small molecules back: now it made 0.52 grams. With boiled juice it made 0.89 grams [@harden1914]. So most of the helpers of yeast juice are loose. Notice that the helper was not only missing from the bag. They found it again in the jar.

Loose helpers have one weak side. An enzyme and its helper find each other only if both are there in good number.

::: example ex:m1-13-thin-soup (Why does a thin soup of enzyme stop?)
An example with made-up numbers. In a cell a loose coenzyme is present at 1.0 millimole in a litre. Half of the enzyme molecules hold it at 0.10 millimoles in a litre; this is the [[dissociation-constant|dissociation constant]] of Chapter 8, Holding on. There is much less enzyme than coenzyme.

*In the cell.* The part of the enzyme that holds its helper is $1.0/(1.0 + 0.10) \approx 0.91$, about nine of ten.

*In the test tube.* You break the cells and dilute everything a hundred times. The coenzyme is now at 0.010 millimoles in a litre, and the part is $0.010/(0.010 + 0.10) \approx 0.091$, about one of eleven.

*What do you see?* You diluted the enzyme a hundred times, so you expect a hundredth of the activity. What you find is a tenth of that again. Nothing is broken. Add the coenzyme, and the rest comes back.
:::

A tight helper has no such trouble, but it needs a partner that comes to the enzyme and puts it right after each round. You will see one solution in @sec:nad-goes-round and another in @sec:thiamine-takes-the-pair.

::: check chk:m1-13-name-the-job
Name the job from @fig:m1-13-jobs for each case. (a) An iron ion in a cytochrome takes one electron and passes it on. (b) A coenzyme brings a methyl group to DNA. (c) A magnesium ion holds the phosphates of ATP in place.
:::

::: check chk:m1-13-bag-test
An enzyme works as well after two days of dialysis as before. Does this show that it has no cofactor?
:::
