---
title: Cells made without a pause
---

Say the word "blood" aloud. It takes about half a second. In this time your bone marrow has made about a million red blood cells, and about as many old ones have left your blood.

Nobody has counted them one by one. But three numbers were measured: how much blood there is, how many cells one drop holds, and how long a cell lives. They are enough.

## How many in one second?

Think of a school with 600 pupils in which each pupil stays six years. If the school keeps its size, 100 new pupils come each year. The rule is short: the number that is there, divided by the time that each one stays, gives the number that must come.

::: example ex:a2-09-cells-per-second (New red cells in one second)
*The reference man.* He has \qty{5.3}{L} of blood, which is 5.3 million cubic millimetres. Each holds 5.4 million red cells [@icrp89]:
$$ 5.3 \times 10^{6} \times 5.4 \times 10^{6} = 2.86 \times 10^{13}. $$
Each cell lives about 120 days, and 120 days are $120 \times 86400 = 10368000$ seconds. So he makes
$$ 2.86 \times 10^{13} / 10368000 = 2.76 \times 10^{6} $$
cells in each second, about 2.8 million.

*The reference woman.* She has \qty{3.9}{L} with 4.8 million cells in each cubic millimetre:
$$ 3.9 \times 10^{6} \times 4.8 \times 10^{6} = 1.87 \times 10^{13}. $$
That makes $1.87 \times 10^{13} / 10368000 = 1.80 \times 10^{6}$ cells in each second, about 1.8 million.
:::

This answers your first prediction: about two million. A second route gives a check. The same report lists the production itself, measured with iron and other labels [@icrp89]. It comes to 3.0 million cells a second for him and 1.8 million for her. A review says about 2.5 million [@slusarczyk2021], and Volume C1 has about three million. The routes differ, and the answers lie close together.

## From the marrow to the spleen

@fig:a2-09-red-cell-life shows where a red cell begins and where it ends.

::: mechanism mech:a2-09-life-of-a-red-cell (The 120 days of a red cell)
1. *Made.* In the red bone marrow a [[stem-cell]] gives a daughter that divides several times. The young cells fill themselves with haemoglobin. At the end each one pushes out its nucleus and slips into the blood.
2. *At work.* The cell goes round the body, about once each minute at rest. It has no nucleus and no plan for new proteins, so it cannot replace what wears out. It gives off small bubbles of its skin, becomes smaller and more dense, and bends less well.
3. *Taken out.* In the spleen, an organ behind the stomach, blood has to pass narrow slits. Large eating cells, the macrophages, sit there and in the liver. They hold the stiff old cells and digest them [@debback2014].
4. *Used again.* The protein is cut into its building blocks. The iron goes back to the marrow for new cells. The coloured ring that held the iron becomes a yellow substance, bilirubin, which leaves the body through the liver and the gut.

::: figure fig:a2-09-red-cell-life {fig=a2-09-red-cell-life width=1 alt=""}
The life of a red cell as a loop. The iron goes round, and the yellow rest of the haem leaves. This is a drawing without a scale.
:::
:::

You have seen that yellow substance. A bruise is blood that has left its vessels under the skin. Macrophages clear it away, and as they take the haemoglobin apart the colour goes from blue and red to green and yellow.

At one round a minute, a red cell goes round the body about $120 \times 1440 = 172800$ times before it ends.

## How do we know that a cell has an age?

Two ideas are possible. The first says that red cells break by chance, as glasses break in a canteen. Then a cell of ten days has the same risk on the next day as one of a hundred days. The second says that red cells wear out, so most of them last for nearly the same time. The mean life can be 120 days in both. To tell them apart, you mark the cells that are made in a few days and watch what becomes of this one group.

::: evidence ev:a2-09-heavy-nitrogen (Do red cells die by chance or by age?)
*Question.* What becomes of a group of red cells that were all made in the same few days?

*Method.* The red part of haemoglobin, the haem, is built from glycine, a small amino acid. David Shemin and David Rittenberg made glycine with the heavy and harmless form of nitrogen, which can be told from common nitrogen by its mass. One of them, Shemin, ate \qty{66}{g} of it within three days. For months they took samples and measured the heavy nitrogen in the haem [@shemin1946].

