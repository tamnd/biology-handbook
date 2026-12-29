---
title: The grouse and the worm
---

On the moors of Scotland and northern England lives a round brown bird that eats heather, the red grouse, *Lagopus scotica*. People have hunted it for a long time and written down how many they shot. These hunting books are old, and there are many. One team put together more than 300 series from 289 moors [@haydon2002]. On many of them the numbers rise for some years, crash, and rise again. The mean time from crash to crash on such moors is 8.3 years.

Why should a bird with a whole moor of heather become rare every few years? A cold spring can cause one crash, but cold springs do not come at such even steps. The birds have a guest, a thin worm, *Trichostrongylus tenuis*, that lives in their blind guts, often in thousands [@seivwright2005]. Birds with many worms raise fewer chicks. Did the worms cause the crashes, or did they only sit in birds that were already in trouble?

## A loop with a delay

First see how a worm could do it at all. @fig:l1-10-worm-loop shows the four steps.

::: mechanism mech:l1-10-worm-loop (How a worm can make numbers go up and down)
1. *Many birds, few worms.* The birds breed well, and their numbers grow. The worms in their guts lay eggs, and the eggs fall with the droppings on the moor.
2. *The larvae wait on the heather.* Where birds stand close, more larvae find a mouth. The load of each bird grows, but this takes time.
3. *Many worms, few young.* Birds with a heavy load raise fewer chicks, and more of them die. The numbers fall.
4. *Few birds.* Most larvae now die before a bird eats them. The loads shrink, and the birds breed well again.

::: figure fig:l1-10-worm-loop {fig=l1-10-worm-loop width=1 alt="A strip of four pictures of a moor. Picture a: six grouse stand among heather, and each has a small window in its body with one worm. Picture b: seven grouse, and many small dots, the larvae, sit on the heather. Picture c: four grouse remain, each with many worms in its window. Picture d: two grouse on a wide moor, each with one worm, and few dots on the heather."}
The loop as a drawing with made-up numbers. The worm and its larvae are dark. In (b) the birds are many while the loads still grow. In (c) the loads are high when the birds have begun to fall. After (d) comes (a) again.
:::
:::

The delay is the heart of the matter. If each new bird brought its worms at once, the growth would slow down smoothly and stop. Chapter 7, Limits on numbers, had such a brake. Here the brake comes a year or two late. By then there are too many birds, and the fall goes too far.

You can walk through it with a pencil. Let $G$ be the number of breeding grouse on a square kilometre and $w$ the mean load, in thousands of worms per bird. Take two made-up rules for a year. Each bird leaves $1.5 - 0.25 w$ birds for the next spring, so the worms cost young. The load is multiplied by $G/100$, so it grows where there are more than 100 birds. There is room for 150 birds at most.

| Year | Grouse $G$ | Load $w$ | Birds left by each bird, $1.5 - 0.25 w$ | Factor of the load, $G/100$ |
| --- | --- | --- | --- | --- |
| 0 | 120 | 2.0 | 1.0 | 1.2 |
| 1 | 120 | 2.4 | 0.9 | 1.2 |
| 2 | 108 | 2.9 | 0.78 | 1.08 |
| 3 | 84 | 3.1 | 0.72 | 0.84 |
| 4 | 61 | 2.6 | 0.84 | 0.61 |
| 5 | 51 | 1.6 | 1.1 | 0.51 |

Look at years 2 to 4. The birds already fall while the load is still rising. Go on for some years, and the birds climb back and reach 144 in year 9. @fig:l1-10-worm-model shows twelve years.

::: figure fig:l1-10-worm-model {fig=l1-10-worm-model width=0.9 alt="A line chart. The horizontal axis is the year from 0 to 11 and the vertical axis is the number of grouse on a square kilometre from 0 to 160. The solid line, no treatment, starts at 120, falls to 51 in year 5 and climbs to 150 in year 10. The dashed line, half of the worms removed each spring, rises from 120 to 150 in year 1 and stays there."}
The two made-up rules for twelve years. Solid line: no bird is treated. Dashed line: half of the worms are removed each spring before the birds breed. This is a model and no count of real birds.
:::

The model says more than that a loop is possible. It makes a prediction that can fail: take the worms out, and the crash does not come. It leaves out much: hunting, hawks, cold springs, and the quarrels of the males.

## Taking the worms away

::: evidence ev:l1-10-grouse (Grouse without worms)
*Question.* Do the worms cause the crashes of the grouse?

*Method.* Peter Hudson, Andy Dobson and Dave Newborn worked on moors in northern England whose grouse went up and down. Before a crash was due, birds of some populations got a treatment that kills the worms [@hudson1998].

*Control.* Other populations of the same kind were left as they were.

*Result.* The treatment lowered the loads, and it prevented the crash of the treated populations.

*Rules out.* That the worms only sit in birds that die for another reason. If so, the treatment would change the worms and not the crash.

*Open.* The numbers were read from birds shot by hunters. The test says what happens at a crash. It does not say whether the worms by themselves make the whole round from crash to crash.
:::

This became the textbook case of a parasite that drives its host. Then the test was done again, with another design.

::: evidence ev:l1-10-grouse-again (The same question, counted on the ground)
*Question.* Do worms explain the cycle when one follows whole areas for several years?

*Method.* Stephen Redpath and co-workers took two regions with two areas of one square kilometre in each. In one area of each pair they lowered the worms of the birds, for four years of falling numbers [@redpath2006].

*Control.* The other area of the pair got no treatment.

*Result.* With fewer worms the birds had larger broods and stood at higher density in autumn and spring. But the fall in autumn was weaker in only one of the two regions. The fall in spring was weaker only in the first year. Numbers went down all the same.

*Rules out.* That the worms make the cycle by themselves.

*Open.* Two pairs are few, so an effect of middle size can be missed.
:::

So what else? In autumn the males fight for ground. When males are many and quarrel hard, fewer young males get a place. One team gave 123 males an implant, some with the hormone testosterone and some without anything in it. A year later the males with testosterone had about twice as many worms, 2,013 against 1,069 on average [@seivwright2005]. The two causes hang together: quarrels bring worms, and worms make birds weak in quarrels. A later review of the long studies comes to the same end. Worms are not a necessary cause of the cycle, and worms and the behaviour of the males act together [@martinezpadilla2014].

What would settle it? A test with four treatments: change only the worms, only the quarrels, both, or neither, on several moors each. Nobody has done it in full. It would be large and slow.

::: check chk:l1-10-worms-and-crash
Suppose that nobody had treated any birds, and we knew only this: at each crash the birds are full of worms. Give two explanations for that.
:::

::: check chk:l1-10-late-brake
In the table the load is highest in year 3 and the birds are fewest in year 5. Why not in the same year?
:::

The worm lives in its host for years. The next partner of a plant comes for some seconds, and yet a farm can depend on it.
