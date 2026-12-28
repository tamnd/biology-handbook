---
title: Taking a sample
---

::: figure fig:f4-05-opening-plate {fig=f4-05-opening-plate width=1 alt="Two halves side by side, each showing the same garden with a bird feeder, a hedge on the right side and a person with a notebook. The left half is headed the easy count, birds that are easy to see. Eight loud birds feed in the open round the feeder, and the notebook reads eight. Three small shy birds sit in the hedge, drawn faint, and a note reads eight loud birds counted, three shy birds missed. The right half is headed the fair count, squares drawn at random. The garden is divided into a grid of twelve equal squares, and four of them are shaded. The shaded squares hold three loud birds and one shy bird of the hedge, and one shaded square is empty. The notebook reads twelve, and a note reads four birds in four of the twelve squares, so about twelve in the garden. A pair of dice beside the grid stands for the random draw of the squares."}
Two ways to count the birds in a garden. On the left the count takes the birds that are easy to see, the loud flock at the feeder, and misses the shy birds in the hedge, so it comes out too low. On the right the garden is split into equal squares, a few squares are drawn by random numbers, and every bird in each drawn square is counted, loud or shy. This chapter is about the difference between the two counts.
:::

You want to know how many birds live in a garden, or how tall the oak trees of a wood grow, or what fraction of the frogs in a pond carry a disease. You cannot look at every bird, every tree or every frog. There are too many, they move, and some hide. So you look at a few and let the few speak for the many. The few you look at are a sample, and the many you want to know about are the population. The whole of this chapter is about one question: when does a sample speak truly for its population, and when does it lie?

A sample lies when the way you gather it quietly favours some members of the population over others. Stand at a bird feeder and count, and you count the bold birds that come to feeders and miss the shy ones in the hedge. Ask for volunteers and you hear from the people who like to answer. Walk the edge of a field and you measure the plants by the path, not the ones deep in the crop. In each case the sample is not a small copy of the population. It is a small copy of one corner of it, and the number you read off it is wrong, however carefully you count.

The cure is to take away your own hand in the choosing and give it to chance. If every member of the population has a known chance to fall in the sample, and chance and nothing else decides which ones do, then no corner is favoured, and the sample is a fair small copy of the whole. A count from such a sample can still miss the true number by a little, because chance deals you a slightly high or slightly low draw, but it does not lean one way on purpose. The lean that comes from the way you choose is called sampling bias, and it is the quiet fault this chapter teaches you to see and to cut.

This matters for every chapter that follows. The tests and intervals of Part III all rest on the same assumption, that the data in hand is a fair draw from the population you want to speak about. A test cannot know how you gathered the data. Feed it a biased sample and it gives you a confident, tidy, wrong answer. So the care you take at the start, in the choosing, sets the worth of everything you compute at the end [@whitlock2020].

## Goals

After this chapter you can:

- say what a population and a sample are, and name the population a given study wants to speak about;
- say what makes a sample a fair draw: every member has a known chance to be chosen, and chance and nothing else chooses;
- spot sampling bias, where the way you gather the sample favours some members over others, and name its common forms;
- explain why a larger biased sample is no better than a small one, and may be worse;
- draw places and times at random, with random numbers, so the sample does not lean on your choices.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-05-ready
1. What does it mean to choose something at random? (Volume F4, Chapter 3.)
2. A bag holds 100 marbles, 60 red and 40 blue. You draw 10 without looking. About how many do you expect to be red, and would you be surprised by 7 red? (School mathematics.)
3. Why do you measure more than one seedling in a group, rather than one? (Volume F4, Chapter 4.)
4. What is a fraction, written as a part of a whole, for example 3 birds out of 20? (School mathematics.)
5. A survey of a town asks only the people in one street. Give one way those people might differ from the rest of the town. (School science.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-05-chapter-map. The first stop says what a sample is for. The second builds the fair draw. The third shows how a draw goes wrong, the fourth shows why a bigger wrong draw does not mend it, and the last puts the fair draw to work in the field.

::: figure fig:f4-05-chapter-map {fig=f4-05-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, what a sample stands for, a small circle inside a large one. Two, every member a known chance, a die above a list of names. Three, how a sample goes wrong, a scoop taking only the near plants in a field. Four, a bigger biased sample, two targets both off centre, one with loose holes and one with tight holes. Five, drawing places at random, a grid of squares with a few shaded. The first stop says what a sample is for, the next three build and guard the fair draw, and the last puts it to work."}
Five stops, in the order you meet them. You learn what a sample stands for in @sec:what-a-sample-stands-for, build the fair draw in @sec:every-member-a-known-chance, see the draw go wrong in @sec:how-a-sample-goes-wrong, learn why size does not mend it in @sec:a-bigger-biased-sample, and draw places at random in @sec:drawing-places-at-random.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A radio show asks listeners to phone in and say whether they are happy with the new bus timetable. Nine in ten callers say they hate it. Does this show that most people in the town hate the timetable? Write yes or no, and one reason.
2. A biologist wants to know the mean height of the grass on a lawn. She walks across the lawn and plucks the ten tallest blades she can find, then takes their mean. Is this a fair estimate of the mean height of the lawn? Write yes or no, and say which way it leans.

@sec:how-a-sample-goes-wrong answers the first question, and @sec:every-member-a-known-chance answers the second.
