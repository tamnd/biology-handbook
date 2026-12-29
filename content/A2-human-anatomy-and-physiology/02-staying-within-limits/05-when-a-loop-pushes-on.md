---
title: When a loop pushes on
---

In a birth room somebody looks at the clock between two contractions. The gaps get shorter, and the contractions get stronger. Nothing holds them at a set point. This goes on for hours. Then it is over, and a child is there.

## A push that calls for more

Before birth, the muscle of the womb gets tighter from time to time. When it does, it presses the head of the child against the neck of the womb, the *cervix*. The wall there is stretched. @fig:a2-02-loops-that-end follows what comes next. Nerve endings notice the stretch and send signals through the spinal cord to the hypothalamus. From the gland that hangs below it a messenger, *oxytocin*, goes into the blood. The muscle of the womb answers to it with stronger contractions. So the head presses harder [@uvnasmoberg2019].

So a small push has led to a larger push of the same kind. This loop has sensors, a brain and an effector, like that of @sec:a-sensor-a-rule-and-an-answer. But the sign is the other one.

::: definition def:a2-02-positive-feedback (Positive feedback in the body) {lean="none: a term of physiology"}
In **positive feedback in the body**, a change of a condition causes processes that drive the change further in the same direction. The answer runs back to its own cause and makes it larger.
:::

To find the sign of a loop, ask one question: what happens to a small push? In a negative loop it fades. In a positive loop it grows.

The levels in the blood fit the circle. A review of 20 studies found that oxytocin comes in short pulses. Toward the end of labour there are up to 3 of them in 10 minutes. At birth the level is 3 to 4 times as high as before labour [@uvnasmoberg2019]. But the pulses do not match single contractions in time, so the circle is not the whole story. Signals from the child and changes in the muscle itself have a part too. Chapter 15, Reproduction and birth, tells what starts a birth.

## Cut the circle and see

If stretch drives the loop, then an animal that cannot feel the stretch should have weak contractions and slow births. This was tested in mice.

::: evidence ev:a2-02-stretch-and-birth (Does the feeling of stretch drive a birth?)
*Question.* Do strong contractions need the feedback from the stretched wall, or does the womb work through its programme with or without it?

*Method.* The channels PIEZO1 and PIEZO2 open when a cell membrane is pulled, and let ions in. Yunxiao Zhang and co-workers in the laboratory of Ardem Patapoutian removed both genes from the rear half of the body of mice, *Mus musculus*. A small sensor in the womb sent out the pressure during birth, and a camera filmed the cage [@zhang2025piezo].

*Control.* Sisters from the same litters that kept both channels were recorded in the same way. Other mice lacked the channels only in the womb, or only in the nerve cells.

*Result.* Most control mice had all their young within two hours. In the mice without both channels the womb made weaker contractions, the young came further apart, and some births were not finished on the next day. With the loss in one tissue the effect was small. With the loss in both it was large.

*Rules out.* A fixed programme that needs no news from the wall does not fit. The feeling of stretch adds force, both through the nerves and in the muscle itself.

*Open.* Without the channels the births still began, and most of them ended. So other drives exist. And a mouse has many young, one after the other, in a womb of another shape than ours.
:::

## A clot makes its own maker

You cut your finger. Within minutes the bleeding stops, and a red plug sits in the cut. Behind it is a loop that runs faster and faster.

An enzyme called *thrombin* turns a dissolved protein of the blood into threads. Thrombin also switches on the proteins that make thrombin. So a little thrombin leads to more, and more leads to much more. Chapter 9, Blood, goes through the steps one by one.

::: example ex:a2-02-ninety-times (How fast does the loop take off?)
Kathleen Brummel and co-workers followed thrombin in fresh blood of 20 people at 37 °C. In the first 4.6 minutes it was made at a rate of 0.93 nanomoles per litre in each minute. After that the rate was 83.9. The blood clotted at 4.7 minutes. At the end there were 851 nanomoles per litre [@brummel2002].

*The change of pace.* The rate grew by the factor $83.9/0.93 = 90.2$.

*What was there when the clot began.* In the slow time $0.93 \times 4.6 = 4.3$ nanomoles per litre were made. Of the final amount this is $4.3/851 = 0.0051$, about half of one percent. The clot begins with a trace of thrombin.
:::

## A threshold and an end

Why does your blood not turn solid at the first scratch? Go back to the model and change one sign. Let $y$ be the amount of thrombin in some unit. The loop makes new thrombin in proportion to what is there, at a rate $p$. Inhibitors in the blood catch it at a rate $q$. Then
$$ \frac{dy}{dt} = p\,y - q\,y = (p - q)\,y. $$ {#eq:a2-02-push-on}

This is @eq:a2-02-no-load with $q - p$ in the place of $k + g$. The proof of @prop:a2-02-return-to-rest used only that the pull is in proportion, so the solution is $y = y_0\,e^{(p - q)\,t}$. Now there are two cases.

- If $p < q$, the exponent is negative. A small start fades, and nothing happens. This is your blood at almost every moment.
- If $p > q$, the exponent is positive. A small start doubles, and doubles again.

Between the two lies a *threshold*. A careful model of two clotting enzymes with their inhibitors has the same result. Below a certain product of the making rates there is no response at all. Above it the response is explosive [@jesty1993]. A wound lifts the making above the threshold at one place. A step further away, in a healthy vessel, the catching wins.

And how does it end? The equation has no end in it. With $p > q$ it grows for ever, and nothing real does that. So a loop that pushes on always needs something from outside the loop that stops it.

::: compare cmp:a2-02-how-loops-end (Three loops that push on, and what ends them)
| | What grows | What feeds it | What ends it | What is left |
| --- | --- | --- | --- | --- |
| Birth | force of the contractions | stretch of the cervix, oxytocin | the child is born, and the stretch is gone | a womb that gets small again |
| Clot | thrombin | thrombin itself | inhibitors, and blood that flows past | a plug that is taken down later |
| Nerve impulse | charge that flows into the cell | channels that open when charge has come in | the channels shut by themselves | a cell that is ready again |
:::

::: figure fig:a2-02-loops-that-end {fig=a2-02-loops-that-end width=1 alt="Two circles of arrows side by side. Left, birth: a womb in section with the head of a child on the cervix; arrows run from stretch to nerve to brain to oxytocin to contraction and back to stretch. A dashed arrow leads out of the circle to a door, birth. Right, clotting: a cut vessel with a plug; arrows run from a little thrombin to active helpers to more thrombin and back. A dashed way out leads to inhibitors and flow. Below each circle a small curve rises steeply and then falls to zero."}
Two loops that push on. The thick arrows feed the loop, and the dashed arrow is the way out. The curves show the course in outline and have no scale.
:::

Look at the last column. After each of these loops the body is in another state than before. Such a loop turns a small beginning into a complete event. The loops of @sec:the-error-that-stays do the opposite: they turn a large push into a small error. The two kinds also work together. The clot saves the volume of the blood, and that is a condition that negative loops hold.

::: check chk:a2-02-which-sign
Negative or positive feedback? Ask what happens to a small push.

1. The blood gets a little too salty. You get thirsty and drink.
2. A few people in a hall start to clap in step. Others hear it and join in.
3. A baby sucks, and more milk is made. The baby has had enough and stops.
:::

::: check chk:a2-02-below-threshold
In @eq:a2-02-push-on let $p = 3$ and $q = 5$ for each minute. What happens to a small start $y_0$? The wound raises $p$ to 7. How long does it now take until $y$ has doubled?
:::

A loop that holds keeps a value near its set point. But what do we print on the sheet as the right value?
