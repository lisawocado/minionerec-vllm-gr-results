"""excluded_sids_i32_le against a running engine, on the rows and results of the runs just made. Not part of any PR.

  edge_cases.py HOST:PORT WORK MINIONEREC_DIR OUT     (OUT/exclude and OUT/plain hold the two full runs)

Mixed lists in one batch, one Generate call, the longest list, five refused lists and an emptied prompt; after each
refusal the same good batch must return the same beams. Writes OUT/edge_cases.json; exits 1 if any check fails.
"""
import json
import sys
from itertools import pairwise
from pathlib import Path

import grpc
import numpy as np
from transformers import AutoTokenizer

from benchmarks.minionerec import upstream as u
from vllm_gr.entrypoints.grpc.generated import vllm_engine_pb2 as pb
from vllm_gr.entrypoints.grpc.generated.vllm_engine_pb2_grpc import VllmEngineStub

addr, work, md, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
stub = VllmEngineStub(grpc.insecure_channel(addr))
prompts = [r["prompt_ids"] for r in json.loads((work / "prompts.json").read_text())["rows"]]
catalog = json.loads((work / "catalog" / "catalog.json").read_text())
tok = AutoTokenizer.from_pretrained(str(work / "model"))
ids = {"".join(sid): tok.convert_tokens_to_ids(sid) for sid in catalog}
category = json.loads((work / "prepare.json").read_text())["category"]
seen = [[ids[s] for s in row.history] for row in u.read_test_rows(u.eval_csv_path(md, category))]
runs = {name: {r["row"]: (r["ids"], r["scores"]) for r in json.loads((out / name / "predictions.json").read_text())}
        for name in ("exclude", "plain")}


def pack(sids):
    return np.asarray(sids, dtype="<i4").tobytes()


def request(row, raw=b""):
    return pb.GenerateRequest(
        tokenized=pb.TokenizedInput(input_ids=prompts[row]),
        sampling_params=pb.SamplingParams(max_tokens=3, temperature=0.0, ignore_eos=True),
        beam_search=pb.BeamSearchOptions(beam_width=50, length_penalty=0.0),
        excluded_sids_i32_le=raw,
    )


def batch(pairs):
    response = stub.GenerateBatch(pb.BatchGenerateRequest(requests=[request(r, raw) for r, raw in pairs]), timeout=120)
    result = []
    for item in response.items:
        flat = list(item.beams.output_ids)
        beams = [flat[a:b] for a, b in pairwise(item.beams.output_offsets)]
        order = sorted(range(len(beams)), key=lambda i: -item.beams.cumulative_logprobs[i])  # stable, as run.py ranks
        result.append(([beams[i] for i in order], [item.beams.cumulative_logprobs[i] for i in order]))
    return result


def same(got, want):  # the same beams in the same order; scores to float32
    return got[0] == [list(x) for x in want[0]] and np.allclose(got[1], want[1], rtol=0, atol=1e-5)


checks = {}
good = [(r, pack(seen[r])) for r in range(8)]


def refused(name, raw, text):
    pairs = [(0, b""), (1, raw)]
    try:
        batch(pairs)
        checks[name] = {"ok": False, "got": "no error"}
        return
    except grpc.RpcError as e:
        code, details = e.code().name, e.details()
    after = all(same(g, runs["exclude"][r]) for g, (r, _) in zip(batch(good), good, strict=True))
    checks[name] = {"ok": code == "INVALID_ARGUMENT" and text in details and after, "code": code, "details": details[:300],
                    "next_batch_unchanged": after}


mixed = [(r, pack(seen[r]) if r % 2 == 0 else b"") for r in range(64)]
got = [g for i in range(0, 64, 8) for g in batch(mixed[i : i + 8])]
checks["mixed_lists_in_one_batch"] = {
    "rows_with_a_list_as_in_the_full_run": sum(same(got[r], runs["exclude"][r]) for r in range(0, 64, 2)),
    "rows_without_as_in_the_plain_run": sum(same(got[r], runs["plain"][r]) for r in range(1, 64, 2)),
    "rows_where_the_two_runs_differ": sum(runs["exclude"][r][0] != runs["plain"][r][0] for r in range(64)),
}
m = checks["mixed_lists_in_one_batch"]
m["ok"] = m["rows_with_a_list_as_in_the_full_run"] == m["rows_without_as_in_the_plain_run"] == 32 and m["rows_where_the_two_runs_differ"] > 0

single = [r.complete for r in stub.Generate(request(0, pack(seen[0])), timeout=120) if r.HasField("complete")]
single.sort(key=lambda c: -c.cumulative_logprob)  # stable
beams = [list(c.output_ids) for c in single]  # alone, not in a batch of 8, so late ranks may differ by rounding
checks["generate_one_row"] = {
    "beams": len(beams), "seen_sids_returned": sum(b in seen[0] for b in beams),
    "same_top10_as_in_the_full_run": beams[:10] == [list(b) for b in runs["exclude"][0][0][:10]],
    "beams_shared_with_the_full_run": len({tuple(b) for b in beams} & {tuple(b) for b in runs["exclude"][0][0]}),
}
g = checks["generate_one_row"]
g["ok"] = g["beams"] == 50 and g["seen_sids_returned"] == 0 and beams[0] == list(runs["exclude"][0][0][0])

# 4,096 entries, the most a list may hold: the row's history plus SIDs that are not in the catalog, shuffled.
rng = np.random.default_rng(0)
known = {tuple(v) for v in ids.values()}
filler = [t for t in ((int(a), int(b), int(c)) for a, b, c in rng.integers(0, len(tok), size=(5000, 3))) if t not in known]
longest = np.asarray([*seen[2], *filler[: 4096 - len(seen[2])]])
rng.shuffle(longest)
full = batch([(r, pack(longest) if r == 2 else raw) for r, raw in good])
checks["longest_list"] = {"entries": len(longest), "ok": len(longest) == 4096 and all(same(g, runs["exclude"][r]) for r, g in enumerate(full))}

refused("unaligned", b"\0" * 16, "has 16 bytes")
refused("negative_token", pack([(1, -2, 3)]), "has a token outside")
refused("outside_vocabulary", pack([(1, 2_000_000, 3)]), "outside the model vocabulary")
refused("too_many", pack([seen[1][0]] * 4097), "at most 4,096")
whole = list(ids.values())  # every SID in the catalog: nothing is left for this prompt
assert len(whole) <= 4096
refused("emptied_prompt", pack(whole), "removed every candidate of prompt 1")
result = {"category": category, "catalog_sids": len(whole), "ok": all(c["ok"] for c in checks.values()), "checks": checks}
print(json.dumps(result, indent=1))
(out / "edge_cases.json").write_text(json.dumps(result, indent=1) + "\n")
sys.exit(int(not result["ok"]))
