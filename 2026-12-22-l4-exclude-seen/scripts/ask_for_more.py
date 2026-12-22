"""If a client asks for K items and drops the ones already in the row's history, how many are left?

ask_for_more.py MINIONEREC_DIR RUNS_DIR   (RUNS_DIR/<split>/gr_table/predictions.json.xz, a run without exclusions)
"""
import ast
import csv
import json
import lzma
import sys
from pathlib import Path

md, runs = Path(sys.argv[1]), Path(sys.argv[2])
for cat in ("Office_Products", "Industrial_and_Scientific"):
    with open(next((md / "data/Amazon/test").glob(f"{cat}_*.csv")), newline="") as f:
        history = [set(ast.literal_eval(r["history_item_sid"])) for r in csv.DictReader(f)]
    rows = json.loads(lzma.decompress((runs / cat / "gr_table/predictions.json.xz").read_bytes()))
    assert sorted(r["row"] for r in rows) == list(range(len(history)))
    seen = [[s.strip().strip('"').strip() in history[r["row"]] for s in r["predict"]] for r in rows]
    print(f"{cat}: {len(rows)} rows, longest history {max(map(len, history))} SIDs")
    for k in (10, 20):
        left = [k - sum(row[:k]) for row in seen]
        short = sum(n < 10 for n in left) / len(left)
        print(f"  ask for {k}: {sum(left) / len(left):.2f} left on average, at least {min(left)}; under 10 on {short:.1%} of rows")
