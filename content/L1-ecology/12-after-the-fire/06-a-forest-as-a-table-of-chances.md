---
title: A forest as a table of chances
---

An old birch falls in a wood, and light comes down through the hole. Small trees have stood under it in the shade, and one of them will fill the hole. You cannot say which. But if you look at the young trees under a hundred old ones, you can say how the chances lie. Around 1970 several ecologists saw that this is enough to run a forest forward on paper [@waggoner1970; @horn1974].

We do it now with a small forest of three kinds. All the numbers in this section are an example with made-up numbers.

## The table

Read each row like this: of ten places where a birch stands now, three will hold a birch in the next generation, five an oak and two a beech. A place is the ground under one tree.

| What stands there now | Birch next | Oak next | Beech next | Places in all |
| --- | --- | --- | --- | --- |
| Birch | 3 | 5 | 2 | 10 |
| Oak | 2 | 3 | 5 | 10 |
| Beech | 1 | 1 | 8 | 10 |

Birch seedlings need light, and few of them grow up under a birch. Beech seedlings live long in the shade, so beech mostly follows beech.

Now start after a fire. All of 100 places hold birch. After one generation 30 hold birch, 50 oak and 20 beech. For the next step you go through the three groups one after the other.

| From | Places | Birch next | Oak next | Beech next |
| --- | --- | --- | --- | --- |
| Birch | 30 | 9 | 15 | 6 |
| Oak | 50 | 10 | 15 | 25 |
| Beech | 20 | 2 | 2 | 16 |
| Together | 100 | 21 | 32 | 47 |

::: check chk:l1-12-third-generation
Do the third step yourself. Begin with 21 birch, 32 oak and 47 beech, and write the same table. Fractions of a place are allowed: read them as a mean over many such forests.
:::

## Two starts, one end

@fig:l1-12-forest-table shows eight steps, once from a forest of birch and once from a forest of beech.

::: figure fig:l1-12-forest-table {fig=l1-12-forest-table width=1 alt="Two graphs side by side, each with the number of places out of 100 against the generation from 0 to 8, with one line each for birch, oak and beech. Panel a, start with all birch: birch falls from 100 to 30, 21 and then to about 15, oak rises to 50 and falls to about 20, beech rises from 0 to 65. Panel b, start with all beech: beech falls from 100 to 80, 71 and then to about 65, birch rises from 0 to 10 and to about 15, oak rises from 0 to 10 and to about 20. From the fifth generation on the two graphs look almost the same."}
The same table of chances from two different starts (example with made-up numbers). After five generations you could hardly tell from the shares how the forest began.
:::

Here is the answer to the third question of your prediction: neither has more birch. Both forests end with 15 birch, 20 oak and 65 beech. Look at the gap between them in birch: 100 at the start, then 20, 8 and 3.2. Each step makes it smaller.

::: example ex:l1-12-steady-mix (Why the mix stops at 15, 20 and 65)
Put the mix 15, 20, 65 into the table once more, and count who stands where one generation later.

- Birch: $15 \times 0.3 + 20 \times 0.2 + 65 \times 0.1 = 4.5 + 4 + 6.5 = 15$.
- Oak: $15 \times 0.5 + 20 \times 0.3 + 65 \times 0.1 = 7.5 + 6 + 6.5 = 20$.
- Beech: $15 \times 0.2 + 20 \times 0.5 + 65 \times 0.8 = 3 + 10 + 52 = 65$.

The same numbers come out. Trees still die in each generation. Only the shares stand still.
:::

::: model mod:l1-12-replacement (A forest of replacements) {lean="none: a numerical example with a fixed table, worked by hand"}
Divide the ground into places with one tree each. In each generation the tree of each place is replaced, and the chance of each kind depends on nothing but the kind that stands there now. The table of chances stays the same in all generations.

*What follows.* If each kind can follow each other kind (no zero in the table), and the chances do not change, the shares move towards one steady mix, whatever the start.

*What it leaves out.* The neighbours, the age of the tree, the soil, the arrival of a kind that is not in the table, and any event that hits many places at once.
:::

## What the table takes for granted

"Whatever the start" sounds like an answer to the question of this chapter: the forest always comes back. But the model says so because we put it in: a world with fixed chances forgets its past. Real places remember. Broadbalk and Geescroft differ in their soil, and so in their chances of ash and oak.

What would show that the model is wrong for a wood? Write down the table from the young trees under the old ones, and predict the shares of the next generation. Then compare with a later count, or with old records. If the shares miss by more than chance allows, at least one of the assumptions fails. A good fit would not prove the model: other tables could give the same shares.

Try also what a fire does. Let a fire in each generation burn one fifth of the places and turn them into birch. Then the steady mix is another one, with about 36 birch, 23 oak and 41 beech. So a wood with many birches need not be "on its way" to anything. It may be where its fires keep it.

::: lab lab:l1-12-forest-by-lot (Run a forest with ten slips of paper) {kind=activity kit=kitchen hazard=0 minutes=40 days=1 replicates=2 people=none control="a second forest with the same table and the other start"}
*Question.* Does a small forest also end at 15, 20 and 65 of a hundred?

*Your prediction.* In 20 places the steady mix is 3 birch, 4 oak and 13 beech. By how much will your forest miss these numbers in the sixth generation?

*Work.* Number ten slips of paper from 0 to 9 and put them into a cup. Draw 20 boxes in a row and write B for birch in each. For each box draw a slip, read the next tree and put the slip back. A birch gives birch for 0 to 2, oak for 3 to 7 and beech for 8 and 9. An oak gives birch for 0 and 1, oak for 2 to 4 and beech for 5 to 9. A beech gives birch for 0, oak for 1 and beech for 2 to 9. Write the new row under the old one. Do six generations. Then do the same with a row that starts with beech.

*What could be wrong.* If the slips differ in size, your fingers choose. Fold them alike.
:::

::: check chk:l1-12-stands-still
In the steady mix the share of birch stays at 15 in each generation. Does this mean that the same 15 places always hold a birch? Use the table to say how many of these 15 places still hold a birch after one generation.
:::
