---
title: Hello, cell
---

::: figure fig:f6-01-opening-plate {fig=f6-01-opening-plate width=1 alt="Two drawings of one small table side by side, with a budding yeast cell above. The yeast cell is a large round mother with a nucleus and a smaller bud on top, and a dark ring marks the narrow neck between them. The left table has the heading before and holds four gene names, SEPT1, TP53, MARCH1 and ACTB. An arrow with the words opened and saved leads to the right table, which has the heading after. It holds 1-Sep, TP53, 1-Mar and ACTB. The boxes with 1-Sep and 1-Mar stand on a tint."}
One table, before and after a spreadsheet opened it. Septins are proteins that build a ring, here at the neck between a yeast cell and its bud. The name of one human septin gene, SEPT1, became the first of September, and MARCH1 became the first of March. The other two names came through.
:::

Look at the neck of the yeast cell in @fig:f6-01-opening-plate. Before a bud grows out, the cell lays down a ring of proteins at that place [@merlini2012]. The proteins are the septins, and people have them too [@mostowy2012]. So a biologist who studies how cells divide has a table with names such as SEPT1 in it, the old symbol of a human [[gene>]] for a septin.

One day this person opens the table in a spreadsheet to sort it, saves it, and sends it to a journal. The box that held SEPT1 now holds 1-Sep. The spreadsheet took a name for a date. No message came up, and the table looks as tidy as before.

How often does this happen? In 2021 Mandhri Abeysooriya and co-workers searched the articles on genomes of the years 2014 to 2020. They found 11,117 articles that came with a list of gene names in a spreadsheet file. In 3,436 of them, 30.9 percent, at least one gene name had turned into a date or a number [@abeysooriya2021].

The people behind these tables were no more careless than you or I. Each article had authors, reviewers and readers. The trouble is that the change was silent. This chapter starts the volume with a different tool: a short text that says each step in the open. You can read it, run it again and find the step that went wrong. The text is a program, and you will write your first one today. What does a machine do with the words that you give it?

## Goals

After this chapter you can:

- say what a program is, and predict what a machine does with a set of instructions when it takes each word as it stands;
- write a program of one instruction in the language Go, run it, and draw a cell with it;
- change one word of a program, predict the new output, and compare it with what the screen shows;
- read an error message part by part: the file, the line, the column, and what the machine could not accept;
- say what the compiler does, and why a program that runs can still say something false.

## Are you ready?

You need no knowledge of programming and no mathematics for this chapter. These four questions ask for a little biology and for one habit from Volume F4. The answers are at the start of the solutions.

::: check chk:f6-01-ready
1. How does a yeast cell make a new cell?
2. What must a cell do with its DNA before it divides, and why?
3. What does it mean that an analysis is [[reproducibility|reproducible]]? (Volume F4, Chapter 16.)
4. Why do you keep the raw data of an experiment unchanged, and work on a copy?
:::

## The map of the chapter

@fig:f6-01-chapter-map shows the way. You begin with paper, go on to the screen, and end with what the screen cannot tell you.

::: figure fig:f6-01-chapter-map {fig=f6-01-chapter-map width=1 alt="A winding path with five numbered stops and a small picture at each. One, a recipe, a sheet of paper with a drawn cell. Two, a first program, a screen that shows a yeast cell made of signs. Three, one word changed, a yeast cell with a pencil. Four, an error message, an open envelope. Five, from source to machine, a sheet of text with an arrow to a dark block."}
Five stops. You write a recipe for a person who acts as a machine in @sec:a-recipe-for-a-machine, run a program in @sec:first-program-prints-a-cell, and change it in @sec:one-word-changed. Then you read an error message in @sec:an-error-message-is-a-letter, and see what happens between your text and the machine in @sec:from-source-to-machine.
:::

## Predict

Write your answers on paper before you read on, and keep the paper. A wrong guess is as useful as a right one, because you will notice the moment when you change your mind.

1. You forget one quotation mark in a program of seven lines. What will the machine do: guess what you meant, run the other lines, or run nothing?
2. A program prints four sentences about how a cell divides, and one sentence stands in the wrong place, so that the biology is false. Will the machine complain?

@sec:an-error-message-is-a-letter answers the first question, and @sec:one-word-changed answers the second.
