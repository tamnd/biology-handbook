"""Check the files of the data set `E1/peppered-moths` that a person downloaded from Dryad, and write SHA256SUMS.

The data set is at https://doi.org/10.5061/dryad.962262h9. On 2026-12-28 Dryad gave its files only to a person who is logged in:
the page says "You must be logged in to download these files", the public API answers 401 with no account, and the links
of the page answer 403 to a program. So this script does not download. A person logs in, downloads the files from the
page into a new empty folder outside this repository, and runs the script on that folder. The list below has the names,
the sizes in bytes and the MD5 sums that the public API gave on 2026-12-28.

The files are data from outside. Never run a file from them, and read them only with `python3 -I`.

Run: python3 -I fetch.py FOLDER   checks each file of FOLDER against the list, then writes SHA256SUMS
     python3 -I fetch.py --list   compares the list with the public API of Dryad, and writes nothing
The script needs only the Python standard library. It makes no extract yet: a person must first see the files.
"""

import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://datadryad.org/api/v2/versions/26803/files?per_page=100"

FILES = [
    ("README_for_SwedenPepperedmoth2007Ppt.txt", 3812, "22042b2f39b27a2f7b1a9ff83505c658"),
    ("README_for_Swedentalk220807.txt", 4131, "4e557c7099293af875ebcce5b935628f"),
    ("SwedenPepperedmoth2007Ppt.pdf", 6064681, "1f909bb196e7d92f3cf53f939ba01b75"),
    ("Swedentalk220807.pdf", 64577, "294a99a62d478d9eebd860958c56383c"),
    ("Swedentalk220807.txt", 21912, "0515deaa56d75a8b47cd2c55ae07c94a"),
]


def on_server():
    with urllib.request.urlopen(API, timeout=60) as answer:
        files = json.load(answer)["_embedded"]["stash:files"]
    return {(f["path"], f["size"], f["digest"]) for f in files}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--list":
        same = on_server() == set(FILES)
        print("The list is the list of Dryad." if same else "The list of Dryad has changed.")
        return 0 if same else 1
    lines, faults = [], 0
    for name, size, md5 in FILES:
        try:
            with open(os.path.join(sys.argv[1], name), "rb") as f:
                data = f.read()
        except FileNotFoundError:
            print(f"{name}: not in the folder")
            faults += 1
            continue
        if len(data) != size or hashlib.md5(data).hexdigest() != md5:
            print(f"{name}: not the file of Dryad")
            faults += 1
            continue
        lines.append(f"{hashlib.sha256(data).hexdigest()}  {name}\n")
    if faults:
        return 1
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
        f.writelines(lines)
    print(f"{len(lines)} files are the files of Dryad; SHA256SUMS is written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
