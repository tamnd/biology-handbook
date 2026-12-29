def gc_fraction(sequence):
    """Share of the letters G and C in a sequence."""
    count = 0
    # region early
    for letter in sequence:
        if letter == "G" or letter == "C":
            count = count + 1
        return count / len(sequence)
    # endregion


print(gc_fraction("ATGCGC"))
print(gc_fraction("GTGCGC"))
print(gc_fraction(""))

assert gc_fraction("ATGCGC") == 0
