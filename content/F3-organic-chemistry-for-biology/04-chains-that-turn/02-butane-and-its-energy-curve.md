---
title: Butane and its energy curve
---

Ethane has the same group, a plain hydrogen, on every bond, so every staggered shape looks the same and every eclipsed shape looks the same. Add one carbon atom to each end and you have butane, a chain of four. Now the central bond, between the second and third carbon atoms, carries a larger group on each side: a whole carbon with its hydrogens, a methyl group. When this bond turns, the two methyl groups swing past each other, and not every turn is alike. Some bring the two bulky groups close, and some hold them far apart. This is the first [[conformation]] worth studying in full, because it shows the pattern that runs through all of organic chemistry.

@fig:f3-04-butane-curve draws the energy of butane as the central bond turns through a full circle. Read the angle as the turn between the two methyl groups, seen down the central bond. The curve has two kinds of valley and two kinds of hill, and each has a name.

::: figure fig:f3-04-butane-curve {fig=f3-04-butane-curve width=1 alt="A graph with energy up the page in kilojoules per mole and the turn angle of the central bond along the page from 0 to 360 degrees. The curve is a smooth wave. It starts at a tall peak of about 19 at 0 degrees, falls to a shallow valley of about 3.8 at 60 degrees, rises to a middle peak of about 16 at 120 degrees, falls to the lowest valley of 0 at 180 degrees, then mirrors back up to 16 at 240, down to 3.8 at 300, and up to 19 at 360. A dot marks the peak at 0 degrees, labelled eclipsed; a dot marks the shallow valley at 60 degrees, labelled gauche; and a dot marks the lowest valley at 180 degrees, labelled anti, lowest."}
The energy of butane as its central bond turns. The lowest valley, marked at 180 degrees, is the anti shape, with the two methyl groups opposite each other. The shallow valleys at 60 and 300 degrees are the gauche shapes, with the methyls 60 degrees apart. The hills are the eclipsed shapes, where bonds lie on top of one another; the tallest, at 0 and 360 degrees, has the two methyls eclipsing each other.
:::

The deepest valley is the anti shape. Here the two methyl groups point in opposite directions, 180 degrees apart, as far from each other as they can be. This is the most comfortable shape of butane, and the chain lies out in a neat zigzag. The two shallow valleys, at 60 and 300 degrees, are the gauche shapes. Here the chain is still staggered, with every bond in a gap, but the two methyl groups are only 60 degrees apart, close enough to crowd a little. A gauche shape lies about \qty{3.8}{kJ/mol} above the anti shape [@mcmurry2023]. The crowding of two groups that are too close is called steric strain, and it is a different thing from the torsional strain of eclipsed bonds.

The hills are the eclipsed shapes. At 120 and 240 degrees a methyl group eclipses a hydrogen, and the energy is about \qty{16}{kJ/mol} above the anti shape. At 0 degrees the two methyl groups eclipse each other head on, the tightest shape of all, about \qty{19}{kJ/mol} above the anti shape [@mcmurry2023]. These hills carry both torsional strain, from the eclipsed bonds, and steric strain, from the crowded groups.

All of these barriers are low. As with ethane, the jiggling of the molecules at room temperature carries butane over them with ease, so the chain turns freely and flips between shapes billions of times a second. What the curve tells you is not whether butane turns, but where it spends its time. It rests longest in the low anti valley, a fair while in the two gauche valleys, and almost no time on the hills. You can turn this into a number.

::: estimate est:f3-04-anti-share (The share of the anti shape)
The anti shape lies lowest, and each gauche shape lies about \qty{3.8}{kJ/mol} above it. The product of the gas constant \const{R} and the temperature \qty{298}{K} is about \qty{2.5}{kJ/mol}, the size of the jiggling energy at room temperature. There is one anti valley and there are two gauche valleys, so the share of molecules in the anti shape at any instant is about
$$ \frac{1}{1 + 2\,e^{-3.8/2.5}} \approx 0.70. $$
So at room temperature about 7 in 10 butane molecules are anti and about 3 in 10 are gauche, with the tiny rest crossing a hill. This answers the first prediction: the turns are not all alike, and the comfortable anti shape wins the largest share [@mcmurry2023].
:::

The lesson of butane is the lesson of the whole chapter. A chain turns freely, but it does not sit in its shapes at random. It prefers the shapes that keep its bulky groups apart and its bonds staggered, and it avoids the shapes that crowd them. A long chain of carbon atoms, such as the chain of a fat, follows the same rule at every bond. So it lies out most of the time in a long anti zigzag, straight and ready to pack against its neighbours. Keep that straight zigzag in mind. In @sec:why-fat-bends it is what a double bond will break.

::: check chk:f3-04-name-shapes
In butane, name the shape in which the two methyl groups are 180 degrees apart, and the shape in which they are 60 degrees apart. Which of the two is lower in energy?
:::

::: check chk:f3-04-two-strains
The gauche shape of butane is staggered, so it has no torsional strain, yet it still lies above the anti shape. What kind of strain raises it, and where does that strain come from?
:::

::: check chk:f3-04-most-time
From @est:f3-04-anti-share, about 7 in 10 butane molecules are anti at any instant. Does this mean the central bond has stopped turning? Say what the number tells you.
:::
