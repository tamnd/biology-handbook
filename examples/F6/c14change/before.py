def gc_fraction(sequence):
    """Share of the letters G and C in a sequence."""
    count = 0
    for letter in sequence:
        if letter == "G" or letter == "C":
            count = count + 1
    return count / len(sequence)


# region tests
assert gc_fraction("ATGCGC") == 4 / 6
assert gc_fraction("atgcgc") == 4 / 6
print("both cases agree")
# endregion
