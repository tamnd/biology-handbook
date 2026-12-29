# region letters
def count_letters(sequence):
    """How often each letter stands in a sequence."""
    counts = {}
    for letter in sequence:
        counts[letter] = counts.get(letter, 0) + 1
    return counts
# endregion


assert count_letters("") == {}
assert count_letters("ATGCGC") == {"A": 1, "T": 1, "G": 2, "C": 2}
print(count_letters("ATGCGC"))
