---
title: Sugar held between two hormones
---

Twenty people sit down to breakfast, one bowl each: cereal, milk and raisins. None of them has diabetes. Under the skin of each sits a thin sensor that measures the sugar in the fluid between the cells every five minutes. On another morning they eat bread with peanut butter instead [@hall2018].

@fig:a2-08-meal-curves shows what the sensors saw. Look at the bowl of cereal first. For a quarter of an hour nearly nothing happens. Then the mean climbs from 4.8 to about \qty{6.8}{mmol/L} at 50 minutes, turns, and is back at its first value after two hours.

::: figure fig:a2-08-meal-curves {fig=a2-08-meal-curves width=1 alt="Two plots side by side with the same axes: minutes after the first bite from minus 30 to 120, and glucose from 3 to 9 millimoles per litre. Panel a, cereal with milk: the mean runs flat at 4.8, rises from minute 15, has its top of 6.8 at 50 minutes and is back at 4.8 at 120. A grey band for the middle half of the people reaches from 5.6 to 7.9 at the top. Panel b, bread with peanut butter: from 4.6 to a top of 5.8 at 45 minutes and 5.0 at the end, with a narrower band."}
Two breakfasts in the same 20 people, aged 25 to 65, without diabetes. The line is the mean, and the grey band holds the middle half of the people. (a) Cereal, milk and raisins, with \qty{54}{g} of carbohydrate. (b) Bread with peanut butter, with \qty{51}{g}. Our own summary of the open data of Hall and co-workers [@hall2018].
:::

Now do the sum of the first question on your paper. The reference man has \qty{5.3}{L} of blood and the reference woman \qty{3.9}{L} [@icrp89].

::: example ex:a2-08-sugar-in-the-blood (Four grams)
A litre of blood with $c = \qty{4.8}{mmol/L}$ of glucose, of which one mole weighs $M = \qty{180}{g/mol}$, holds less than one gram. In the $V = \qty{5.3}{L}$ of the reference man there is the mass
$$ m = c\,V\,M = \qty{4.6}{g}. $$
:::

For the woman the same sum gives \qty{3.4}{g}. That is about one teaspoon of sugar in the whole blood [@wasserman2009]. The bowl holds \qty{54}{g} of carbohydrate, and most of it ends as glucose. If it all went into the blood at once and stayed there, the value would rise more than twelve times. If it spread through all the fluid outside the cells, about \qty{18}{L} in the man, it would still rise by about \qty{16}{mmol/L}. The mean of the twenty people rose by \qty{2.1}{mmol/L}.

So sugar leaves the blood nearly as fast as it comes in. It does not vanish. The liver and the muscles take it up and store it. What tells them to?

## Up with one, down with the other

Follow one breakfast in four steps. The pictures of @fig:a2-08-sugar-strip follow the same order.

::: mechanism mech:a2-08-breakfast (A breakfast and two hormones)
1. *Before the meal.* No sugar comes from the gut. The brain and other organs use glucose all the time, and the liver gives out as much as they use. Beta cells give off a little insulin, and alpha cells give off glucagon.
2. *Sugar comes in.* The glucose in the blood rises. Beta cells take some of it in, burn it, and give off more insulin. Alpha cells give off less glucagon.
3. *The answer.* With more insulin and less glucagon the liver stops giving glucose out and stores it as glycogen. Muscle and fat cells bring glucose carriers to their surface, and glucose flows in [@alberts2023].
4. *The way back.* The glucose falls, and with it falls the reason for the insulin. Glucagon comes back, and the liver gives out glucose again.

::: figure fig:a2-08-sugar-strip {fig=a2-08-sugar-strip width=1 alt="A strip of four panels. In each, a vessel runs from left to right with small hexagons for glucose in it. The liver lies above on the left, a muscle above on the right, the gut below on the left, and an islet below on the right with a light half for beta cells and a dark half for alpha cells. Panel a: few hexagons, an arrow from the liver to the vessel, three triangles above the alpha half. Panel b: many hexagons from the gut, many round dots from the beta half. Panel c: arrows from the vessel into the liver and into the muscle. Panel d: few hexagons again, triangles from the alpha half, and the arrow leads out of the liver."}
The same vessel at four moments of a breakfast. Hexagons are glucose, round dots are insulin and triangles are glucagon. This is a drawing with few molecules, and nothing in it is to scale.
:::
:::

