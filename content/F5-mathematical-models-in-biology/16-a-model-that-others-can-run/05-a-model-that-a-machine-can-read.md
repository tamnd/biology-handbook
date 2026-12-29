---
title: A model that a machine can read
---

The nerve of the squid of 1952 has an address. Type BIOMD0000000020 into the page of BioModels, and there it is: four rates of change, all the numbers, and a file of 30 kilobytes that a computer can run [@biomodels20]. Alan Hodgkin and Andrew Huxley printed those equations on paper, long before such files existed [@hodgkin1952]. Now you need no typing. Chapter 11, The spike, sends you there to run the nerve yourself.

How can a file written for one program run in another? It needs a common language. In 2003 Michael Hucka and co-workers published one that belongs to no program [@hucka2003]. It is called SBML, the Systems Biology Markup Language. About 280 programs can use it [@tiwari2021].

## Read a file

Here is the sunflower in this language, cut down to its main lines.

```text
<parameter id="h" value="8.92"   units="cm"      constant="false"/>
<parameter id="H" value="254.5"  units="cm"      constant="true"/>
<parameter id="r" value="0.0969" units="per_day" constant="true"/>

<rateRule variable="h">   r * h * (1 - h / H)   </rateRule>
```

You can read this without a course. There are three quantities, each with a name, a value and a unit. The word `constant` says which of them is a state variable and which is a parameter: `h` may change, the two others may not. The last line says what the rate of change of `h` is. @fig:f5-16-sheet-to-file shows that nothing in the file is new. It is your sheet of paper, line by line.

::: figure fig:f5-16-sheet-to-file {fig=f5-16-sheet-to-file width=1 alt="Left, a sheet by hand: the start, 8.92 centimetres, the parameters H and r with values and units, and below them a rounded box named h with a solid arrow into it named growth, and two dashed arrows from the box to the arrow, one with a plus sign and one with a minus sign. Right, a file with four parts, one for h, one for H, one for r and one for the rate of h. Thin lines join each part of the sheet to its part of the file."}
From a sheet to a file. Each part on the right has its place on the left. What the sheet does not say, the file cannot say either.
:::

We have shortened the last line. In the true file each sign of the calculation is a word of its own, because programs write such files and programs read them. The whole file is in the data set `sunflower-1919` of this handbook, in the folder `data/F5`.

What does the file prevent? Nobody retypes a number, and so no decimal point moves. A missing value shows at once, for a program stops at it. And because each number has a unit, a checking program can find out whether centimetres are added to days.

What does it not prevent? Remember the 66 files that authors had sent to BioModels: 29 of them did not give the figure of their paper at once [@tiwari2021]. A wrong number in the right form is still wrong. And the file does not say which step to take, which figure should come out, or why the arrow is there. For these you still write a sheet for people.

::: example ex:f5-16-units-by-machine (What a checking program sees)
Take the line for the rate apart with its units. The bracket $1 - h/H$ is centimetres over centimetres, so it has no unit. Then $r \, h$ is "per day" times centimetres, and this is centimetres per day. A rate of change of $h$ must have this unit, so the line passes. Now let somebody forget the $H$ and write $r\,h\,(1 - h)$. In the bracket stands 1 minus some centimetres, and the program complains before anything runs.
:::

## A place where models live

The author moves, the disk dies, and the address on the paper leads nowhere. So a model needs a public place that keeps it.

::: definition def:f5-16-model-archive (Model archive) {lean="none: this is a definition in words of a kind of public collection; there is no statement to prove"}
A **model archive** is a public collection that keeps models as files which a machine can read, and gives each model a lasting name and each change of it a new version.
:::

BioModels is one. It began in 2005 [@malik2020], and with the squid nerve you can see what it does with a model. The nerve came in on 13 September 2005 as BIOMD0000000020. On 21 August 2024 it had its third version, and the older ones are still there to compare [@biomodels20].

In 2019 the collection had about 2,000 models from papers. For about 800 of these a curator had done what you did with the sunflower: run the model and compare it with the figure of the paper [@malik2020]. These models are called *curated*.

A paper tells one story, and the reader wants more than one file: the model, the data, the settings of the run, a sheet to read. These belong together in one parcel. The COMBINE archive is such a parcel, one zip file with a list of its contents, the models and any notes [@bergmann2014]. The word means two things here: BioModels is a library, and a COMBINE archive is one book with its appendix.

::: check chk:f5-16-find-the-state-variable
A file has the lines `S`, value 95, constant false; `I`, value 5, constant false; `b`, value 0.8, constant true. How many state variables has the model? What do you still need to run it?
:::

The parcel is packed, and it has an address. May the stranger open it?
