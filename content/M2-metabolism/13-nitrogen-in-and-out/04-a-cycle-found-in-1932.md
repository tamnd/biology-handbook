---
title: A cycle found in 1932
---

Freiburg, 1932. In a small glass vessel floats a slice of rat liver, so thin that oxygen reaches its middle. Dried, it weighs three to five milligrams, less than a grain of rice. The bath around it has 37.5 degrees. For some hours the slice goes on living, and while it lives it takes ammonia out of the fluid and puts urea in.

How does it do that? Urea had been known in urine for more than a century. Nobody knew the steps by which a liver builds it. Hans Krebs, a physician, had learnt to work with slices from Otto Warburg. The medical student Kurt Henseleit worked with Krebs. They did a plain thing: they gave the slices ammonia and added one other substance at a time.

Most of the substances did little. Glycine, alanine, leucine, glutamic acid, tyrosine, creatine and a dozen more did not raise the urea much. Then came ornithine, an amino acid that is not a part of proteins. The slices made urea several times as fast [@krebs1932].

## Too much urea

Does the liver make the ornithine into urea? A sum helps before any test. One ornithine has two nitrogen atoms, and one urea needs two. So one ornithine can give *one* urea at the most. Now add only a trace of ornithine, and count. @fig:m2-13-more-than-its-own shows three such tests.

::: figure fig:m2-13-more-than-its-own {fig=m2-13-more-than-its-own width=1 alt="Three pairs of bars, for 2, 4 and 5 hours: urea without ornithine, 11.2, 41.1 and 61.2 cubic millimetres, and with it, 50.0, 82.8 and 112.8. A small black bar in each group shows what the nitrogen of the ornithine could give: 5.1, 1.7 and 1.7. Above stand 7.6, 24.5 and 30.4."}
Slices of rat liver without and with a trace of ornithine [@krebs1932]. The black bar is the most that the nitrogen of the ornithine could give. The numbers above count the extra urea molecules for each molecule of ornithine.
:::

::: example ex:m2-13-thirty-for-one (Thirty for one)
Take the third test.

*The ornithine.* There was 1 milligram in 100 millilitres, and the vessel held 1.0 millilitre. That is 10 micrograms. Ornithine has a molar mass of \qty{132}{g/mol}, so $10/132 = 0.0758$ micromoles.

*The extra urea.* With ornithine the slice made 112.8, and without it 61.2. The difference is 51.6. The unit is a cubic millimetre of gas, because the urea was turned into carbon dioxide and measured as a gas. One micromole of a gas fills 22.4 cubic millimetres at 0 °C, so $51.6/22.4 = 2.30$ micromoles.

*The ratio.* $2.30/0.0758 \approx 30$.

*Read it back.* Each molecule of ornithine brought about thirty molecules of urea with it, and its own nitrogen is enough for one.
:::

That answers the second question of your prediction. If ornithine were raw material, it would be used up after one urea. So a molecule that has helped to make one urea must be there again to help with the next.

::: evidence ev:m2-13-ornithine-comes-back (Is ornithine used up?)
*Question.* Does ornithine give its nitrogen to urea, or does it help and come back?

*Method.* Krebs and Henseleit put slices of rat liver in a salt solution with ammonia and lactate at 37.5 °C. To some vessels they added ornithine, 1 milligram in 100 millilitres, and they measured the urea after two to five hours [@krebs1932].

*Control.* A slice of the same liver had all the rest and no ornithine. In another test slices had much ornithine and *no* ammonia, and they made hardly any urea.

*Result.* A trace of ornithine raised the urea by 7.6, 24.5 and 30.4 molecules for each molecule added. In a separate test the slices used up 287 units of ammonia and made urea that holds 286. The ornithine fell only by 30 of 1,879 units.

*Rules out.* Ornithine as the source of the nitrogen. The nitrogen of urea came from the ammonia, at least nine tenths of it.

