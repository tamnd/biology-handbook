---
title: A cup of silica for two
---

A diatom is an alga that lives in a glass box. Its wall is made of silica, the matter of window glass, and it takes the silica from the water. In a lake in spring the diatoms can use up so much of it that new cells cannot build their walls.

Two of them share many lakes. *Asterionella formosa* has thin cells that hang together in a star. *Ulnaria ulna*, called *Synedra ulna* in the papers and in this chapter, is a long needle that floats by itself (@fig:l1-08-two-diatoms). A star and a needle can drift past each other all day and nothing happens. Can they compete?

::: figure fig:l1-08-two-diatoms {fig=l1-08-two-diatoms width=0.95 alt="Three panels. Panel a: a star of eight thin cells joined at the centre, each cell about 80 micrometres long, with a scale bar of 50 micrometres. Panel b: one long needle, about 200 micrometres long and slightly wider in the middle, at the same scale. Panel c: a bar chart of the silica that each species leaves in the water when it grows by itself. Asterionella leaves 1.0 micromole per litre and Synedra 0.4 micromoles per litre."}
Two diatoms that take silica from the same water. (a) and (b) are drawings at one scale; real cells are 40 to 130 micrometres long in the star and 50 to 350 in the needle. (c) The silica left in the water when each species has grown by itself for a long time, at 24 °C. The loss was 11 percent of the cells per day. Each bar is one value, measured by Tilman and co-workers and given in @siegel1998.
:::

## A flask that never runs out

David Tilman and co-workers grew the two in flasks. A slow pump added fresh water with silica, and the same amount of water ran out, with cells and all. The cells must grow at least as fast as the outflow carries them away, or they disappear.

First each species grew by itself. The cells took silica, and the level in the water fell until growth and loss were equal. There it stayed. At 24 °C *Asterionella* brought it down to 1.0 micromoles of silica per litre, and *Synedra* to 0.4 [@siegel1998].

Now put them together. *Synedra* goes on taking silica until the level is below 1.0, and there *Asterionella* loses more cells than it makes. It does not matter that *Synedra* never touches it. *Synedra* has emptied the cup to a depth that the other cannot reach.

::: evidence ev:l1-08-tilman (Does the species that leaves less silica win?)
*Question.* Can we say which of two algae wins, from flasks in which each grows by itself?

*Method.* The growth of both diatoms was measured at many levels of silica and at several temperatures from 4 °C to 24 °C. Then both were put into one flask, in different mixtures at the start, and followed [@tilman1981].

*Control.* The flasks with one species.

*Result.* The measurements predicted that *Asterionella* wins below 20 °C and *Synedra* above, and so it happened. At 24 °C *Synedra* took over from three different mixtures at the start [@siegel1998].

*Rules out.* A lucky start. The winner was the same whether it began as the common species or as the rare one. It also rules out a fight, because these cells have nothing to fight with.

*Open.* At 20 °C the measured needs of the two did not differ, and yet *Synedra* won each time. The needs were not known well enough there, or something else counted too. A flask has one resource and no animals that eat algae; a lake has both.
:::

This is competition through a resource. Nobody is pushed, and the loser fails to replace the cells that it loses in any case. Two maples whose roots draw on the same water compete in this way.

## Which one leaves less?

Here is an example with made-up numbers. Each day the outflow takes one fifth of the cells of both species, so the loss is 0.2 per day. The table gives the growth of each species per head and per day, and what remains after the loss. @fig:l1-08-lowest-level draws both species.

| Silica in the water (micromoles per litre) | A grows | A minus loss | B grows | B minus loss |
| --- | --- | --- | --- | --- |
| 8 | 0.67 | +0.47 | 0.53 | +0.33 |
| 4 | 0.50 | +0.30 | 0.48 | +0.28 |
| 2 | 0.33 | +0.13 | 0.40 | +0.20 |
| 1 | 0.20 | 0 | 0.30 | +0.10 |
| 0.5 | 0.11 | -0.09 | 0.20 | 0 |

Read it from the top. In rich water A grows faster and gains on B. As the cells use silica, the level falls, and you move down the table. Below a level of about 3.5 the order turns round. At 1.0 species A stands still while B still gains, so the level goes on falling. At 0.5 B stands still too, and A shrinks by 9 percent a day. The level stays at 0.5, and A goes.

The rule that made the second and the fourth column is simple. In rich water a species grows at its highest rate $r_{\max}$. At one level of the resource, called $k$, it grows at half that rate. Between these it grows at $r_{\max} R/(k + R)$, where $R$ is the level of the resource. For A the highest rate is 1.0 per day and $k$ is 4; for B they are 0.6 per day and 1.

