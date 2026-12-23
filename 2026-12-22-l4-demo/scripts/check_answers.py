"""Part A, C (server side) and D of PASS-CRITERIA.md: the demo's own web endpoint against the recipe's run.py.

  check_answers.py URL OUT WORK200 REF     reads OUT/{table,none}/predictions.json. Not part of any PR.
"""
import json, statistics, sys, time, urllib.request
from pathlib import Path
from transformers import AutoTokenizer
url, out, work, ref = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), json.loads(Path(sys.argv[4]).read_text())
def call(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    with urllib.request.urlopen(urllib.request.Request(url + path, data, {"Content-Type": "application/json"}), timeout=120) as r:
        return json.loads(r.read())
store = call("/api/store"); items = store["items"]; pos = {}
for i, item in enumerate(items):
    pos.setdefault(item["code"], i)
tests = {r["row"]: r for r in ref["rows"]}
rows = json.loads((work / "prompts.json").read_text())["rows"]; tok = AutoTokenizer.from_pretrained(str(work / "model"))
def ask(history, mode):
    t = time.perf_counter(); a = call("/api/recommend", {"history": [pos[s] for s in history], "mode": mode})
    return [items[c]["code"] if isinstance(c, int) else c for c in a["candidates"]], a, (time.perf_counter() - t) * 1000
res = {"store": store["store"], "rows": len(rows), "bars": {}, "reported": {}}
lists = {}
for mode in store["modes"]:
    want = json.loads((out / mode / "predictions.json").read_text())
    same = prompt_same = outside = top_pub = 0; ms = []; seen = []; off = []
    for r, w in zip(rows, want, strict=True):
        got, a, t = ask(tests[r["row"]]["history"], mode)
        [req] = a["request"]["requests"]
        prompt_same += [int(x) for x in req["tokenized"]["input_ids"]] == r["prompt_ids"]
        as_run = got == [tok.decode(ids) for ids in w["ids"]]; same += as_run;  # run.py writes raw token pieces
        ms.append(t); lists[r["row"], mode] = got
        n = sum(c not in pos for c in got[:10]); outside += sum(c not in pos for c in got); off.append(n)
        top_pub += as_run and w["predict"][:10] == tests[r["row"]][mode][:10]
    res["bars"][mode] = {"same 50 in the same order as run.py": same, "same prompt": prompt_same, "answers outside the catalog": outside}
    res["reported"][mode] = {"top 10 equal to the published run": top_pub, "share of top 10 not products": round(sum(off) / 10 / len(rows), 4),
                             "ms per request, web endpoint, median": round(statistics.median(ms), 1), "ms p95": round(sorted(ms)[int(.95 * len(ms))], 1)}
changed = n = 0
for r in rows:
    h = tests[r["row"]]["history"]
    i = next((i for i in range(len(h) - 1) if h[i] != h[i + 1]), None)
    if i is not None:
        n += 1; changed += ask(h[:i] + [h[i + 1], h[i]] + h[i + 2:], "table")[0][:10] != lists[r["row"], "table"][:10]
res["reported"]["swapping the first two neighbours that differ changes the top 10"] = f"{changed} of {n}"
R = len(rows)
res["pass"] = all(b["same 50 in the same order as run.py"] == b["same prompt"] == R for b in res["bars"].values()) and res["bars"]["table"]["answers outside the catalog"] == 0
(out / "check.json").write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res, indent=1))
sys.exit(not res["pass"])
