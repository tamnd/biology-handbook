---
title: A lifted cup as a lever
---

Take the full cup again and hold it still, with the upper arm hanging and the forearm level. It weighs about 4 newtons. Now find the tendon of the biceps in the fold of the elbow, and look where it goes in. It is close to the hinge, only about as far as two fingers are wide. The cup is out at the end of the forearm.

If you have ever pushed a door open near its hinge, you know what that costs.

## Close to the hinge, far from the hinge

A bone that turns about a joint is a *lever*. What counts in a lever is the force and also the place where it acts. The distance from the hinge to the line of the pull is the *lever arm* of the force. The *turning effect* is the force times its lever arm.

::: model mod:a2-05-lever (A forearm that holds still) {lean="none: a rule of mechanics with assumptions about an arm"}
Hold the upper arm upright and the forearm level. Treat the forearm as a stiff rod with one hinge. Let one muscle pull straight up on it. Then the forearm is at rest when the two turning effects are equal:

> force of the muscle $\times$ its lever arm = load $\times$ lever arm of the load.

If there is more than one load, add up the products on the right.

*Assumptions.* The hinge has no friction. All benders act together as one muscle. The pull is at a right angle to the forearm. Nothing moves, or it moves at a steady slow pace.
:::

The figures for the lever arms come from arms of people who gave their bodies to science. Wendy Murray and co-workers measured ten such arms. At its best angle, the biceps has a lever arm of \qty{4.7}{cm} on average [@murray2000b]. We need one more distance, from the elbow to the middle of the cup. Take \qty{33}{cm} here. That is an example and not a mean: measure your own.

@fig:a2-05-cup-lever shows these distances and the forces.

::: figure fig:a2-05-cup-lever {fig=a2-05-cup-lever width=1 alt="Side view of an arm at the elbow, upper arm upright, forearm level, with a cup in the hand at the right. Three arrows act on the forearm. A long arrow up at 4.7 centimetres from the hinge is the muscle, 82 newtons. A short arrow down at 16 centimetres is the weight of forearm and hand, 16 newtons. A shorter arrow down at 33 centimetres is the cup, 3.9 newtons. Below the arm a line with three distances from the hinge."}
The forces on the forearm of the reference man with a cup of 0.40 kilograms. The lengths of the arrows go with the forces, and the distances are to scale. A fourth force, at the hinge, is left out here. The text comes to it.
:::

::: example ex:a2-05-cup-first (The cup by itself)
*The weight of the cup.* It is the mass times the pull of the earth on each kilogram:
$$ \qty{0.40}{kg} \times \const{g} = \qty{3.92}{N}. $$

*The turning effect of the cup.* It is $3.92 \times 33 = 129.4$, in newtons times centimetres.

*The muscle.* It has to give the same turning effect at 4.7 centimetres:
$$ 129.4/4.7 = 27.5. $$
The muscle pulls with about 27.5 newtons, the weight of nearly three bottles of one litre.

*A shorter way.* The cup is $33/4.7 = 7.02$ times as far from the hinge as the tendon. So the force in the muscle is about seven times the weight of the cup, whatever the cup weighs.
:::

Seven times! And one thing is still missing. The forearm and the hand have weight too, and the muscle holds them up even when the hand is empty. How heavy are they? A much used table for young adults gives a share of the mass of the body: 2.23 percent in men and 1.94 percent in women [@deleva1996]. The weight acts at the centre of mass, which we take \qty{16}{cm} from the elbow, as a textbook of physics does [@openstaxforearm].

::: example ex:a2-05-cup-second (The cup and the arm)
*The mass of the arm.* For the reference man of 73 kilograms it is $73 \times 0.0223 = 1.63$ kilograms. Its weight is $\qty{1.63}{kg} \times \const{g} = \qty{16.0}{N}$.

*What the arm asks of the muscle.*
$$ 16.0 \times 16/4.7 = 54.5. $$

*Both loads.* Add the part for the cup:
$$ 27.5 + 54.5 = 82.0. $$

The muscles pull with about 82 newtons to hold a cup that weighs 3.9.

*The reference woman.* With 60 kilograms the forearm and hand have $60 \times 0.0194 = 1.16$ kilograms and weigh 11.4 newtons. If the lever arms stand in the same ratio, they need $11.4 \times 16/4.7 = 38.8$ newtons. With the same cup the sum is $27.5 + 38.8 = 66.3$ newtons.

*Compare.* In both cases the arm asks for more than the cup does. The second result is 3 times the first for the man, for $82.0/27.5 = 2.98$, and 2.4 times for the woman.
:::

So the first answer was too small by a factor of about three, and there was no mistake in the arithmetic. The model had left out a load. That is a habit worth having: after each calculation ask what else pulls.

::: remark
How well do we know the 82? Wendy Murray and co-workers turned two elbows of dead donors and measured the path of each tendon. The path divided by the angle, in radians, is the lever arm. It changed by at least 30 percent while the elbow bent [@murray1995]. The mass of the forearm comes from a table, and we have seen the table only in later works that copy it. "All benders act as one" is false in detail, because each has its own lever arm. So read the result as "about 80", and trust the pattern more than the figure.
:::