::: model mod:l1-08-lowest-level (The lowest level at which a species can stay) {lean="none: a model of growth on one resource, a definition with one line of algebra"}
With the loss rate $m$ per head, the growth rate per head of a species is

$$r = \frac{r_{\max} R}{k + R} - m.$$

It is 0 at the level $R^{*}$, where growth and loss are equal:

$$R^{*} = \frac{m k}{r_{\max} - m}.$$

When two species live on this one resource and all else stays the same, the one with the lower $R^{*}$ remains.
:::

Check it with the table: for A it gives $0.2 \times 4/(1.0 - 0.2) = 1.0$, and for B $0.2 \times 1/(0.6 - 0.2) = 0.5$. Try a limit as well. If almost nothing is lost, $m$ is close to 0, and so is $R^{*}$: a species with no losses can live on next to nothing.

::: figure fig:l1-08-lowest-level {fig=l1-08-lowest-level width=1 alt="Two graphs of the model with made-up numbers. Graph a: growth per head per day against the level of silica from 0 to 8. The curve of A starts lower and ends higher than the curve of B, and they cross near 3.5. A level line at 0.2 is the loss. The curve of B meets it at 0.5 and the curve of A at 1.0. Graph b: the same two species in one flask over 100 days. A starts common, rises for some days and then falls towards zero. B starts rare and rises to take the place of A. The level of silica falls fast from 10 and settles at 0.5."}
The two made-up species of the table. (a) Growth against the level of silica, with the loss as a level line. Each species can stay down to the level where its curve meets the line. (b) The same rule worked out day by day for one flask that starts with much A and little B, with all three counted as micromoles of silica per litre. Lines are the model; there are no measurements in this figure.
:::

The model leaves out other resources, enemies and changes of the season. What would show that it is wrong? A flask in which the species with the higher $R^{*}$ wins, with nothing else at work.

::: example ex:l1-08-real-levels (The two real diatoms)
The abstract of the paper gives the measured numbers [@tilman1981]. At 24 °C the highest rate $r_{\max}$ of *Asterionella* is 0.66 per day and $k$ is 10 micromoles per litre; for *Synedra* they are 0.75 and 5.0. With a loss of 0.11 per day the model gives $0.11 \times 10/(0.66 - 0.11) = 2.0$ for *Asterionella* and $0.11 \times 5.0/(0.75 - 0.11) = 0.86$ for *Synedra*.

The levels that were found in the flasks are 1.0 and 0.4. So the model is out by a factor of about two for both. It has the order right, and the order decides who stays.

At 13 °C *Asterionella* changes: $r_{\max}$ is 0.80 and $k$ is only 2.1. With the same loss its level is $0.11 \times 2.1/(0.80 - 0.11) = 0.33$. For *Synedra* the paper found no change between 13 and 24 °C, so it stays at 0.86. In the cool flask *Asterionella* wins, as the experiment showed.
:::

The same two species, the same silica, and the winner changes with the temperature. "The better competitor" is not a title that a species carries with it. It belongs to a species in a place, as fitness does in Volume E1.

## A field with a thief

Rice farmers know competition through a resource by its price. Barnyard grass, *Echinochloa crus-galli*, looks so much like young rice, *Oryza sativa*, that it is often missed in weeding. In a trial near Nanjing the rice stood at 180 plants in each square metre. Among it 0, 2, 4 or 8 plants of the grass were let grow [@wang2019].

| Barnyard grass per square metre | Yield of rice (kg per hectare) | Loss |
| --- | --- | --- |
| 0 | 10,280 | |
| 2 | 8,718 | 15 percent |
| 4 | 7,792 | 24 percent |
| 8 | 4,316 | 58 percent |

Eight plants among 180 took more than half of the harvest. The grass grows above the rice and shades it, and its roots draw on the same nitrogen. The trial shows the loss. It does not say how much of it is due to light and how much to nitrogen.

::: check chk:l1-08-half-and-half
Two species have the same loss of 0.1 per day. Species C has $r_{\max} = 0.5$ per day and $k = 2$; species D has $r_{\max} = 1.1$ per day and $k = 8$. Work out $R^{*}$ for both. Which one stays when both live on this resource?
:::

::: check chk:l1-08-never-touch
In one sentence each, give an example of competition by contact and of competition through a resource that you have seen in a garden, on a wall or in a street.
:::
