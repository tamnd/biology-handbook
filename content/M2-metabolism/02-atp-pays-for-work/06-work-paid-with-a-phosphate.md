---
title: Work paid with a phosphate
---

Glutamate gives a soup its savoury taste. Glutamine is glutamate with one small change, and it tastes of almost nothing. Where glutamate has an oxygen at the end of its side chain, glutamine has $\mathrm{NH_2}$. A cell makes the one from the other with ammonia, for glutamine is one of the twenty amino acids of proteins.

By itself this reaction hardly goes:

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \text{glutamate} + \mathrm{NH_4^+} \rightarrow \text{glutamine} + \mathrm{H_2O}, \qquad \Delta G'^{\circ} = \qty{+14.3}{kJ/mol}. $$ {#eq:m2-02-glutamine-uphill}

The number comes from the reverse reaction, which Theodor Benzinger and co-workers followed to its rest at pH 7 and \qty{25}{°C} [@benzinger1959]. Uphill by 14, with a molecule at hand that falls by 30. Add them, and the sum is $+14.3 - 30.5 = -16.2$ kilojoules per mole. This is [[energy-coupling]], as you know it from Volume F2. On paper it works. But *how*? A cell that splits ATP in one corner and joins glutamate and ammonia in another corner gets warm, and that is all.

## Why heat cannot pay

Heat does work when it flows from a hot place to a cold one. A steam engine has a fire and a cooler. A cell has neither. A warm spot of the size of an enzyme spreads into the water around it in less than a millionth of a second. The whole cell sits at one temperature, and there no wheel turns.

A mixture that was a little warmer would not help either. Warmth makes a reaction come to rest faster, but it moves the point of rest only a little.

So ATP and glutamate must meet. The free energy goes over when *one molecule takes part in both reactions*.

## Two steps on one enzyme

The enzyme glutamine synthetase does it in two steps (RHEA:16169) [@bansal2022]. @fig:m2-02-two-steps shows the molecules before, between and after.

::: mechanism mech:m2-02-two-steps (Glutamine from glutamate, with a phosphate as the go-between)
1. ATP and glutamate lie side by side in the active site. The side chain of glutamate ends in a carboxylate, $\mathrm{-COO^-}$, and ammonia cannot drive an oxygen out of it. One of its oxygens attacks the last phosphorus of ATP.
2. The phosphate has moved over. ADP is left, and glutamate carries a phosphate on its side chain: γ-glutamyl phosphate. Ammonia attacks the carbon that holds it. This is easy now, for the charge is gone, and phosphate is a good [[leaving-group]].
3. The phosphate leaves, and takes with it the oxygen that belonged to glutamate. Glutamine, ADP and phosphate go out into the cell.

::: figure fig:m2-02-two-steps {fig=m2-02-two-steps width=1 alt="Three panels with structures. In a, glutamate with its side chain carboxylate and a coin of ATP with three dots. In b, the side chain carries a phosphate through one of its oxygens, which is marked, and the coin has two dots: ADP. Ammonia comes toward the carbon with a curved arrow. In c, glutamine with an amide in the place of the oxygen, and a free phosphate that holds the marked oxygen."}
Two downhill steps in the place of one uphill step. The changed carbon and the oxygen of glutamate are marked. In c the marked oxygen has left with the phosphate, and this can be tested. The backbone of the amino acid is drawn short, as R.
:::
:::

The first step made glutamate into a molecule that stands *higher* than glutamine. The cell has not pushed glutamate up the hill with heat. It has built a different molecule, from which the way goes down.

## How we know

The cut and the joining might still happen in one stroke, or the ATP might do something else on the enzyme, such as bend it. How would you find out? In the reaction one oxygen of glutamate gets lost. If ammonia drives it out directly, it ends in water. If ATP puts its phosphate on glutamate first, it ends in the phosphate.

::: evidence ev:m2-02-oxygen-goes-with-phosphate (Follow the oxygen)
*Question.* Does the phosphate of ATP touch glutamate on the way to glutamine?

*Method.* In 1956 Paul Boyer, O. J. Koeppe and W. W. Luchsinger took glutamate with a heavy [[isotope]] of oxygen, oxygen-18, in its side chain. They let the enzyme work with ATP and ammonia, and then looked for the heavy oxygen in the products [@boyer1956].

*Control.* The water held no added heavy oxygen. So heavy oxygen in the phosphate can come from glutamate and from nowhere else.

*Result.* The heavy oxygen turned up in the phosphate.

*Rules out.* That the oxygen leaves as water. A phosphate that holds an oxygen of glutamate must have been bonded to glutamate.

*Open.* It does not show that the bonded state lives for any time. The two events could still happen in one stroke.
:::

The last doubt fell to a trap.

::: evidence ev:m2-02-caught-phosphate (Catch the go-between)
*Question.* Is there a moment when glutamate with a phosphate sits on the enzyme, before ammonia comes?

*Method.* Leave the ammonia out. Jon Todhunter and Daniel Purich mixed the enzyme of *E. coli* with ATP, a metal ion and glutamate that carried radioactive carbon. Then they added sodium borohydride. It turns a carbon that carries a phosphate into an alcohol, and it leaves a plain carboxylate as it is [@todhunter1975].

*Control.* Borohydride with free glutamate gives no such alcohol.

*Result.* They found the radioactive alcohol. There was more of it than there were pieces of enzyme.

*Rules out.* That glutamate and ammonia join in one stroke, with no stop on the way. There was no ammonia, and still the first step had been done, again and again.

*Open.* An enzyme without its second substrate may linger where it would hurry in the cell.
:::

This is the pattern of nearly all paid work in a cell. First a phosphate, or the larger piece of ATP with AMP, goes to the molecule that has to change. Then this molecule goes down to the product, and the phosphate leaves. For a pump or a motor the molecule that takes the phosphate, or holds the ATP, is the protein itself, and what changes is its shape. Volume M12 shows such machines at work.

::: principle prin:m2-02-shared-molecule (A shared molecule pays, and not heat) {scope="reactions in water at one temperature, in a cell or a test tube" evidence=ev:m2-02-oxygen-goes-with-phosphate}
A downhill reaction can pay for an uphill one only when both have a molecule or a protein state in common. Two reactions that run side by side in the same water share heat, and at one temperature heat pays for nothing.
:::

::: check chk:m2-02-shared-in-hexokinase
Hexokinase makes glucose 6-phosphate from glucose and ATP. Which molecule carries the free energy from ATP to the product? Is there a go-between, as in glutamine synthetase?
:::

::: check chk:m2-02-heavy-water
Suppose that the experiment with heavy oxygen was done with heavy *water* and common glutamate. Where would you look for heavy oxygen if ATP were split by water first?
:::

::: check chk:m2-02-share-of-pay
Suppose that glutamine is made with no ATP, and that ammonia stands at one mole per litre. At rest, how many glutamates are there for each glutamine? Use @eq:m2-02-glutamine-uphill and $RT$ = \qty{2.48}{kJ/mol}.
:::
