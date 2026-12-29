"""Shows a notebook, or runs its cells in the order that you give.

python3 cells.py page FILE         what the file says, nothing runs
python3 cells.py run FILE all      a new start, from top to bottom
python3 cells.py run FILE 1 2 2 3  a new start, in this order

A number in brackets is the run number of the cell, as in Jupyter.
"""
import sys

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError


def run(book, order):
    """Start a new Python and run the cells in the order given."""
    for cell in book.cells:
        cell.outputs = []
        cell.execution_count = None
    client = NotebookClient(book, kernel_name="python3", startup_timeout=300)
    with client.setup_kernel():
        for number in order:
            try:
                client.execute_cell(book.cells[number - 1], number - 1)
            except CellExecutionError:
                return  # the message stands under the cell


def words(output):
    """The text that one output puts under a cell."""
    if output.output_type == "stream":
        return output.text.rstrip()
    if output.output_type == "error":
        return output.ename + ": " + output.evalue
    return output.data["text/plain"]


def page(book):
    """Print each cell with its run number, then its output."""
    for cell in book.cells:
        count = cell.execution_count or " "
        head = f"[{count}]".ljust(5)
        for line in cell.source.splitlines():
            print(head + line)
            head = " " * 5
        for output in cell.outputs:
            for line in words(output).splitlines():
                print("     out: " + line)


if __name__ == "__main__":
    task, name, *order = sys.argv[1:]
    book = nbformat.read(name, as_version=4)
    if task == "run":
        if order == ["all"]:
            order = range(1, len(book.cells) + 1)
        run(book, [int(number) for number in order])
    page(book)
