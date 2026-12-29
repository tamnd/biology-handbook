"""Make extract/stopped-trials.csv: 40 registered studies, 20 that were completed and 20 that were stopped early.

Source: ClinicalTrials.gov, API version 2 (https://clinicaltrials.gov/data-api/api), data of 28 December 2026.
The draw: all interventional studies whose main measurements ended in 2022 and whose results were posted by 30 June 2026.
On that day the list had 3,782 studies with the status "completed" and 860 with the status "terminated". The identifiers of each
list were sorted, and Python drew 20 from each with random.Random(20060313), first from the completed ones. The draw is fixed in IDS below, because the
registry changes every day and the same question gives another list later.

The group of the reason is a reading by the author of the chapter, and it stands in GROUP. The words of the reason are those of the record.
Sex and age are left empty where fewer than 10 people took part, so that no line speaks about single persons.

Run: python -I fetch.py                  asks the registry once, for the 40 records
     python -I fetch.py studies.json     reads a saved answer and asks no server
"""

import csv
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://clinicaltrials.gov/api/v2/studies"
IDS = [
    "NCT01168921", "NCT01950234", "NCT02369016", "NCT02382406", "NCT02656303", "NCT02687360", "NCT03189381", "NCT03238677",
    "NCT03267888", "NCT03494166", "NCT03517111", "NCT03683394", "NCT03687892", "NCT03725384", "NCT03816891", "NCT03875911",
    "NCT03919799", "NCT04269772", "NCT04303572", "NCT04370873", "NCT04424901", "NCT04502433", "NCT04502888", "NCT04508140",
    "NCT04557189", "NCT04580407", "NCT04735393", "NCT04746963", "NCT04765644", "NCT04836312", "NCT04866407", "NCT04889989",
    "NCT04892706", "NCT04936841", "NCT04992494", "NCT05032872", "NCT05066165", "NCT05260333", "NCT05281666", "NCT07072962",
]
GROUP = {
    "NCT01950234": "money or a change of plan", "NCT02382406": "no clear reason", "NCT02656303": "money or a change of plan",
    "NCT02687360": "money or a change of plan", "NCT03189381": "no clear reason", "NCT03517111": "event outside",
    "NCT03687892": "people of the team", "NCT03875911": "event outside", "NCT03919799": "too few participants",
    "NCT04303572": "too few participants", "NCT04424901": "too few participants", "NCT04502433": "too few participants",
    "NCT04502888": "no clear reason", "NCT04508140": "too few participants", "NCT04746963": "health events in the study",
    "NCT04866407": "too few participants", "NCT04889989": "money or a change of plan", "NCT04936841": "no clear reason",
    "NCT05066165": "money or a change of plan", "NCT05281666": "too few participants",
}
HEAD = ["nct", "status", "first_sent_to_register", "start", "participants", "women_and_girls", "men_and_boys", "sex_other_or_missing",
        "age_middle", "age_middle_is", "age_lowest_allowed", "age_highest_allowed", "sex_allowed", "reason_in_the_record", "reason_group"]


def number(age):
    """'18 Years' gives 18; no limit gives an empty cell."""
    return age.split()[0] if age else ""


def total(measure_or_base):
    """The identifier of the column for all participants together."""
    groups = measure_or_base["groups"]
    named = [g["id"] for g in groups if g["title"].strip().lower() == "total"]
    return named[0] if named else groups[-1]["id"]


def row(study):
    p = study["protocolSection"]
    st, el = p["statusModule"], p["eligibilityModule"]
    base = study["resultsSection"]["baselineCharacteristicsModule"]
    col = total(base)
    n = int(next(x["value"] for d in base["denoms"] if d["units"] == "Participants" for x in d["counts"] if x["groupId"] == col))
    sex = {"female": 0, "male": 0}
    middle, kind = "", ""
    for m in base["measures"]:
        cells = [((k.get("title") or c.get("title") or "").lower(), x["value"]) for c in m.get("classes", [])
                 for k in c.get("categories", []) for x in k["measurements"] if x["groupId"] == col]
        if m["title"].startswith("Sex"):
            for name, value in cells:
                if name in sex:
                    sex[name] += int(value)
        if m["title"].startswith("Age") and m["paramType"] in ("MEAN", "MEDIAN") and len(cells) == 1 and not middle:
            middle, kind = cells[0][1], m["paramType"].lower()
    women, men = sex["female"], sex["male"]
    other = n - women - men
    if n < 10:
        women = men = other = middle = kind = ""
    nct = p["identificationModule"]["nctId"]
    status = {"COMPLETED": "completed", "TERMINATED": "stopped"}[st["overallStatus"]]
    why = " ".join((st.get("whyStopped") or "").split())
    return [nct, status, st["studyFirstSubmitDate"], st["startDateStruct"]["date"], n, women, men, other, middle, kind,
            number(el.get("minimumAge")), number(el.get("maximumAge")), el["sex"].lower(), why, GROUP.get(nct, "")]


if len(sys.argv) > 1:
    answer = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
else:
    query = urllib.parse.urlencode({"filter.ids": ",".join(IDS), "pageSize": "40"})
    with urllib.request.urlopen(f"{API}?{query}", timeout=90) as r:
        answer = json.load(r)
rows = sorted((row(s) for s in answer["studies"]), key=lambda r: (r[1], r[0]))
out = HERE / "extract" / "stopped-trials.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(rows)
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/stopped-trials.csv\n", encoding="utf-8")
print(len(rows), "studies,", sum(r[4] for r in rows), "participants")
