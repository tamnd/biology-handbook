---
title: The spirals in a sunflower
---

Take a sunflower head that has finished flowering and rub off the dry florets. Under them the fruits stand packed side by side, each with its pointed end down. Your eye finds curved rows in them at once. Some rows curve to the left and some to the right. Mark one row with a pin and count the rows of one kind round the rim until you are back at the pin. Then count the other kind. Often you get 34 one way and 55 the other.

These are strange numbers. In the row 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89 each number is the sum of the two before it. It is called the Fibonacci row. How does a plant come to it? No gene can count to 34.

## One rule

The answer is that nobody counts. In a sunflower head each little flower, a *floret*, begins at a dome as a leaf does, and takes about the same turn from the last one. The turn is close to \ang{137.5}, the *golden angle*.

In 1979 Helmut Vogel wrote down a rule for drawing such a head [@vogel1979]. In words: each floret stands one golden angle further round than the one before, and its distance from the centre grows with the square root of its number. In symbols, floret $n$ stands at the distance
$$ r = c\sqrt{n} $$
from the centre, where $c$ is a fixed length, and at the angle $n \times 137.508$ degrees. The square root is there because of the room. A disc of twice the radius has four times the area, so it must hold four times as many florets of the same size.

::: example ex:p1-04-vogel-places (Where do three florets stand?)
Take a step $c$ of 2 millimetres.

- Floret 100 stands at $2 \times \sqrt{100} = 20$ millimetres.
- Floret 400 stands at $2 \times \sqrt{400} = 40$ millimetres. Four times the number, twice the distance.
- Floret 1600 stands at $2 \times \sqrt{1600} = 80$ millimetres, in a head 16 cm across.
:::

@fig:p1-04-sunflower shows the head that this rule gives. Nothing in the rule says 34 or 55. And yet, count.

::: figure fig:p1-04-sunflower {fig=p1-04-sunflower width=1 alt="Panel a: a disc of 700 dots placed by the rule with the golden angle. They fill the disc evenly. One row of dots that are 34 numbers apart is marked in one colour and curves one way, and one row of dots that are 55 numbers apart is marked in another colour and curves the other way. Panel b: a smaller disc of 300 dots placed with a turn of 135 degrees, three eighths of a circle. The dots stand in eight straight rays with empty wedges between them."}
(a) A drawn head of 700 florets with the turn \ang{137.508}. In the row marked "34 apart" each floret has a number 34 larger than the one before, in the other row 55 larger. (b) The same rule with 300 florets and a turn of \ang{135}, which is 3/8 of a circle.
:::

## Where 34 and 55 come from

Look at one floret near the rim, number 500. Which florets are its neighbours? The ones that stand nearly in the same direction, for their distance from the centre is nearly the same. So we ask: after how many steps do you come back to nearly the same direction?

::: example ex:p1-04-near-returns (Near returns of the golden angle)
After 34 steps the angle has grown by $34 \times 137.508 = 4675.272$ degrees. Thirteen full circles are $13 \times 360 = 4680$ degrees. So floret 534 stands only $4680 - 4675.272 = 4.728$ degrees *before* the direction of floret 500.

After 55 steps it has grown by $55 \times 137.508 = 7562.94$ degrees. Twenty-one full circles are $21 \times 360 = 7560$. So floret 555 stands $7562.94 - 7560 = 2.94$ degrees *past* that direction.

After 21 steps the miss is \ang{7.7} past, after 13 steps \ang{12.4} before, after 8 steps \ang{20.1} past. The steps with small misses are 8, 13, 21, 34, 55, 89, and the misses change sides each time.
:::

There are the numbers. Floret 534 and floret 555 are two of the nearest neighbours of floret 500, one on each side. Your eye joins neighbours. If you go on in steps of 34, you walk along a row that curves one way. There are 34 such rows: one through each of the florets 1 to 34, and floret 35 lies on the first row again. In steps of 55 you walk along a row that curves the other way, and there are 55 of those.

Near the centre of the head a miss of many degrees is only a short way. So you see 13 and 21 rows there, farther out 21 and 34, then 34 and 55. Look for that change in a real head.

And with \ang{135}? Then the miss after 8 steps is zero, by the proposition of the last section. Floret 9 stands exactly behind floret 1, and you get eight rays with waste between them. A turn that is a simple fraction packs badly.

The rule shows *that* one turn is enough to give the numbers, and not how the plant makes the turn.

::: simulation sim:p1-04-vogel (One angle, again and again) {sim=vogel}
The program `vogel` places 500 seeds one after the other, after a model of Helmut Vogel [@vogel1979]. Seed $n$ stands at $n$ times one fixed angle, at the distance $\sqrt{n}$ from the centre. For each seed the program looks for the nearest neighbour and takes the difference of the two numbers. It writes the seeds to `sims/P1/vogel/out/`. With the golden angle, 137.508 degrees, the difference in the outer half is 55 for 172 seeds and 34 for 78 seeds. Both are Fibonacci numbers, and the eye sees 34 spirals one way and 55 the other way. With 138 degrees the differences are 60 and 13, and the two closest seeds stand 1.17 apart in place of 1.60.

*What it leaves out.* The seeds have one size and do not grow, and seed 1 stays at the centre. In a real head the youngest parts are at the centre, and the older ones move out. The angle is put in by hand. No plant measures an angle, and the program does not say how the growing tip comes to it.

*What to change.* In the folder `sims`, run `go run ./P1/vogel -angle 2/5`. The angle is now two fifths of a turn, and the seeds stand in 5 straight rows with empty room between them. Then run it with `-angle 3/8`. Say first how many rows there will be.
:::

## Do real sunflowers obey?

::: evidence ev:p1-04-count-the-heads (657 sunflowers from gardens)
*Question.* How many sunflower heads have numbers from the Fibonacci row?

*Method.* In 2012 the Museum of Science and Industry in Manchester asked the public to grow sunflowers and to send photographs with their counts. Jonathan Swinton, Erinma Ochu and a consortium checked the pictures of 657 heads [@swinton2016].

*Observation.* Nobody treated the plants. The check is in the counting: the counts of the growers were compared with counts on the photographs. In 768 cases the number of rows could be fixed.

*Result.* In 565 cases, or 74 of 100, the number was in the Fibonacci row. Another 67 were of related kinds, such as doubled Fibonacci numbers. That leaves 136 cases, or 18 of 100, with neither.

*Rules out.* That all sunflowers have Fibonacci numbers. It also rules out chance: only ten of the numbers up to 100 are in the row, and they make up three quarters of the counts.

*Open.* A good model has to give the odd heads too, and in the right share.
:::

The other direction needs care too. With a turn of \ang{137} the rule still gives a Fibonacci number, 21, near the rim of a head with 500 florets. So a Fibonacci number in a head does not prove the golden angle.

Does the plant gain something from the golden angle? It packs florets of one size without waste, as @fig:p1-04-sunflower shows. But a dome where each new floret goes to the widest gap ends up near this angle anyway. The question is open [@okabe2015].

::: check chk:p1-04-count-again
You count the rows of a head and find 33 one way. A friend says: "You have made a mistake, it must be 34." What do you do, and what do the counts from Manchester say?
:::
