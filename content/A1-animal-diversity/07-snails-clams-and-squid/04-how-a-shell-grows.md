---
title: How a shell grows
---

A child outgrows its shoes each year. A crab outgrows its armour and throws it off. A snail wears one shell for its whole life. The tiny shell in which it hatched is still there, at the tip. How can a house grow when somebody lives in it, and look the same all the time?

## New shell at the edge

Run your finger along an empty shell of a garden snail, from the tip to the opening. You feel fine lines across the coil. Each was once the edge. The left side of @fig:a1-07-mantle-edge shows how the mantle makes a shell.

1. The edge of the mantle lies in the opening of the shell and ends in folds. A groove between the folds gives off a thin skin of protein. It is the first layer, and it protects the outside.
2. Behind the groove, the mantle gives lime into the narrow gap between itself and the skin. The lime grows into crystals, with a little protein between them. In many shells they stand upright like pencils in a box, as prisms.
3. Further in, the whole surface of the mantle lays down thin flat plates of lime. In some shells they shine: this is [nacre]{.idx}, or mother-of-pearl.
4. So the shell grows *longer* at its edge only, and it grows *thicker* on its inside. The old parts stay where they are and keep their shape.

::: figure fig:a1-07-mantle-edge {fig=a1-07-mantle-edge width=1 alt="Left, a cut through the edge of a shell. The shell has three layers: a thin dark skin outside, a thick layer of upright prisms, and a layer of thin flat plates inside. The mantle lies under it and ends in a folded edge. New shell appears at the edge, and the inner layer becomes thicker over the whole mantle. Right, a flat coiled shell from the model with its axis as a dot. A straight line from the axis crosses the outer line of the shell at two marks, A at the outer turn and B one turn before."}
Left, a cut through the edge of a shell with nacre, as a drawing. Not all shells have these three layers. Right, a flat shell of the coil model below, for the lab of this section. It is a shape of the model and not a measured shell.
:::

This answers your second prediction: new shell comes at the opening.

A pearl is made by the same cells in the wrong place. If a piece of the mantle's skin gets into the tissue below, its cells grow into a closed bag. The bag does what it always did and lays down layer upon layer, now round and round [@cartwright2013].

## One rule and many shapes

A shell that grows at one edge and keeps its shape follows a simple rule. In 1966 David Raup described coiled shells with a few numbers [@raup1966]. We use three of them, as later authors explain them [@okabe2017; @tendler2015].

::: model mod:a1-07-coiled-shell (A shell as a tube that turns and grows) {lean="none: a chain of assumptions about shells"}
A shell is a tube with a round opening that turns round a straight axis. In equal small steps of the turn, all lengths grow by the same factor.

- $W$, the *expansion*, is the factor by which all lengths grow in one full turn. It is above 1 and stays the same for life.
- $D$ is the distance of the inner margin of the tube from the axis, divided by that of the outer margin. For $D = 0$ the tube touches the axis.
- $T$ is the height of the centre of the tube below the tip, divided by its distance from the axis. For $T = 0$ the shell is flat.
:::

::: proposition prop:a1-07-turn-of-a-coil (One more turn of a coil)
Take the model of a coiled shell with a constant expansion $W$. Let the distance of a point of the opening from the axis be above 0 at the start. Then, at each angle, the distance after one more full turn is $W$ times the distance before.
:::

::: proof
Let $r_0$ be the distance at the start, with $r_0 > 0$. Cut one full turn into $n$ equal small steps. In each step all lengths grow by the same factor, say $q$. After $n$ steps they have grown by $q^n$, and this is one full turn. So $q^n = W$.

Now stop at any angle, after $k$ steps. The distance is $r_0 q^k$. Make one more full turn, which is $n$ steps more. The distance is
$$ r_0 q^{k+n} = r_0 q^k \times q^n = W \times r_0 q^k. $$
This is $W$ times the distance before. The steps can be as small as you like, so the stop can be at each angle.
:::

After $m$ turns the distance is $W^m$ times the first one. So a shell does not grow by the same *amount* in each turn. It grows by the same *factor*. This is what keeps the shape: a photograph of the young shell, enlarged, fits on the old one. @fig:a1-07-coil-shapes shows what the three numbers can do.

