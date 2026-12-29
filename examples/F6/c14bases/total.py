def mean(values):
    # region mean
    for value in values:
        total = 0
        total = total + value
    return total / len(values)
    # endregion


print(mean([3, 6, 9]))
assert mean([3, 6, 9]) == 3
