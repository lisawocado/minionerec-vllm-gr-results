"""Row agreement of two run.py predictions.json files (rows both have): agree.py A B LABEL [--identical].

Appends one line to agree.jsonl next to B's folder; with --identical, exits 1 unless every row has the same beams in the same order.
"""
import json
import lzma
import sys
from pathlib import Path


def load(path):
    raw = Path(path).read_bytes()
    return {r["row"]: r for r in json.loads(lzma.decompress(raw) if path.endswith(".xz") else raw)}


a, b, label = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3]
rows = sorted(a.keys() & b.keys())
assert rows, "no common rows"
pairs = [(a[r]["ids"], b[r]["ids"]) for r in rows]
result = {
    "label": label,
    "rows": len(pairs),
    "all_50_same_order": sum(x == y for x, y in pairs),
    "all_50_same_set": sum(sorted(x) == sorted(y) for x, y in pairs),
    "top10_same_order": sum(x[:10] == y[:10] for x, y in pairs),
    "top10_same_set": sum(sorted(x[:10]) == sorted(y[:10]) for x, y in pairs),
    "top1_same": sum(x[0] == y[0] for x, y in pairs),
}
gaps = [abs(s - t) for r in rows if a[r]["ids"] == b[r]["ids"] and a[r].get("scores") and b[r].get("scores")
        for s, t in zip(a[r]["scores"], b[r]["scores"], strict=True)]
if gaps:
    result["max_score_gap_on_equal_rows"] = max(gaps)
print(json.dumps(result))
with open(Path(sys.argv[2]).parents[1] / "agree.jsonl", "a") as f:
    f.write(json.dumps(result) + "\n")
sys.exit("--identical" in sys.argv and result["all_50_same_order"] != len(pairs))
