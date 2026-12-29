---
title: Boxes and arrows for a ship
---

Go back on board. The cook has a cold, the captain has not, and a stoker who coughed on Monday is well again on Thursday. You want to know how such an outbreak goes. The ship is full of facts: who shares a cabin, who is 20 and who is 70, what was for dinner. Which of them go into the model?

Begin with the question: *how many people are ill on each day?* Then tell the story in one or two sentences, as short as you can. "People who have not had the cold can catch it from people who have it. After some days they are well again, and then they do not catch it a second time." These two sentences hold the whole model. The rest is drawing, in the five steps of @fig:f5-01-story-strip.

## The five steps

::: mechanism mech:f5-01-story-to-boxes (From a story to boxes and arrows)
1. Underline the nouns that you want to count. In the story there are three groups: people who have not had the cold, people who have it, and people who have had it.
2. Draw a box with round corners for each count, and give it a letter. The usual letters are $S$ for the *susceptible*, who can still catch it, $I$ for the *infected*, who have it now, and $R$ for the *recovered*, who are over it.
3. Underline the verbs. Each verb that moves somebody from one group to another becomes a solid arrow: *catch* leads from $S$ to $I$, and *are well again* leads from $I$ to $R$.
4. Ask of each arrow: who makes it faster or slower? The more people are ill, the more are caught each day. So a dashed arrow with a plus sign goes from the box $I$ to the arrow *catch*.
5. Check the drawing. Is each person in exactly one box? Does each arrow start and end in the right place? Is an arrow missing that the story has, or drawn that the story does not have?

::: figure fig:f5-01-story-strip {fig=f5-01-story-strip width=1 alt="Five panels. a, the story: a healthy face, a face with a red nose, and a face with a tick. b, the boxes S, I and R in a row. c, the moves: a solid arrow named catch from S to I and one named recover from I to R. d, who pushes: a dashed arrow with a plus sign from the box I to the arrow catch. e, the check: five people in S, two in I and three in R, ten in all."}
From a story to a diagram in five steps. A box is a count of people. A solid arrow moves people from box to box. A dashed arrow moves nobody; it says that one number pushes on a flow.
:::
:::

Look at the two kinds of arrow once more. Along a solid arrow somebody goes: $S$ gets smaller by one and $I$ larger by one. Along a dashed arrow nobody goes. The plus sign means *more here, more there*. A minus sign would mean *more here, less there*.

Each box changes only through its solid arrows. So you can read a sentence off each box: $S$ falls by what flows along *catch*. $I$ rises by *catch* and falls by *recover*. $R$ rises by *recover*. These are the three equations of the opening plate. What is still missing is how much flows in a day.

## What the boxes hold

Suppose that the clock of the ship stops at noon on day 4, and a new officer takes over your notebook. Which numbers must you hand over so that the officer can go on with the calculation? The number of people in each box, and that is all. The past matters only through the numbers in the boxes.

::: definition def:f5-01-state-variable (State variable) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
A **state variable** of a model is a quantity that changes in the model as time goes on. All state variables together are what you must know at one moment to calculate the next.
:::

The ship has three of them, $S$, $I$ and $R$. For a pond the state variable can be the area under the duckweed, for a nerve the voltage, for a drug in the body the amount in the blood. Each box in the drawing is a state variable.

This gives a test for a drawing: hide the past and ask whether you can go on. Suppose that nobody gets well before the third day. Then the box $I$ holds too little, and you must split it: ill for one day, ill for two days, and so on.

::: example ex:f5-01-one-box-is-spare (Do you need all three boxes?)
Nobody boards or leaves the ship, so the three numbers add up to 100 on each day. When $S = 72.5$ and $I = 14.5$, then $R = 100 - 72.5 - 14.5 = 13.0$. Two boxes are enough to calculate the third. You still draw all three, because the drawing is for your eyes.
:::

::: check chk:f5-01-arrow-or-influence
A pond holds water lilies and snails that eat them. Which of these is a solid arrow and which is a dashed arrow with a sign? (a) A lily leaf dies. (b) More snails mean that more leaves are lost. (c) A snail hatches. (d) More leaves mean that more snails survive.
:::

You have a drawing that says who can go where. Time to let the clock run.
