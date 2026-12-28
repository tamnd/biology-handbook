---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Draw each tree on paper. A finger on the paper finds mistakes that the eye does not see.

::: exercise exr:e1-13-read-a-plant-tree {level=1 kind=context}
In a tree, wheat and rice meet first. The pair meets the bean next, then the pine joins, and last the fern.

1. Draw the tree with time from the bottom to the top.
2. Is rice nearer to the bean or to the pine? Name the node that decides it.
3. Is the fern nearer to wheat or to the pine?
4. Give the sister group of the bean.
:::

::: exercise exr:e1-13-same-tree {level=1 kind=context}
Brackets can stand for a tree: ((A, B), C) says that A and B meet first and C joins them. Which of these four stand for the same tree?

1. (((A, B), C), D)
2. (D, (C, (B, A)))
3. ((A, B), (C, D))
4. ((C, (A, B)), D)
:::

::: exercise exr:e1-13-rows {level=1 kind=computation}
A tree has seven living species, and each node has two branches.

1. How many nodes does it have?
2. In how many different rows can the tips stand?
3. A friend draws one row in a second. How long does she need for all of them?
:::

::: exercise exr:e1-13-clade-or-not {level=1 kind=context}
Use the tree in panel (b) of @fig:e1-13-ladder-and-tree. In the old sense, "apes" means gorilla, chimpanzee and their like, without the human.

1. Is this group a clade? How many cuts does it need?
2. Which species must you add to make it a clade?
3. Is "all animals of the picture that are not human" a clade?
:::

::: exercise exr:e1-13-count-a-matrix {level=2 kind=data}
Four plants A, B, C and D and an outgroup O have these traits. The data are made up.

| Trait | O | A | B | C | D |
| --- | --- | --- | --- | --- | --- |
| 1 | no | yes | yes | yes | yes |
| 2 | no | yes | yes | no | no |
| 3 | no | yes | yes | yes | no |
| 4 | no | no | yes | yes | no |
| 5 | no | no | no | no | yes |
| 6 | no | yes | yes | no | no |

1. Which traits choose between trees, and which do not?
2. Count the changes on the tree (((A, B), C), D) and on the tree (((B, C), A), D).
3. Which tree do you prefer? Which trait is then likely to have a separate origin or a loss?
:::

::: exercise exr:e1-13-count-letters {level=2 kind=data}
Twelve letters of a gene from an outgroup and three beetles. The letters are made up.

- outgroup: ACGTTACGGATC
- beetle 1: ACATTACGGCTC
- beetle 2: ACATTGCGGCTC
- beetle 3: ACGTTGCGTATC

1. Which places differ at all?
2. Sort these places into votes and changes of one animal only.
3. Which pair has the most votes? How many changes in all does the best tree need?
:::

::: exercise exr:e1-13-support-of-few {level=2 kind=computation}
A made-up gene has 500 columns. Three of them vote for the pair A and B. No column votes for another pair.

1. A new sample is drawn from the columns, with putting back. What is the chance that one draw misses all three voting columns?
2. What is the chance that all 500 draws miss them?
3. In how many of 1,000 repeated samples do you expect that A and B win? Compare with the example of one column in the text.
:::

::: exercise exr:e1-13-votes-to-changes {level=2 kind=derivation}
In a test with three animals and an outgroup, $a$ places vote for the first pair, $b$ for the second and $c$ for the third. Each vote that fits the tree costs one change, and each other vote costs two.

1. Write the number of changes for each of the three trees.
2. Show that the tree with the most votes always has the fewest changes.
3. Two trees tie. What does this say about $a$, $b$ and $c$?
:::

::: exercise exr:e1-13-gorilla-share {level=2 kind=estimation}
In about 30 per cent of the genome the gorilla is grouped with the human or with the chimpanzee, and not the human with the chimpanzee. When the copies pass the shared population without meeting, each of the three pairs is equally likely to meet first.

1. Which share of the genome groups the gorilla with the human?
2. In which share of the genome did the copies of human and chimpanzee pass the shared population without meeting?
3. In which share did they meet inside it?
:::

::: exercise exr:e1-13-outbreak {level=2 kind=data}
Five people in one town have the same virus. A and B were in hospital 1, C and D in hospital 2, and E in neither. The table gives places in the virus that are new against an older sample. The data are made up.

| Person | new places |
| --- | --- |
| A | 1, 2, 3 |
| B | 1, 2, 3, 4 |
| C | 1, 5 |
| D | 1, 2, 3, 6 |
| E | 1, 5, 7 |

1. Draw the tree with the fewest changes.
2. Does the tree fit the idea that each hospital had an outbreak of its own?
3. D worked for one day in hospital 1. What does the tree say about this, and what can it not say?
:::

::: exercise exr:e1-13-clock-range {level=2 kind=computation}
Two kinds of snail differ at 24 of 1,000 places of a gene. A fossil shows that a related pair with 30 differences in 1,000 places parted at least 10 million years ago, and rocks show that it was at most 15 million years ago.

1. Give the youngest and the oldest date for the first pair, with a steady clock.
2. Now suppose that the rate in the first pair could be up to 20 per cent higher or lower. Give the new range.
3. By which factor does each of the two sources of doubt stretch the range?
:::

::: exercise exr:e1-13-judge-headlines {level=2 kind=context}
Judge each sentence from a newspaper. Say what is wrong, and write a correct one.

1. "The lungfish is the missing step between fish and people."
2. "Genetic tree shows: sharks are the oldest living animals with a backbone."
3. "Birds are descended from crocodiles."
4. "Tree shows that the patient infected her doctor."
:::

::: exercise exr:e1-13-add-a-fossil {level=2 kind=context}
A fossil has feathers, teeth and a long tail of bones. The soft parts are not preserved. All living birds have feathers, no teeth and a short tail. Crocodiles have teeth, a long tail and no feathers.

1. Where does the fossil join a tree of crocodile, hen and duck?
2. Which of its traits are shared new traits, and which are shared old ones?
3. Is the fossil the ancestor of the hen? Which words can you defend?
:::

::: exercise exr:e1-13-design-a-meat-test {level=3 kind=context}
A city asks whether fish sold as "tuna" is tuna. Design a study with DNA and a tree. State the question, and how you choose shops and samples. Say which species must be in the tree beforehand, and name the outgroup and two controls against mistakes in the laboratory. Say which result would clear a shop and which would not. What would you do with a strip that lies beside no species of the tree?
:::

::: exercise exr:e1-13-repeat-it {level=3 kind=data}
Take the data set `hippo-whale-genes`. Choose pig, cow and whale with the camel as outgroup. Count the votes for the three pairs in both genes. Then make repeated samples, with a table program or with a script of your own, and find the support of the best pair. Compare it with the two tests of the text, and explain in half a page why this pair is easier or harder. The option `--repeat` of the script in the data folder shows one way to do it.
:::

::: exercise exr:e1-13-museum-panel {level=3 kind=context}
Your museum asks you to replace a wall painting of the march of progress. Make a panel with a tree of six living species that a visitor of twelve years can read in one minute. Decide which species, which row of the tips and which three labels. Write a text of at most eighty words. Then name two wrong readings that visitors may still have, and how you would test the panel with ten people before it is painted.
:::
