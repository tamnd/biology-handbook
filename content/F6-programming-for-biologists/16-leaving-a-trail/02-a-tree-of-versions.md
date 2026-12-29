---
title: A tree of versions
---

A person who watches a swift nest does not rub out yesterday's page to write today's. The [[field-notebook>|field notebook]] keeps each day, with its date, and a wrong word gets one thin line through it. The older pages are what makes the notebook worth keeping.

A program file does the opposite. When you save it, the old text is gone. Copies such as `count_final2.go` keep the text and lose the story.

**Version control** keeps the story. It is a program that stores each version of a whole folder, with the date, the name of the person, and one sentence about what changed. We use git, which you get from `git-scm.com`.

## Take a picture of the folder

The unit of the story is the commit. A **commit** is one stored picture of all the files of the project, tied to the picture before it [@gitwhat2014]. @fig:f6-16-commit-strip shows how you make one.

::: figure fig:f6-16-commit-strip {fig=f6-16-commit-strip width=1 alt="Three steps. First you change two sheets in the folder. Then git add puts one of them on a tray. Then git commit takes a picture of the tray and ties it to the row of older pictures."}
Change, put on the tray, take the picture. The tray lets you choose: two changes that have nothing to do with each other go into two commits.
:::

First git needs a name to write under your pictures. You tell it once on each computer. The name and the address here are invented:

```text file=examples/F6/c16sparrows/session.txt region=identity
$ git config --global user.name "Lan Example"
$ git config --global user.email lan@example.org
```

Think before you type. Name and address stand in each commit, and everybody who gets a copy of the project can read them. Use an address that may be public.

Now the project of the sparrows. The folder holds the program, its test, the table and `go.mod`:

```text file=examples/F6/c16sparrows/session.txt region=init
$ git init
Initialized empty Git repository in /home/reader/sparrows/.git/
$ git add go.mod main.go main_test.go records.csv
$ git commit -m "Count the records of 2023 by month"
[main (root-commit) 5a208dc] Count the records of 2023 by month
 4 files changed, 1351 insertions(+)
 create mode 100644 go.mod
 create mode 100644 main.go
 create mode 100644 main_test.go
 create mode 100644 records.csv
```

`git init` makes a hidden folder `.git` inside the project. The whole story will live there, on your own disk, and nothing goes to any other computer. `git add` puts four files on the tray. `git commit` takes the picture, and the text after `-m` is its message.

Read the first line of the answer. `main` is the line of versions on which we stand. (Older copies of git call it `master`.) `root-commit` says that this commit is the first, and `5a208dc` is the start of its name.

## Ask where you are

The most useful question costs two words and changes nothing:

```text file=examples/F6/c16sparrows/session.txt region=status
$ git status --short
```

It prints nothing, and that is the best answer. `git status` lists the files that differ between your folder and the last commit, one on each line, and there is none. A file that you change appears here until the next commit.

And this is the story so far:

```text file=examples/F6/c16sparrows/session.txt region=show
$ git log
commit 5a208dc9043e089f7ae808a23c5fe82104b6e5e2
Author: Lan Example <lan@example.org>
Date:   Tue Dec 29 09:10:00 2026 +0700

    Count the records of 2023 by month
```

The long name after `commit` has 40 signs. Nobody chose it. Git computes it from everything in the commit: the files, the date, the author, the message, and the name of the commit before it [@gitwhat2014]. Change one letter anywhere, and the name becomes another one. So two people with this commit have the same files, to the last letter. In daily work the first seven signs are enough.

A function that turns any text into such a short name is called a hash function. @sec:fix-the-versions uses one to seal the data.

## A good message

The message is for the stranger. Finish this sentence: "This commit will ..." So "Count the records of 2023 by month" is a good message, and "changes" is not.

A good size for one commit is a group of changes that you would want to take back together [@wilson2017].

## A line with a side branch

@fig:f6-16-tree is the whole day of our project, seen from the evening.

::: figure fig:f6-16-tree {fig=f6-16-tree width=1 alt="Seven versions on one line, from the first count to the note about each run. The third has a cross. An arrow leads from the fifth, the repair, back over it. After the sixth a side branch leaves with one version."}
The versions of one day. Each circle is a commit, and each line leads back to the commit before it. The third version holds a mistake, and the fifth takes it back. The side branch `birds` holds an idea.
:::

At one place the line divides. Somebody had an idea there: count the birds and not the records. Nobody knows yet whether it will work, so the idea gets a branch of its own, made with `git switch -c birds`. When the idea is good, `git merge birds` brings it into the main line. When it is not, the branch stays where it is and harms nobody.

A biologist reads such a drawing at sight. It is a tree of descent: each version has a parent, and two branches share the ancestor where they part. But branches of a project can grow together again, and branches of the tree of animals rarely do.

::: check chk:f6-16-same-name
You and a friend both work on the project. Your last commit has the name `5a208dc` and so has your friend's. What do you know about your two folders, and what do you not know?
:::
