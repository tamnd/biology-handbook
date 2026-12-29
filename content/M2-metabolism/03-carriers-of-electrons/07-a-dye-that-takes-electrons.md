---
title: A dye that takes electrons
---

Torsten Thunberg, a physiologist in Lund in the south of Sweden, wanted to know which substances a tissue can burn. One can measure the oxygen that a piece of muscle takes up, but oxygen comes at the end of a long road. He wanted to see the first step, where the food gives up its hydrogen.

He used a dye. Methylene blue is blue as long as it is empty. When it takes two electrons and a proton, it turns into a colourless form, leucomethylene blue. Shake it with air, and oxygen takes the electrons back and the blue returns. In a tube without air, the fading of the blue is a sign that you can see with your eyes: here something has handed over electrons.

So the dye stands in for the next carrier. On the ladder of @fig:m2-03-ladder it has a rung at about $+0.01$ volts [@jakubowski].

## The tubes

The trouble is that muscle bleaches the dye without any help, because it is full of substances with electrons to give. Thunberg washed them out. He cut frog muscle fine with scissors, shook it with twenty times its amount of water, pressed the water out through a cloth, and did it again, two or three times. The small molecules went away with the water. The enzymes that sit fast in the pieces stayed (@fig:m2-03-thunberg-tubes).

::: figure fig:m2-03-thunberg-tubes {fig=m2-03-thunberg-tubes width=1 alt="Four closed glass tubes with methylene blue and no air. Washed muscle with succinate is colourless. Washed muscle with water, succinate without muscle, and boiled muscle with succinate are blue."}
The logic of the tubes. The blue goes only where living enzyme and succinate are together. A drawing after the methods of Thunberg [@thunberg1920], with boiled muscle as a control from a later textbook [@baldwin1948].
:::

::: evidence ev:m2-03-thunberg (Who hands electrons to the dye?)
*Question.* Can a tissue take hydrogen from a known substance and hand it to a dye, with no oxygen there?

*Method.* Thunberg put 0.2 grams of washed frog muscle into a glass tube with a little methylene blue, a buffer and a salt of one acid, such as succinic acid. He pumped the air out until the water boiled in the vacuum, closed the tube, and kept it at 35 °C. Then he noted when the blue faded [@thunberg1920].

*Control.* The same tube with water in the place of the acid. In other experiments the muscle had been frozen or warmed before.

*Result.* With succinate the dye was often colourless in less than half an hour. With water in its place the blue stayed much longer, and in the end it faded too. The substances that he added did not bleach the dye without muscle.

*Rules out.* It rules out that oxygen is needed for this step, and that the muscle or the acid does it by itself. After a time at \qty{-80}{°C} the muscle still worked with succinate and no longer with citrate, so more than one enzyme is at work.

*Open.* The tube shows that electrons arrived at a dye. It does not show who carries them in the cell. And the first tubes had a hidden fault: tiny bubbles of air got in and worked against the fading, until Thunberg closed the tubes under water.
:::

The last tube in @fig:m2-03-thunberg-tubes, the boiled muscle, is the one that points to an enzyme. Ernest Baldwin has it in his textbook of the 1940s: muscle that has been boiled does not bleach the dye [@baldwin1948].

::: check chk:m2-03-third-tube
Leave the tube without muscle out of the experiment. Which other explanation of the fading can you no longer rule out? And what does the tube with muscle and water rule out?
:::

## What happens in the tube

The enzyme is succinate dehydrogenase. Its carrier is FAD, and FAD does not leave. So the electrons cannot float to the dye. The dye must come to the enzyme (@fig:m2-03-dye-strip).

::: mechanism mech:m2-03-dye-strip (Two hydrogens go from succinate to the dye)
1. *Succinate sits down.* It lies in the pocket with two $\mathrm{CH_2}$ groups close to the ring of FAD. Follow the two red hydrogens.
2. *FAD takes them.* One goes over as a hydride, with two electrons, and one as a proton. FAD is now $\mathrm{FADH_2}$. A double bond is left between the two carbons: succinate has become fumarate.
3. *Fumarate leaves.* The enzyme is full. It cannot take a second succinate before it has got rid of the electrons.
4. *The dye takes the electrons.* Methylene blue touches the enzyme, takes the two electrons with a proton and turns colourless. The enzyme is empty again, as in step 1.

::: figure fig:m2-03-dye-strip {fig=m2-03-dye-strip width=1 alt="Four panels, each with a plum enzyme that holds a diamond, the FAD. One: succinate with two red hydrogens lies next to an open diamond. Two: the hydrogens are on the diamond, now full, and the chain has a double bond. Three: fumarate has left. Four: a dye has turned from blue to colourless, and the diamond is open again."}
One round of succinate dehydrogenase with the dye. Open diamond FAD, full diamond $\mathrm{FADH_2}$. The red hydrogens go from the food to the carrier, and their electrons go on to the dye. Not to scale.
:::
:::

In the cell step 4 is different. In the place of the dye comes ubiquinone, and Chapter 7 goes on from there.

::: example ex:m2-03-dye-balance (Will the blue go completely?)
*The step on the ladder.* From succinate at $+0.03$ volts to the dye at $+0.01$ volts, $\Delta E'^{\circ} = 0.01 - 0.03 = -0.02$ volts. That is uphill.

*The constant.* $\ln K = 2F \Delta E'^{\circ}/(RT) = -1.56$, so $K \approx 0.21$.

*What Thunberg put in.* About \qty{40}{mmol/L} succinate and about \qty{0.05}{mmol/L} dye.

*The balance.* If nearly all the dye is bleached, there is as much fumarate as there was dye, \qty{0.05}{mmol/L}. Then the ratio of colourless to blue is $K \times 40/0.05 \approx 170$.

So more than 99 percent of the dye is colourless at the end, although the standard potential speaks against it. There is so much more succinate than fumarate that the electrons go uphill on paper and downhill in the tube.
:::

This is the lesson of the liver once more. A standard potential tells where equal amounts would stand. The amounts in the tube decide.

## What came of it

Thunberg wrote that an enzyme moves two hydrogens from the acid to the dye, and that muscle has a different enzyme for each kind of acid. Biochemists soon had a list of the acids that tissues can take hydrogen from, and succinate, fumarate, malate and citrate were on it. Less than twenty years later Krebs put these acids into a circle. Chapter 6, The citric acid cycle, tells how.
