# region gc
def gc_fraction(sequence):
    """Share of the letters G and C in a sequence."""
    count = 0
    for letter in sequence:
        if letter == "G" or letter == "C":
            count = count + 1
    return count / len(sequence)


print(gc_fraction("ATGCGC"))
# endregion

assert gc_fraction("ATGCGC") == 4 / 6
assert gc_fraction("atgcgc") == 0
