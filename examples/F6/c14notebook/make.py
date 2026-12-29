"""Makes the notebooks of this folder, with the order in which their
writers ran the cells. It runs them with nbclient and saves the page.
"""
import nbformat
from nbformat.v4 import new_code_cell, new_notebook

from cells import run


def save(name, sources, order, edit=None):
    """Run the cells in this order, edit one of them, and save."""
    book = new_notebook(cells=[new_code_cell(s) for s in sources])
    for i, cell in enumerate(book.cells):
        cell.id = f"cell-{i + 1}"
    run(book, order)
    for i, cell in enumerate(book.cells):
        cell.metadata = {}
    if edit:
        number, text = edit
        if text is None:
            del book.cells[number - 1]
        else:
            book.cells[number - 1].source = text
    book.metadata = {
        "kernelspec": {
            "display_name": "Python 3", "language": "python", "name": "python3"
        }
    }
    nbformat.write(book, name)


WEIGH = [
    "with_bag = [3900, 3950, 3400]  # g, bird and bag",
    "bag = 150  # g",
    "sum(with_bag) / len(with_bag) - bag",
]
save("weigh.ipynb", WEIGH, [1, 2, 3])

# The bag got a new mass on the page, and nobody ran the cell again.
save("stale.ipynb", WEIGH, [1, 2, 3], edit=(2, "bag = 250  # g"))

# The cell that takes off the bag ran twice.
STRIP = [
    "import numpy as np\n"
    "mass = np.array([3900, 3950, 3400])  # g, bird and bag",
    "mass = mass - 150  # take off the bag",
    'print(mass.mean(), "g")',
]
save("strip.ipynb", STRIP, [1, 2, 2, 3])

SAFE = [
    "import numpy as np\n"
    "with_bag = np.array([3900, 3950, 3400])  # g",
    "def net_mass(readings, bag):\n"
    '    """Masses without the bag, in g."""\n'
    "    return readings - bag",
    "assert net_mass(np.array([3900]), 150)[0] == 3750",
    "net = net_mass(with_bag, 150)",
    'print(net.mean(), "g")',
]
save("safe.ipynb", SAFE, [1, 2, 3, 4, 5])

# For the exercises.
save("triple.ipynb", ["x = 2", "x = x * 3", "print(x + 1)"], [1, 2, 3])
save(
    "gone.ipynb",
    [
        "masses = [3750, 3800, 3250]  # g",
        "birds = 9",
        "total = sum(masses)",
        'print(total / birds, "g for each bird")',
    ],
    [1, 2, 3, 4],
    edit=(2, None),
)

# The notebook of the lab, with its three faults, and its repair.
STRANGER = [
    "import pandas as pd\n"
    'table = pd.read_csv("penguins-raw.csv")',
    "table = table[1:]  # the first row holds the units",
    'mass = table["Body Mass (g)"].fillna(0)\n'
    'print(len(mass), "birds")',
    'kind = table["Species"].str.startswith("Chinstrap")\n'
    'print(round(mass[kind].mean(), 1), "g")',
]
save(
    "stranger.ipynb",
    STRANGER,
    [1, 2, 2, 3, 4],
    edit=(4, STRANGER[3].replace("Chinstrap", "Gentoo")),
)
REPAIRED = [
    STRANGER[0],
    'birds = table.dropna(subset=["Body Mass (g)"])\n'
    'print(len(birds), "birds")',
    'kind = birds["Species"].str.startswith("Gentoo")\n'
    'print(round(birds["Body Mass (g)"][kind].mean(), 1), "g")',
]
save("repaired.ipynb", REPAIRED, [1, 2, 3])
