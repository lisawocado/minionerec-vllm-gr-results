"""vLLM's own beam search (LLM.beam_search) on prepared MiniOneRec prompts, no vLLM-GR installed.

Not part of any PR. Same token-id prompts, model folder, beam width (50), 3 steps, temperature 0,
ignore_eos and no length penalty as the vLLM-GR runs; predictions.json has run.py's record shape.
Prompts go in chunks (--concurrency rows per beam_search call) so memory stays bounded; the
chunking does not change any beam. With --budget-s, the run stops after its first chunk (exit 3)
when the projected time for all rows is over budget.

  python native_beam.py --work W --out-dir O [--limit N] [--concurrency 512] [--budget-s S]
"""
import argparse
import importlib.util
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

BEAM_WIDTH = 50
DECODE_STEPS = 3


def utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def generated(seq_tokens, prompt):
    full = [int(t) for t in seq_tokens]
    if len(full) == len(prompt) + DECODE_STEPS and full[: len(prompt)] == prompt:
        return full[-DECODE_STEPS:], "prompt+3"
    if len(full) == DECODE_STEPS:
        return full, "3"
    raise RuntimeError(f"beam of {len(full)} tokens for a {len(prompt)}-token prompt")


def record(row, target, prompt, output, tokenizer, catalog_sids, shapes):
    beams = []
    for seq in output.sequences:
        ids, shape = generated(seq.tokens, prompt)
        shapes[shape] = shapes.get(shape, 0) + 1
        beams.append((ids, float(seq.cum_logprob)))
    key = lambda b: b[1] if b[1] == b[1] else float("-inf")  # NaN last
    ranked = sorted(beams, key=key, reverse=True)
    predict = ["".join(tokenizer.convert_ids_to_tokens(ids)) for ids, _ in ranked]
    return {
        "row": row,
        "output": target + "\n",
        "predict": predict,
        "ids": [ids for ids, _ in ranked],
        "scores": [s for _, s in ranked],
        "invalid": sum(p not in catalog_sids for p in predict),
        "unique": len(set(predict)),
        "reordered": [i for i, _ in ranked] != [i for i, _ in beams],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--concurrency", type=int, default=512)
    ap.add_argument("--budget-s", type=float, default=None)
    ap.add_argument("--max-model-len", type=int, default=1024)
    ap.add_argument("--gpu-memory-utilization", type=float, default=0.8)
    a = ap.parse_args()
    if importlib.util.find_spec("vllm_gr") is not None:
        raise SystemExit("vllm_gr is importable here; native vLLM must run without it")
    a.out_dir.mkdir(parents=True, exist_ok=True)
    started = utc()
    work = a.work.resolve()
    prepared = json.loads((work / "prepare.json").read_text())
    rows = json.loads((work / "prompts.json").read_text())["rows"][: a.limit]
    catalog_sids = {"".join(t) for t in json.loads((work / "catalog" / "catalog.json").read_text())}
    longest = max(len(r["prompt_ids"]) for r in rows)
    if longest + DECODE_STEPS > a.max_model_len:
        raise SystemExit(f"longest prompt {longest} does not fit --max-model-len")

    import torch
    import transformers
    import vllm
    from transformers import AutoTokenizer
    from vllm import LLM
    from vllm.sampling_params import BeamSearchParams

    engine = dict(
        model=str(work / "model"),
        max_model_len=a.max_model_len,
        enable_prefix_caching=True,
        max_logprobs=2 * BEAM_WIDTH,  # beam_search asks for 2 x beam_width logprobs per step
        gpu_memory_utilization=a.gpu_memory_utilization,
        seed=0,
    )
    params = BeamSearchParams(
        beam_width=BEAM_WIDTH,
        max_tokens=DECODE_STEPS,
        ignore_eos=True,
        temperature=0.0,
        length_penalty=0.0,
        include_stop_str_in_output=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(str(work / "model"))
    t0 = time.perf_counter()
    llm = LLM(**engine)
    engine_start_s = time.perf_counter() - t0
    t1 = time.perf_counter()
    # Cache salts as run.py sets them: prefix caching shares a prompt among its own beams only.
    llm.beam_search([{"prompt_token_ids": list(rows[0]["prompt_ids"]), "cache_salt": "warmup0"}], params)
    warmup_s = time.perf_counter() - t1

    records, chunk_s, shapes = [], [], {}
    stopped = None
    t_loop = time.perf_counter()
    for start in range(0, len(rows), a.concurrency):
        chunk = list(range(start, min(start + a.concurrency, len(rows))))
        tc = time.perf_counter()
        outs = llm.beam_search(
            [{"prompt_token_ids": list(rows[r]["prompt_ids"]), "cache_salt": f"row{r}"} for r in chunk], params
        )
        chunk_s.append(time.perf_counter() - tc)
        for r, out in zip(chunk, outs, strict=True):
            records.append(record(r, rows[r]["target"], rows[r]["prompt_ids"], out, tokenizer, catalog_sids, shapes))
        done = len(records)
        elapsed = time.perf_counter() - t_loop
        projected = elapsed / done * len(rows)
        print(f"native {prepared['category']}: {done}/{len(rows)} rows, {elapsed:.0f} s, projected {projected:.0f} s", flush=True)
        if a.budget_s and start == 0 and len(rows) > len(chunk) and projected > a.budget_s:
            stopped = {"after_rows": done, "elapsed_s": round(elapsed, 1), "projected_s": round(projected, 1), "budget_s": a.budget_s}
            break
    loop_wall_s = time.perf_counter() - t_loop

    (a.out_dir / "predictions.json").write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n")
    mc = llm.llm_engine.model_config
    model_info = {k: str(getattr(mc, k, None)) for k in ("architectures", "architecture", "model_impl", "dtype", "max_logprobs")}
    gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version", "--format=csv,noheader"],
                         capture_output=True, text=True).stdout.strip()
    meta = {
        "runner": "native_beam.py (vllm.LLM.beam_search, no vllm_gr)",
        "started_utc": started, "finished_utc": utc(),
        "category": prepared["category"], "rows": len(records), "rows_requested": len(rows),
        "stopped_over_budget": stopped,
        "beam_search_params": {"beam_width": BEAM_WIDTH, "max_tokens": DECODE_STEPS, "ignore_eos": True,
                               "temperature": 0.0, "length_penalty": 0.0},
        "engine_kwargs": engine, "concurrency": a.concurrency, "model": model_info, "cache_salt": "row{r}",
        "rows_reordered": sum(r["reordered"] for r in records), "token_shapes": shapes,
        "versions": {"vllm": vllm.__version__, "torch": torch.__version__, "cuda": torch.version.cuda,
                     "transformers": transformers.__version__},
        "gpu": gpu, "engine_start_s": round(engine_start_s, 2), "warmup_s": round(warmup_s, 3),
        "loop_wall_s": round(loop_wall_s, 3), "chunk_s": [round(s, 2) for s in chunk_s],
    }
    (a.out_dir / "run_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(f"{len(records)} rows in {loop_wall_s:.1f} s; wrote {a.out_dir}")
    return 3 if stopped else 0


if __name__ == "__main__":
    raise SystemExit(main())
