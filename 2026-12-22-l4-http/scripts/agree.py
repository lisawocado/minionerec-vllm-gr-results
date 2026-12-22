"""Row agreement of two run.py predictions.json files (rows both have): agree.py A B LABEL [--identical].

Appends one line to agree.jsonl next to B's folder; with --identical, exits 1 unless every row has the same beams in the same order.
"""
import json
import lzma
import sys
from pathlib import Path


def ids(path):
    raw = Path(path).read_bytes()
    return {r["row"]: r["ids"] for r in json.loads(lzma.decompress(raw) if path.endswith(".xz") else raw)}


a, b, label = ids(sys.argv[1]), ids(sys.argv[2]), sys.argv[3]
pairs = [(a[r], b[r]) for r in sorted(a.keys() & b.keys())]
assert pairs, "no common rows"
result = {
    "label": label,
    "rows": len(pairs),
    "all_50_same_order": sum(x == y for x, y in pairs),
    "all_50_same_set": sum(sorted(x) == sorted(y) for x, y in pairs),
    "top10_same_order": sum(x[:10] == y[:10] for x, y in pairs),
    "top10_same_set": sum(sorted(x[:10]) == sorted(y[:10]) for x, y in pairs),
    "top1_same": sum(x[0] == y[0] for x, y in pairs),
}
print(json.dumps(result))
with open(Path(sys.argv[2]).parents[1] / "agree.jsonl", "a") as f:
    f.write(json.dumps(result) + "\n")
sys.exit("--identical" in sys.argv and result["all_50_same_order"] != len(pairs))