*Open.* The numbers say that ornithine comes back. They do not say through which steps, and part of the urea might be made in some other way.
:::

::: principle prin:m2-13-little-makes-much (A little that makes much must come back) {scope="a substance that takes part in a reaction in fixed whole numbers, in a closed vessel" evidence=ev:m2-13-ornithine-comes-back}
When a small amount of a substance leads to far more product than its own atoms allow, the substance is made again after each round. It is a catalyst, or a member of a cycle.
:::

You met the same thought with glutamate, the taxi. In Chapter 6, The citric acid cycle, it comes a third time: Krebs used it again five years later.

## Closing the ring

If ornithine comes back, where from? One piece was known. An enzyme of the liver, *arginase*, cuts the amino acid arginine with water into urea and ornithine. That is a way *out* of a ring: urea leaves, and ornithine is there again.

What was missing was the way from ornithine to arginine. Arginine is ornithine with one carbon atom and two nitrogen atoms more. That is much for one step. Krebs and Henseleit looked for something in the middle, with one carbon and one nitrogen added, and there was such a substance. It had been found in the juice of water melons and was called *citrulline*. A colleague in Würzburg, a Professor Ackermann, gave them 20 milligrams. It worked as well as ornithine [@krebs1932].

So they closed the ring in three lines:

$$ \begin{aligned} \mathrm{ornithine + CO_2 + NH_3} &\rightarrow \mathrm{citrulline + H_2O} \\ \mathrm{citrulline + NH_3} &\rightarrow \mathrm{arginine + H_2O} \\ \mathrm{arginine + H_2O} &\rightarrow \mathrm{ornithine + urea} \end{aligned} $$

Add them. Ornithine, citrulline and arginine stand on both sides and drop out. What is left is $\mathrm{CO_2 + 2\,NH_3 \rightarrow urea + H_2O}$. The ring turns, and only plain things go in and come out. This is the **urea cycle**, the first cycle that was found in metabolism.

Was it proved? Krebs was careful. Ten years later he still called it a theory and a supposition [@krebs1942]. By then the atoms themselves had begun to answer. In 1940 two groups gave marked bicarbonate, and its carbon turned up in urea [@rittenberg1940] [@evans1940]. Animals that ate heavy ammonia had the heavy nitrogen in the part of arginine that arginase cuts off, and none in the part that stays as ornithine [@baldwin1948].

::: check chk:m2-13-other-half
Liver slices with ammonia get a trace of citrulline in place of ornithine. How many molecules of ammonia do you expect them to use for the *first* urea from each citrulline, and how many for each later one?
:::

## The ring of today

The three lines still stand, but two of them have more steps inside. The nitrogen of the second does not come from ammonia at all. It comes from the amino acid aspartate. And someone has to pay with ATP.

@fig:m2-13-urea-steps has one picture for each step.

::: mechanism mech:m2-13-one-round (One round of the urea cycle)
1. *The first nitrogen gets ready.* In the matrix the enzyme *carbamoyl phosphate synthetase* joins ammonium to bicarbonate and spends two ATP. The product is carbamoyl phosphate. It holds the carbon and the first nitrogen of the urea to come (RHEA:18029).
2. *It is hung on ornithine.* The group goes to the free end of ornithine, phosphate leaves, and citrulline is made. The enzyme is *ornithine transcarbamylase* (RHEA:19513). Citrulline moves out into the cytosol.
3. *The second nitrogen arrives.* Aspartate is joined to citrulline by *argininosuccinate synthetase*. One ATP is split into AMP and two phosphates that hang together, which soon fall apart (RHEA:10932).
4. *The carbon of aspartate leaves.* The enzyme *argininosuccinate lyase* cuts the long molecule. Aspartate leaves its nitrogen behind and goes off as fumarate. What stays is arginine (RHEA:24020).
5. *Urea comes off.* Arginase cuts the end of arginine with water. Urea leaves, and the oxygen in it is that of the water (RHEA:20569).
6. *Back to the start.* Ornithine goes back into the matrix through the same carrier that lets a citrulline out. The ring is closed.

