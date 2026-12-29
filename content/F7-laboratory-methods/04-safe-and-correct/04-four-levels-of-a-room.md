---
title: Four levels of a room
---

Somebody fries fish. In a house with one big room, the coats in the corner smell of fish for a week. In a house with a kitchen door that is kept shut, they do not. If the kitchen also has a fan that blows to the outside, the smell does not even reach the hall when somebody opens the door. The cook has done nothing better in the second house. The room has.

Until now we protected a person. A room can protect everybody: the next room, the street, the family at home. It has four ways to do it, and all of them are known to you from kitchens and bathrooms.

## Air, door, waste, clothes

*Air.* Air goes from where the pressure is higher to where it is lower. When a fan takes more air out of a room than comes in, fresh air flows *in* through each gap, and nothing drifts out. The air that leaves can go through a filter.

*Door.* A closed door slows people and air. Two doors with a small space between them do more, when only one of them is open at a time.

*Waste.* What goes out of the room is made harmless first, or it leaves in a closed container for a place where this is done.

*Clothes.* A coat that stays in the room carries nothing home. In the strictest rooms people change all their clothes on the way in, and wash on the way out.

@fig:f7-04-four-rooms shows these four things in four rooms. In each room to the right, one or more of the ways do more.

::: figure fig:f7-04-four-rooms {fig=f7-04-four-rooms width=1 alt="Four rooms side by side, seen from the front, numbered 1 to 4. Room 1 has one door, a coat on a hook inside the room and a bin with a lid. Room 2 has the same, and a sign on the door and a closed cupboard for work. Room 3 has two doors with a small space between them, and an arrow shows air flowing in and out through a filter in the roof. Room 4 stands inside a second wall: two doors, a shower between them, a change of clothes, and filters for the air on both sides."}
Four rooms in outline. Follow one thing at a time from left to right: the arrow of the air, the doors, the bin, the clothes. This is a drawing of the idea. It is not a plan, and real rooms of the same number differ.
:::

::: definition def:f7-04-biosafety-level (Biosafety level) {lean="none: a class of rooms fixed by a rule book"}
A **biosafety level** is a class of rooms and ways of working. A rule book numbers the classes, from the simplest to the strictest. The class says how well people and surroundings are kept apart from the living material inside.
:::

Most teaching happens in the simplest room. The strictest rooms are few in the whole world. They cost much, they are slow to work in, and a person must train for a long time before they enter.

## The number comes last

It is tempting to turn the drawing into a table: this microbe, that number. Many books did so, and many people think that a living thing *has* a level, as it has a mass. In 2020 the World Health Organization published the fourth edition of its manual, and it argues against this thought. The earlier editions had groups of agents and levels of laboratories, both with four numbers. The new one says that this led to a misconception: people took the number of the group for the number of the room [@who2020biosafety].

What is wrong with it? The same yeast in a closed flask and the same yeast in a mill that makes a fine mist are two different works. In the first nothing gets into the air, in the second everything does. The skill of the people counts too, and so does the health of those who live near. The manual says it in the words of Section 2: you have to know the likelihood and the consequence, and both belong to the work. So it starts from a risk assessment. Then it asks for a common base for every laboratory, for heightened measures where the assessment calls for them, and for the maximum in a few places.

You saw the other sign of this in @cmp:f7-04-two-countries. If levels were a fact of nature, two countries could not count three and four. A level is a useful short word for a set of measures, as "large" is for a shirt.

::: pitfall pit:f7-04-higher-is-not-better (A higher room is not a better room)
Why not do everything in the strictest room? Thick gloves and a second pair on top make hands clumsy, a suit makes people tired, and a door that takes ten minutes makes them skip the walk. New dangers come with each measure. The manual counts the causes of accidents in laboratories and finds that most lie with people: too little training, no written procedure, haste. A room that is stricter than the work needs can be *less* safe.
:::

## How fast does a fan clean the air?

::: example ex:f7-04-smell-in-the-kitchen (The smell of fish, with made-up numbers)
A fan changes the air of a kitchen 6 times in an hour. You stop frying. How much of the smell is left after half an hour?

If the old and the new air mix well, the same *share* of the smell leaves in each minute. After $x$ changes of air, the share $e^{-x}$ is left. In half an hour there are $6 \times 0.5 = 3$ changes, and
$$ e^{-3} = 0.050, $$
so 5 percent is left.

For one percent you need $x$ with $e^{-x} = 0.01$, which is $x = \ln 100 = 4.6$ changes. That takes $4.6/6 = 0.77$ hours, about 46 minutes. With 12 changes in an hour it takes 23 minutes.

*Look at the answer.* The first half of the smell goes in 7 minutes, the last bits take long. And it works only because you stopped frying. A fan cannot win against a pan that goes on smoking: the cure at the source is the lid.
:::

::: check chk:f7-04-which-way-air
A room is meant to keep things in. You hold a thin strip of paper at the gap below its door, from the outside. Which way should the strip bend? What does it tell you if it hangs still?
:::