*Control.* There was no second person. The curve is compared with what each idea predicts. If cells break by chance with a mean life of 120 days, the marked haem falls from the first week on. After 60 days $e^{-60/120} = 0.61$ of it would be left, and it would never drop faster than at the start. If cells wear out, the marked haem stays near its height for months and then falls fast.

*Result.* The mark rose for about three weeks, while the marrow used up the glycine. Then it stayed near its height for more than two months. After that it fell, steepest around day 120. The two authors calculated a mean life of 127 days.

*Rules out.* That chance does most of the work. A curve that stays high and then falls is the sign of age.

*Open.* This was one man. In six people of a later study the red cells lived from about 76 to 120 days, so people differ [@cohen2008]. How a macrophage knows an old cell is still being studied.
:::

## The iron goes round

Each haemoglobin molecule holds four atoms of iron. Iron is heavy, and a body gets little of it from food. So it matters that the old iron is used again.

::: example ex:a2-09-iron-in-a-day (How much iron must go round in a day?)
The reference man has \qty{165}{g} of haemoglobin in each litre of blood, at the age of 18 to 20 years [@icrp89]. In \qty{5.3}{L} that is $165 \times 5.3 = 874.5$ grams.

One mole of haemoglobin weighs about \qty{64458}{g} and holds four moles of iron, each \qty{55.85}{g}. The share of iron is
$$ 4 \times 55.85 / 64458 = 0.003466. $$
So his red cells hold $874.5 \times 0.003466 = 3.03$ grams of iron, about as much as a small nail. One part in 120 is renewed each day:
$$ 3030/120 = 25.25 $$
milligrams. For the reference woman, with \qty{145}{g} in each litre and \qty{3.9}{L}, the same steps give about 16 milligrams.
:::

The gut takes up only 1 to \qty{2}{mg} of iron in a day, and the macrophages give back 20 to \qty{25}{mg} [@camaschella2020]. The two numbers fit our count. A person who loses blood loses this iron as well. That is why blood services ask donors to wait before they give again.

## Who sets the pace?

People who go up a high mountain have more red cells some weeks later. Something in the body measures and answers. It does not count cells but measures oxygen.

The sensor sits in the kidney. When less oxygen reaches certain cells there, they make more of a [[hormone>]] with the name erythropoietin, or EPO for short. The hormone travels in the blood to the bone marrow. There more of the young red cells survive and divide [@jelkmann2011]. After days more red cells carry more oxygen, the kidney measures it, and the hormone falls again. This is a loop with [[negative-feedback]], as in Chapter 2, Staying within limits.

The answer is fast. Six volunteers sat in a chamber with the low pressure of a mountain of \qty{3000}{m}. After about two hours the hormone in their blood had risen, far too soon for a change in the number of red cells [@eckardt1989]. The new cells need days. So in the first hour on the mountain the heart and the breath have to help. Chapter 12, Breathing, goes up with people who live high.

## Pieces of a giant

Platelets have a way of their own to be made. In the bone marrow lies a giant cell, the megakaryocyte. It pushes long arms through the wall into a vessel, and the flowing blood tears the arms into thousands of pieces [@patel2005]. An adult makes about a hundred thousand million platelets each day [@kaushansky2005]. In living mice about half of all platelets came from giants that sat in the lung [@lefrancais2017]. How large this share is in people is not yet known.

::: check chk:a2-09-school-rule
A platelet lives about 10 days, and a cubic millimetre of blood holds 250,000. How many new platelets does each cubic millimetre need in a day?
:::

::: check chk:a2-09-glasses-in-a-canteen
A canteen buys 100 blue glasses on one day. After a year 50 are left, and after two years 25. Did these glasses break by chance or by age? Which answer would you expect for 100 light bulbs that all burn out after about 1,000 hours?
:::

::: check chk:a2-09-kidney-that-fails
In some people both kidneys work badly for years. What do you expect for the number of their red cells, and why?
:::