::: figure fig:m2-13-urea-steps {fig=m2-13-urea-steps width=1 alt="Six panels with one grey bar, ornithine. One and two, shaded: a carbon with a full disc is made with two ATP and sits on the bar. Three: aspartate brings a striped disc, one ATP becomes AMP. Four: fumarate leaves. Five: water comes in, and urea leaves with both discs. Six: the bare bar goes back into the shaded room."}
One round in six pictures. The grey bar is ornithine, which stays the same. The full disc is the nitrogen from ammonium, the striped disc the nitrogen from aspartate, and C is the carbon from bicarbonate. Shaded background: the matrix. White: the cytosol.
:::
:::

Follow the grey bar: at the end it is what it was. The equations are those of the database Rhea [@bansal2022], and the rooms are those of the textbook by Nelson and Cox [@nelson2021].

::: compare cmp:m2-13-who-gives-what (Where each atom of urea comes from)
| | Comes from | Joins in | How we know |
| --- | --- | --- | --- |
| carbon | bicarbonate | matrix | marked carbon [@rittenberg1940] [@evans1940] |
| first nitrogen | ammonium | matrix | heavy ammonia [@baldwin1948] |
| second nitrogen | aspartate | cytosol | the enzymes of steps 3 and 4 [@nelson2021] |
| oxygen | water | cytosol | the cut by arginase [@nelson2021] |
:::

What sets the speed? The first enzyme does nothing without a small helper, *N*-acetylglutamate, which is made from glutamate and acetyl-CoA. When many amino acids are broken down, there is more glutamate, more of the helper, and the cycle runs faster [@nelson2021].

The whole ring runs in one organ. In old experiments the liver of a dog was taken out, and the animal made no more urea [@baldwin1948]. The kidneys pass urea on. They do not make it.

::: check chk:m2-13-mark-the-nitrogen
You give a slice of liver ammonium with heavy nitrogen for five minutes. Then you take out the citrulline, the arginine and the urea. In which nitrogen atoms do you look for the mark first? How could the mark reach the second nitrogen of urea later on?
:::

## The other ring

Aspartate goes in at step 3, and at step 4 fumarate comes out. Do you know fumarate? It is a member of the citric acid cycle. So the two rings touch. @fig:m2-13-two-cycles shows how.

::: figure fig:m2-13-two-cycles {fig=m2-13-two-cycles width=1 alt="A ring that crosses the border between a shaded matrix and a white cytosol, with ornithine, citrulline, argininosuccinate and arginine. Ammonium enters in the matrix, urea leaves in the cytosol. Beside it fumarate becomes malate, oxaloacetate and aspartate, which goes back into the ring. A dashed arrow leads from malate to the citric acid cycle."}
Two rings that touch. Fumarate leaves the urea cycle, becomes malate and oxaloacetate, takes a new amino group from glutamate and comes back as aspartate. Malate can also enter the matrix and join the citric acid cycle.
:::

Fumarate takes up water and becomes malate. Malate gives two electrons to NAD and becomes oxaloacetate. Oxaloacetate takes an amino group from glutamate and is aspartate again. So the carbon skeleton of aspartate goes round too, one more taxi.

Now look at the whole stream. The amino groups gather on glutamate. From there two doors lead into the cycle. Through one the nitrogen enters as ammonium, set free by glutamate dehydrogenase. Through the other it enters as aspartate. For each urea one atom must come through each door, and the two meet on one carbon.

::: check chk:m2-13-no-way-back
Suppose that the fumarate of step 4 could not be turned into oxaloacetate again. Which substance would run short in the urea cycle? Which other ring could fill the gap for a time, and what would that ring lose?
:::

So the poison is now in a harmless molecule, and ATP was used to put it there. How much is that in a day?
