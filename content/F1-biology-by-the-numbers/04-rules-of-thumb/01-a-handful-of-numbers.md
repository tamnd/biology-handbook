---
title: A handful of numbers
---

Every trade keeps a few numbers in the head. A builder knows that a brick is about \qty{20}{cm} long, so a wall ten bricks wide is about two metres. A sailor knows that a nautical mile is about two kilometres. These numbers are not looked up. They are carried, because they turn up again and again and because they let you check a plan in your head before you trust it. Biology has its own short list. A cell is mostly water. A bacterium is about a micrometre. A protein is a few nanometres. A molecule at one nanomolar is about one copy in a bacterium.

Milo and Phillips put such a list on the inside cover of *Cell Biology by the Numbers*, before the first chapter [@milo2015]. They call them the numbers one ought to know. The point is not the list itself, which anyone could copy, but the habit of carrying a few trusted values and reaching for them at once. A biologist who knows that an *E. coli* holds about three million proteins hears "a bacterium makes a million proteins a second" and stops, because the two numbers do not fit. A reader without the benchmark reads on. The difference is a handful of numbers held in the head.

Such a number is not a bare digit. It is a value, tied to an organism, holding in a stated condition, and traceable to a source. We give this kind of number a name.

::: definition def:f1-04-benchmark-number (Benchmark number)
A **benchmark number** is a value of biology worth keeping in the head, quoted for a named organism in a stated condition and traceable to a source. It is used to place a new quantity, to catch a false claim, and to start an estimate. A benchmark is not exact: it is an [[order-of-magnitude]] anchor, good to about a factor of two or three, and it holds only for its organism in its condition.
:::

The four parts matter equally, and a benchmark with a part missing is only half a number. @fig:f1-04-number-card takes one entry apart. The value, \qty{1}{\micro m^3}, is the volume of a cell. The organism, *E. coli*, says whose cell. The condition, growing in rich broth, says in what state, because a cell grown slowly is smaller. The source, the compilation [@milo2015], lets anyone trace the number back to the measurements behind it. Drop the organism and the value floats free; drop the condition and the value is right only by luck; drop the source and you cannot check it.

::: figure fig:f1-04-number-card {fig=f1-04-number-card width=0.8 alt="One benchmark number taken apart, written as a card with two columns. The left column lists the four parts of the number, top to bottom: the value one cubic micrometre; the organism Escherichia coli; the condition, a rich warm broth; and the source, Milo and Phillips. The right column names each part in turn: the value, the organism, the condition, and the source. A dotted line divides the two columns. The card shows that a benchmark is a value, an organism, a condition and a source together, not a bare digit."}
A single benchmark taken apart: the volume of an *E. coli* cell. A value needs an organism, a condition, and a source before it is worth keeping. Strip any one away and the number loses its meaning.
:::

This is why "about a micrometre" is a benchmark and "\qty{1.37}{\micro m}" is not. The first is an honest anchor you can carry and trust to a factor of two. The second pretends to a precision that no single number can hold, because the cell has no single size, as @sec:how-big-is-a-cell showed. A benchmark keeps only the figures that stay true across the honest range (@sec:how-many-digits-are-real). It trades false precision for a value you can remember and use.

A good benchmark also earns its place by turning up often. The twenty numbers in this chapter were not picked for being pretty. Each is a value you meet again and again across biology: the size of a cell, the mass of an amino acid, the speed of a ribosome, the count of cells in a body. Learn these twenty, and most new numbers you meet will sit within a factor of ten of one you already hold. That is the whole return on the effort: a new number with a neighbour is a number you can judge.

::: check chk:f1-04-four-parts
Name the four parts of a benchmark number. For the benchmark "a ribosome is \qty{20}{nm} across", give each of the four parts, inventing a plausible source if you must.
:::

::: check chk:f1-04-not-benchmark
A classmate writes down "\qty{1.372}{\micro m}" as the size of a bacterium to learn by heart. Why is this a poor benchmark? What would a better one be?
:::

::: check chk:f1-04-why-carry
A biologist who knows an *E. coli* holds about three million proteins hears the claim "a bacterium makes a million proteins each second" and stops at once. Why does the benchmark let her catch the claim, when a reader without it reads on?
:::
