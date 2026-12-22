"""Does excluded_sids do what its docs say on MiniOneRec? check_exclusion.py EXCLUDED PLAIN MINIONEREC_DIR CATEGORY OUT_JSON LABEL

EXCLUDED is a run.py --exclude-seen predictions.json, PLAIN one without it, on the same rows. Not part of any PR.
Exits 1 if a returned SID is in its row's history, is not in the catalog or is returned twice, or if a row is missing.
"""
import json
import lzma
import sys
from collections import Counter
from pathlib import Path

from benchmarks.minionerec import upstream as u
from benchmarks.minionerec.ranking_metrics import clean_prediction


def load(path):
    raw = Path(path).read_bytes()
    rows = {r["row"]: r for r in json.loads(lzma.decompress(raw) if path.endswith(".xz") else raw)}
    return {r: ([clean_prediction(s) for s in row["predict"]], row["scores"]) for r, row in rows.items()}


exc, plain = load(sys.argv[1]), load(sys.argv[2])
md, cat, out, label = Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5]), sys.argv[6]
test = u.read_test_rows(u.eval_csv_path(md, cat))
catalog = {row.sid for row in u.read_info(u.info_path(md, cat))}
n = len(exc)
left = {r: [(s, x) for s, x in zip(*plain[r], strict=True) if s not in test[r].history] for r in exc if r in plain}
want = {r: [s for s, _ in row] for r, row in left.items()}
gaps = [abs(dict(zip(*exc[r], strict=True))[s] - x) for r, row in left.items() for s, x in row if s in exc[r][0]]
beams = Counter(len(sids) for sids, _ in exc.values())
result = {
    "label": label,
    "rows": n,
    "rows_with_a_history": sum(bool(test[r].history) for r in exc),
    "rows_where_plain_returned_a_seen_sid": sum(len(want[r]) < len(plain[r][0]) for r in want),
    "seen_sids_returned": sum(s in test[r].history for r, (sids, _) in exc.items() for s in sids),
    "sids_not_in_catalog": sum(s not in catalog for sids, _ in exc.values() for s in sids),
    "duplicate_sids": sum(len(sids) - len(set(sids)) for sids, _ in exc.values()),
    "beams_per_row": dict(sorted(beams.items())),
    "top1_same": sum(exc[r][0][:1] == want[r][:1] for r in want),
    "top10_same_order": sum(exc[r][0][:10] == want[r][:10] for r in want),
    "top10_same_set": sum(set(exc[r][0][:10]) == set(want[r][:10]) for r in want),
    "whole_kept_list_same_order": sum(exc[r][0][: len(want[r])] == want[r] for r in want),
    "whole_kept_list_same_set": sum(set(exc[r][0][: len(want[r])]) == set(want[r]) for r in want),
    "kept_sids_missing": sum(len(set(want[r]) - set(exc[r][0])) for r in want),
    "max_score_gap": max(gaps, default=None),
}
print(json.dumps(result))
out.write_text(json.dumps(result, indent=1) + "\n")
bad = result["seen_sids_returned"] or result["sids_not_in_catalog"] or result["duplicate_sids"] or len(want) != n or n != len(test)
sys.exit(int(bool(bad)))