::: figure fig:a1-07-coil-shapes {fig=a1-07-coil-shapes width=1 alt="Eight model shells in two rows, each with its last opening in red and its three numbers W, D and T. Flat coil 2, 0.4, 0: the turns touch. Open flat coil 2, 0.7, 0: a gap between the turns. Nautilus-like 3, 0.05, 0: a wide opening and few turns. Ear-shell-like 20, 0.05, 0.5: almost all of the shell is the last turn. Garden-snail-like 2, 0.1, 1.5: a low cone. Tower 1.25, 0.05, 6: a tall cone with many turns. Loose corkscrew 1.3, 0.6, 6: turns with gaps. Clam-like 10000, 0, 0.3: a wide bowl with a small tip."}
Eight shapes from the simulation `coil`, each with its three numbers. The last opening is red. All are shapes of the model, chosen to look like the thing in the name. None is a measured shell.
:::

The clam-like shell at the end follows the same rule as the snail. Its $W$ is 10,000, so it is grown up long before the first turn is complete, and nobody sees a coil. So a bowl and a tower can come from one way of growing.

::: simulation sim:a1-07-coil (Eight shells from three numbers) {sim=coil}
The program `coil` takes $W$, $D$ and $T$ and calculates the line of the tube and its margins. It writes eight shells to `sims/A1/coil/out/`. For the garden-snail-like shell with $W = 2$, the distances after 0 to 4 turns are 1, 2, 4, 8 and 16. To grow sixteenfold, the tower with $W = 1.25$ needs 12.4 turns, and the clam-like shell 0.3 of a turn.

*What it leaves out.* The opening of a real shell is often not a circle, and it can lean. Many shells change $W$, $D$ or $T$ as they grow. The model has no thickness of the wall, no ribs and no spines. It tells how a shape can be made and not why an animal has it.

*What to change.* In the folder `sims`, run `go run ./A1/coil -w 3`, and the distances are 1, 3, 9, 27 and 81. Keep `-w 2 -t 0` and move `-d` from 0.4 to 0.6: at 0.5 the turns lose contact. The rule behind this is $D = 1/W$ [@tendler2015].
:::

## Measure it

::: lab lab:a1-07-measure-w (The expansion of a shell) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=5 people=none control="the model shell of the figure, whose W is known and stands in the solutions, measured in the same way"}
*Question.* By which factor does a real coiled shell grow in one turn, and is it the same factor in each turn?

*Your prediction.* Is $W$ of a snail shell nearer to 1.2, 2 or 5?

::: safety
Use an empty shell that you have already, or a photograph. Take no living snail, and take no shell from a protected beach. Wash an old shell and your hands with soap. A broken edge can cut.
:::

*You need.* A ruler with millimetres, a sharp pencil and paper, the right side of @fig:a1-07-mantle-edge, and an empty coiled shell or a photograph of one, taken straight from above the tip. The flat coil of a ramshorn snail is the easiest case.

*Steps.*

1. *The control.* Begin with the figure. Measure from the dot on the axis to mark A and to mark B. Divide the first number by the second. This is $W$.
2. Draw four more straight lines from the dot at other angles. Measure and divide again. You have five values.
3. Take the photograph. Mark the axis at the tip. Draw a line from it across the last turn, and measure to the outer margin of the last turn and of the turn before. Do this at five angles.
4. Do it once more, one turn further in.

*From lengths to an answer.* Take the mean and the spread of the five values, for the outer turn and for the inner one. In the model both are the same.

*How much error to expect.* You read each length to about half a millimetre. Suppose A is at 45 mm and B at 15 mm. Then $W$ is 3. But it could be anything from $44.5/15.5 = 2.87$ to $45.5/14.5 = 3.14$. So give one digit after the point and no more. The shorter length makes most of the error, so use a large picture.

*What could be wrong.* The dot is not on the axis: then the values go up and down as you go round. The photograph is taken at a slant. The shell is a tall one, and its turns hide each other. Or the snail did change its $W$ with age, and then the model does not fit this shell.
:::

::: check chk:a1-07-painted-sign
You paint a white dot on the edge of the shell of a young garden snail. A year later the shell is twice as wide. Where is the dot, and how large is it?
:::

::: check chk:a1-07-lose-contact
A flat model shell has $W = 4$ and $D = 0.3$. Do its turns touch?
:::