::: definition def:a2-08-insulin (Insulin) {lean="none: a name for a molecule"}
**Insulin** is the hormone of the beta cells of the pancreas, a small protein of 51 amino acids. It lowers the glucose in the blood: the liver stops giving it out, and liver, muscle and fat store it.
:::

::: definition def:a2-08-glucagon (Glucagon) {lean="none: a name for a molecule"}
**Glucagon** is the hormone of the alpha cells of the pancreas, a chain of 29 amino acids. It raises the glucose in the blood, because the liver breaks glycogen down and gives glucose out.
:::

You can recognise a loop of [[negative-feedback]], in which the answer takes away its own cause (Chapter 2, Staying within limits). The islet is the sensor. The hormones are the message. Liver, muscle and fat act. But look closer. The thermostat of a room has one order: heat, or no heat. Here one order pushes down and another pushes up, so the value can be turned from either side.

How fast is the answer? In healthy volunteers in Japan the insulin in the blood after breakfast was highest at 39 minutes, and the glucose at 44 minutes [@tsukuda2009]. The insulin does not wait for the top. It rises with the glucose.

::: evidence ev:a2-08-glucagon-falls (Does glucagon answer to a meal too?)
*Question.* Is insulin the only order that changes after a meal, or does glucagon change as well?

*Method.* Walter Müller and co-workers gave people a large meal of carbohydrate and measured glucagon in the blood with an antibody [@muller1970].

*Control.* A meal of protein, which brings little sugar.

*Result.* In 14 people without diabetes, glucagon fell after carbohydrate from a mean of 126 to 90 picograms in a millilitre. After protein it rose from 121 to 203. In people with diabetes it did not fall after carbohydrate.

*Rules out.* That glucagon is a steady background, and also that it falls after any meal.

*Open.* We read the abstract of this paper only. Why glucagon rises after protein is a question of its own. Insulin rises then too, so glucagon may keep the sugar from falling too low. The numbers of this study do not decide it.
:::

## People differ

Look at the grey band in @fig:a2-08-meal-curves. At 50 minutes after the cereal, a quarter of the people were below \qty{5.6}{mmol/L} and a quarter above \qty{7.9}{mmol/L}. For the bread the band is narrow. The two meals hold nearly the same amount of carbohydrate. The bread meal has more fat, more protein and more fibre, and less sugar. So this trial does not tell which of these makes the curve flat.

A larger study let 153 healthy people from 7 to 80 years wear a sensor at home. Their glucose was between 3.9 and \qty{7.8}{mmol/L} for 96 percent of the time, as a median. The rest of the time it was above or below [@shah2019]. So a high point after a meal is a part of life, and one value outside a range says little. If one of your own values worries you, ask a doctor or a nurse.

## Toronto, and Bucharest before it

Take the loop away now. In one form of diabetes the beta cells are destroyed. Sugar comes in from the gut and also from the liver, and nothing sends it into the stores. The person starves with sugar in the blood. In 1921 many of the people who got it were children, and most of them died within one or two years.

In Bucharest Nicolae Paulescu made an extract of the pancreas and injected it into dogs without a pancreas. Their sugar fell. Paulescu sent in a full paper in June 1921, and it was printed on 31 August, months before any report from Toronto [@paulesco1921; @diem2022]. The extract could not be given to people yet, for it caused fever and hurt at the place of the injection.

In Toronto Frederick Banting, a young surgeon, had the idea to tie off the duct of the pancreas first, so that the juice-making cells would die and leave the islets. John Macleod, professor of physiology, gave the room, the dogs, advice and a student, Charles Best. They began on 17 May 1921. It was hard. Seven of the first ten dogs died within two weeks. On 30 July they gave a dog without a pancreas a first extract, and its blood sugar fell from 0.20 to 0.12 percent within an hour. The dog died the next day [@sharedhistories].

In August they had two dogs without a pancreas. Dog 92 got extract and stayed lively. Dog 409 got none, declined and died. Dog 92 died on 31 August, and Banting wept [@sharedhistories]. In further trials, extracts of liver and of muscle served as controls. They did nothing to the sugar [@diem2022].

In December the biochemist James Collip joined them, for step 3 of @prin:a2-08-four-steps: to clean the extract. The trick was alcohol. In the right strength most proteins of the pancreas fall out of the fluid, and insulin stays in it. With a little more alcohol, over 90 percent, the insulin falls out too, nearly clean.

Now read the two injections of the first page as an experiment.