## The force that you do not feel

Up: 82 newtons. Down: 3.9 for the cup and 16.0 for the arm, which is about 20. If these were all the forces, the forearm would fly up. Something else presses down, and it can only be the upper arm bone, which stands on the forearm at the hinge:
$$ 82.0 - 3.9 - 16.0 = 62.1. $$

The joint is pressed together with about 62 newtons while you hold a cup of tea. With a shopping bag of \qty{5}{kg} in the hand instead of the cup, the muscles pull with about 399 newtons, and the joint takes about 334. Muscles load the joints more than the things we carry do. Chapter 4, Bones and joints, showed what bone does with a load that comes back day after day.

## What the bad lever is good for

An engineer who had to lift a cup would move the rope further out. Why is the tendon so close to the hinge? No one can ask the past, but we can say what each place gives.

Turn the forearm by a small angle. The tendon and the cup turn by the same angle, so their paths stand in the ratio of their lever arms. The cup goes seven times as far as the tendon, and in the same time. So the lever that makes the force seven times larger also makes the path seven times shorter. The muscle pays with force and gets distance and speed.

::: example ex:a2-05-path-of-the-cup (How far does the muscle have to shorten?)
You raise the cup along an arc of \qty{25}{cm}.

*The path of the tendon.* It is shorter by the factor 7.02: $25/7.02 = 3.56$ centimetres.

*Is that possible?* The fibres of the biceps are about \qty{12.8}{cm} long at the length at which they pull best [@murray2000b]. So they have to shorten by $3.56/12.8 = 0.28$ of that length, a bit more than a quarter. The next two sections show that a muscle can do this, and where the limit comes from.

*The other place.* A tendon that ended five times further out would need a fifth of the force. But the muscle would have to shorten by $5 \times 3.56 = 17.8$ centimetres, more than its fibres are long.
:::

So a tendon close to the hinge fits a muscle that is strong and gets only a little shorter. This is a statement about how the parts fit. It is not a proof of how they came to be.

## Build one

::: lab lab:a2-05-ruler-forearm (A ruler as a forearm) {kind=home kit=kitchen hazard=1 minutes=50 days=1 replicates=5 people=none control="the ruler without a load at each of the three places, so that its own weight can be taken off"}
*Question.* How does the force that holds up a load change when it acts closer to the hinge?

*Your prediction.* A load of 100 grams hangs at the end of a ruler. A block holds the ruler up at 4, 8 or 12 centimetres from the hinge. Write down three readings of the scale before you begin.

::: safety
Here a stack of books is under load, and a book may slide. Work at the middle of a table, sit so that nothing can fall on your feet, and keep your fingers out from under the books. Let a child do this with an adult. Do not try to repeat it with your own arm and a heavy weight.
:::

*You need.* From the kitchen kit take a scale with steps of one gram, a stiff ruler of 30 centimetres, a pencil, tape and thread. Add a small block or eraser with a narrow top, three or four heavy books, and a bag with \qty{100}{g} of coins or rice.

*Steps.*

1. Weigh the ruler and the bag. Tape the pencil across the ruler at the mark of 1 centimetre. This is the hinge.
2. Stand the block on the scale and set the scale to zero. Build a pile of books beside it, as high as the top of the block. Lay the heaviest book on the pile so that its edge sticks out by about 5 centimetres, and put one more book on the back part.
3. Push the end with the pencil under the edge that sticks out. Rest the ruler on the block, 4 centimetres from the pencil. The book holds its end down. Now the book is the upper arm, the block is the biceps, and the free end is the hand.
4. *The control.* Read the scale with the ruler level and no load.
5. Hang the bag 28 centimetres from the pencil. Read the scale again. Take the bag off.
6. Repeat steps 4 and 5 until you have five pairs of readings.
7. Do the same with the block at 8 and at 12 centimetres.

*From readings to an answer.* Take the control from each reading. For each place calculate the mean and the spread of the five results. The model says: load times 28 divided by the distance of the block. That is 700 grams at 4 centimetres, 350 at 8 and 233 at 12. Draw your means beside these three numbers. Then test the control: a ruler of 25 grams has its middle 14 centimetres from the pencil, so at 4 centimetres it should press with $25 \times 14/4 = 87.5$ grams.

*What could be wrong.* A block with a broad top does not act at one point. A mistake of 2 millimetres matters more at 4 centimetres than at 12: work out how much. If the ruler bends or the book lifts, use a stiffer ruler or a heavier book. This lab tests the lever and not your arm.
:::

::: check chk:a2-05-halfway
You support your forearm with the other hand halfway between elbow and cup. Does the force in the biceps get larger or smaller, and why?
:::

::: check chk:a2-05-straight-down
You let the arm with the cup hang straight down. What is the lever arm of the cup now, and what does the biceps have to do?
:::
