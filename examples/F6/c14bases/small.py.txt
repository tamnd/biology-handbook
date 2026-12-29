"""The small facts of Python that the chapter states, each one run."""
print(7 / 2, 7 // 2, -7 // 2)
print([1, 2] * 3, [1, 2] + [3])

masses = [3750.0, 3800.0]
masses.append(3250.0)
print(masses, len(masses), masses[0:2])
same = masses  # a second name for the same list
same.append(0.0)
print(masses)

birds = {"Adelie": 151}
print(birds["Adelie"], birds.get("Gentoo"), birds.get("Gentoo", 0))


def no_return(x):
    x + 1


assert no_return(1) is None
assert 7 / 2 == 3.5 and 7 // 2 == 3 and -7 // 2 == -4 and 6 / 2 == 3.0
print(6 / 2)
try:
    birds["Gentoo"]
except KeyError as problem:
    print("KeyError:", problem)