::: evidence ev:a2-08-first-patient (Was it the extract that helped Leonard Thompson?)
*Question.* Does the extract lower the sugar in a person with diabetes, or was it chance, rest or hope?

*Method.* Leonard Thompson, 14 years old, was in the hospital on a fixed diet. The doctors measured the sugar in his blood and urine before and after each injection [@fisherinsulin; @banting1922].

*Control.* The same boy on the same diet before the injection. By chance there was a second one: on 11 January 1922 he got the crude extract, and from 23 January that of Collip.

*Result.* The crude extract lowered the blood sugar from 0.440 to 0.320 percent, and hardly changed the urine. Collip's extract lowered it from 0.520 to 0.120 percent in a day. The sugar in the urine nearly went away, and so did the ketones, a sign of a body that lives on its fat. Six more patients got better in February.

*Rules out.* That the needle, the bed or the hope of the doctors did it, for these were the same on both dates.

*Open.* One boy is one case, and nobody was treated with an empty injection beside him. The disease had ended in death so surely that the people who lived in the next years settled the matter.
:::

A blood sugar of 0.520 percent is \qty{5.2}{g/L}, or about \qty{29}{mmol/L}. The axis of @fig:a2-08-meal-curves would have to reach three times as high.

Our sources do not say what Leonard Thompson was told or asked before the first injection. Today that would be the first question. He lived for thirteen more years with insulin every day, and died of pneumonia in 1935. Insulin is not a cure. It puts back by hand, some times a day, what the islet does from minute to minute.

## Who found it?

The Nobel Prize of 1923 went to Banting and Macleod. Banting was angry that Best was left out and gave Best half of the money. Macleod gave half to Collip. The patent was sold to the university for one dollar each, so that nobody could keep the method for themselves [@diem2022].

Paulescu got nothing. The Toronto paper even told the results wrongly: it said that one of Paulescu's findings had failed. Best wrote decades later how sorry he was about that [@diem2022]. There is one more thing to say. Paulescu also wrote pamphlets full of hate against Jews and helped to start a movement built on it. Plans to honour Paulescu in Paris in 2003 were stopped for that reason [@deleiva2023]. A person can be right about a dog's blood and wrong about people, and a history has to report both.

::: remark rem:a2-08-two-forms (Two forms of diabetes)
In *type 1* diabetes the beta cells are destroyed, and insulin is missing. In *type 2*, which is far more common, the cells of the body answer weakly to insulin, and in time the beta cells cannot make up for it. @sec:how-little-is-enough tells how the two were told apart in the blood. This book gives no advice on them: ask a doctor or a nurse.
:::

## Read the curves yourself

::: lab lab:a2-08-breakfast-in-the-blood (Read a breakfast in the blood) {kind=data data=meal-curves minutes=60}
*Question.* Two meals hold nearly the same amount of carbohydrate. How much more does the sugar in the blood rise after the one than after the other?

*Your prediction.* Write down: the area under the rise after cereal will be as large, one and a half times as large, or three times as large as that after bread.

*Work.*

1. Open `meal-curves.csv`. Each row holds one meal and one minute, with the mean and the quartiles of 20 people. Take only the rows from minute 0 to minute 120.
2. Subtract the mean at minute 0 from each mean of the same meal. You get the rise. Set a rise below zero to zero.
3. The area under the rise is a sum of strips, each five minutes wide. For each strip multiply the mean of its two ends by 5, and add up.
4. Do the same for the other meal. Divide the two areas.

*What you should see.* The areas are about 116 and 69 millimoles times minutes in a litre, so the ratio is about 1.7. The highest rise is 2.06 and 1.15.

*What could be wrong.* The mean of twenty curves is flatter than most of the single ones, for each person has the top at another minute. The sensor sits in the fluid under the skin, which follows the blood with a delay of some minutes.

*Next.* Which third meal would you add to find out whether the fat, the fibre or the smaller share of sugar makes the curve flat?
:::

Use only the numbers of the file. Do not test meals on yourself or on others for this lab.

::: check chk:a2-08-no-off-switch
Nobody switches the insulin off after breakfast. Why does it fall all the same?
:::

::: check chk:a2-08-only-insulin
Think of an animal with insulin and without glucagon. In which hours of the day would you expect trouble, and of what kind?
:::

::: check chk:a2-08-second-bottle
What would you have concluded if Leonard Thompson had received only the second injection, and no first one twelve days before?
:::
