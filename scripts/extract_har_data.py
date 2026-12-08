"""Pull the per-person results for the activity-recognition page out of the project's result files.

    python scripts/extract_har_data.py /path/to/activity-recognition-model

Reads results/e1__uci6__m3__p2__seed*.json (leave-one-subject-out, 1D CNN, three seeds) and writes
content/data/har_per_person.json: each person's macro-F1 averaged over the three seeds.
The other numbers on the page (confidence intervals, cross-dataset results) come from the
project's own results/tables.md and are copied by hand into content/data/har_summary.json.
"""
import json
import statistics
import sys
from pathlib import Path

repo = Path(sys.argv[1])
per_person = {}
files = sorted((repo / "results").glob("e1__uci6__m3__p2__seed*.json"))
for path in files:
    run = json.loads(path.read_text())
    for subject, scores in run["per_subject"].items():
        per_person.setdefault(int(subject), []).append(scores["macro_f1"])

people = {str(s): round(sum(v) / len(v), 4) for s, v in sorted(per_person.items())}
out = {
    "source": "results/e1__uci6__m3__p2__seed{0,1,2}.json, per_subject.macro_f1, averaged over seeds",
    "seeds": len(files),
    "mean": round(statistics.mean(people.values()), 4),
    "sd": round(statistics.stdev(people.values()), 4),
    "people": people,
}
dest = Path(__file__).resolve().parent.parent / "content" / "data" / "har_per_person.json"
dest.write_text(json.dumps(out, indent=2) + "\n")
print(f"{len(people)} people, {len(files)} seeds, mean {out['mean']}, worst {min(people.values())}")
