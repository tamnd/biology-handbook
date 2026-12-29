"""Count the near matches of a word of 20 letters on both strands of the smallest chromosome of baker's yeast.

For the data lab "Count near matches of a made-up word" of F7, Chapter 12.

Run: python count.py                      counts the word of the chapter, which was drawn by lot
     python count.py WORD                 counts your own word of 20 letters from A, C, G and T
     python count.py WORD shuffled        counts it in a shuffled copy of the chromosome, which is the control
     python count.py --own                takes 2,000 words from the chromosome itself and asks how many have a near match elsewhere
     python count.py --own shuffled       does the same with the shuffled copy
     python count.py --lot                counts 200 words drawn by lot and prints the means

One count takes some seconds, and the 200 words some minutes. The script needs only the Python standard library and no network.
"""

import os
import random
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
LONG = 20  # letters in a word
MOST = 8  # the largest number of wrong letters that is printed
WORD = "CTTGGACTAATTTCTTGTGA"  # drawn by lot; it was not chosen for any gene


def chromosome():
    with open(os.path.join(HERE, "extract", "chromosome-one.txt"), encoding="ascii") as f:
        return "".join(line.strip() for line in f)


def other_strand(word):
    return word.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def count(word, text):
    """How many places of both strands differ from the word in 0, 1, 2 ... letters."""
    found = [0] * (LONG + 1)
    for w in (word, other_strand(word)):
        for i in range(len(text) - LONG + 1):
            wrong = sum(a != b for a, b in zip(w, text[i : i + LONG]))
            found[wrong] += 1
    return found


def index(text):
    """The places of every group of five letters."""
    at = {}
    for i in range(len(text) - 4):
        at.setdefault(text[i : i + 5], []).append(i)
    return at


def near_places(word, text, at, most=3):
    """How many places of both strands differ from the word in at most three letters.

    Three wrong letters cannot reach all four groups of five, so one group fits without a fault. Only those places are read.
    """
    found = 0
    for w in (word, other_strand(word)):
        starts = {i - 5 * g for g in range(4) for i in at.get(w[5 * g : 5 * g + 5], [])}
        for i in starts:
            if 0 <= i <= len(text) - LONG:
                found += sum(a != b for a, b in zip(w, text[i : i + LONG])) <= most
    return found


def expected(k, places):
    """The mean number of places with k wrong letters when all four letters are equally common and fall by lot."""
    return places * comb(LONG, k) * 3**k / 4**LONG


def shuffled(text, seed=12):
    letters = list(text)
    random.Random(seed).shuffle(letters)
    return "".join(letters)


def main():
    text = chromosome()
    places = 2 * (len(text) - LONG + 1)
    lot = random.Random(12)
    if "--own" in sys.argv:
        text = shuffled(text) if "shuffled" in sys.argv else text
        near, at = 0, index(text)
        for _ in range(2000):
            i = lot.randrange(len(text) - LONG + 1)
            near += near_places(text[i : i + LONG], text, at) > 1
        print(f"{near} of 2000 words of the chromosome have another place with at most 3 wrong letters")
        return
    if "--lot" in sys.argv:
        total = [0] * (LONG + 1)
        for _ in range(200):
            word = "".join(lot.choice("ACGT") for _ in range(LONG))
            total = [a + b for a, b in zip(total, count(word, text))]
        found = [t / 200 for t in total]
    else:
        word = next((a.upper() for a in sys.argv[1:] if len(a) == LONG), WORD)
        if set(word) - set("ACGT"):
            sys.exit("Please use the letters A, C, G and T only.")
        found = count(word, shuffled(text) if "shuffled" in sys.argv else text)
        print(word)
    print(f"{places} places")
    print("wrong letters   places found   expected by lot")
    for k in range(MOST + 1):
        print(f"{k:13d}   {found[k]:12.6g}   {expected(k, places):15.3f}")


if __name__ == "__main__":
    main()
