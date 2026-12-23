"""vLLM-GR's lists against the same prompts in Transformers (Kaggle T4, half precision). check_games.py OUT WORK REF URL. Not part of any PR."""
import argparse, json, lzma, os, statistics, sys, time
from pathlib import Path
from examples.online_serving.demo import server
from examples.online_serving.demo.semantic_id_games import Model
out, work, ref, url = Path(sys.argv[1]), Path(sys.argv[2]), json.loads(lzma.open(sys.argv[3]).read()), sys.argv[4]
demo = server.Demo(Model(argparse.Namespace(work=work)), {"table": server.Backend(url)}); pos = {}
for i, x in enumerate(demo.model.items): pos[x["asin"]] = i
code = lambda i: demo.model.items[i]["code"]
rows = ref["rows"][: int(os.environ.get("PRD2_ROWS", len(ref["rows"])))]; saved = []; ms = []; outside = first = hit = hit_ref = prompt = 0; shared = []
for r in rows:
    h = [pos[a] for a in r["history"]]; t = time.perf_counter(); a = demo.recommend(h, "table"); ms.append((time.perf_counter() - t) * 1000)
    [q] = a["request"]["requests"]; prompt += [int(x) for x in q["tokenized"]["input_ids"]] == r["ids"]
    got = [code(c) if isinstance(c, int) else c for c in a["candidates"]]; outside += sum(not isinstance(c, int) for c in a["candidates"]); want = r["codes"]; saved.append(got)
    shared.append(len(set(got[:10]) & set(want[:10]))); first += got[0] == want[0]; seen = {code(i) for i in h}; y = code(pos[r["next"]])
    top = lambda l: y in [c for c in l if c not in seen][:10]
    hit += top(got); hit_ref += top(want)
n = len(rows); res = {"rows": n, "same prompt": prompt, "answers that are no product": outside, "top 10 shared with Transformers, mean of 10": round(statistics.mean(shared), 2), "same first product": first,
    "next purchase in the top 10, vLLM-GR": hit, "the same, Transformers": hit_ref, "ms per request, median": round(statistics.median(ms), 1), "ms p95": round(sorted(ms)[int(.95 * n)], 1)}
res["pass"] = prompt == n and outside == 0 and res["top 10 shared with Transformers, mean of 10"] >= 9 and first >= .85 * n
(out / "answers.json").write_text(json.dumps(saved, separators=(",", ":"))); (out / "check.json").write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res, indent=1)); sys.exit(not res["pass"])
