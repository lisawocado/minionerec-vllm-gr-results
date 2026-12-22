# MiniOneRec on vLLM-GR: unconstrained Beam baseline on an L4, December 22, 2026

Unconstrained Beam search (no catalog constraint) on both full test splits, in vLLM-GR and in
vLLM's own `LLM.beam_search`, on the same vLLM version, as asked on vllm-project/vllm-gr#1265.
The unchanged recipe with the Constraint Table ran in the same session as an anchor. Nothing
here comes from any other run.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, CUDA 13.0 (`environment/nvidia_smi.txt`). All runs
  below ran one after another on this card in one session.
- vLLM 0.36.0rc0, torch 2.14.0+cu130, Transformers 5.27.1 on every run (`environment/`).
- vLLM-GR at `1b706311` (vllm-project/vllm-gr#1266 when run), on main `3896165d`.
- MiniOneRec at `0cbd94de`; checkpoints `kkknight/MiniOneRec` at revision `365a03fc`; prompts
  from the recipe's `prepare.py`, the same prompt ids as `evaluate.py`; each split's row
  targets were checked against the `evaluate.py` output in this repository's top folder.
- Decoding, the same on every run: beam width 50, 3 tokens, temperature 0, `ignore_eos`, length
  penalty 0, one cache salt per row.

| Run | What it is |
| --- | --- |
| `gr_none` | vLLM-GR, `benchmarks.minionerec.run` with `gr.constraint_mode: none` and no Constraint Table (`scripts/gr_none.py`; nothing else changed). CUDA graphs, replay observed. |
| `native` | vLLM's own `LLM.beam_search`, from the same vLLM wheel, in an environment without vLLM-GR (shared packages at the same versions), `max_logprobs` 100, otherwise vLLM's default engine settings (`scripts/native_beam.py`). Prompts in chunks of 512 rows. |
| `gr_table` | vLLM-GR, the unchanged recipe (`run.py` with the Constraint Table). CUDA graphs, replay observed. |

## Result

HR@10 / NDCG@10, 4,866 Office and 4,533 Industrial rows, 50 beams of 3 tokens on every row:

| Run | Office_Products | Industrial_and_Scientific |
| --- | --- | --- |
| `gr_none`: vLLM-GR, unconstrained | 0.1017 / 0.0702 | 0.1061 / 0.0718 |
| `native`: vLLM `LLM.beam_search`, unconstrained | 0.1025 / 0.0710 | 0.1057 / 0.0715 |
| `gr_table`: vLLM-GR with the Constraint Table | 0.1683 / 0.1301 | 0.1586 / 0.1166 |
| `evaluate.py` (top folder, December 17) | 0.1587 / 0.1247 | 0.1582 / 0.1176 |

`gr_none` minus `native`, in points, paired 95% bootstrap intervals (10,000 resamples):

| Split | HR@10 | NDCG@10 | Same top item | Same top-10 set |
| --- | --- | --- | --- | --- |
| Office_Products | -0.08 [-0.18, +0.02] | -0.08 [-0.14, -0.03] | 4,751 of 4,866 rows | 3,649 |
| Industrial_and_Scientific | +0.04 [+0.00, +0.11] | +0.03 [-0.01, +0.07] | 4,412 of 4,533 rows | 3,579 |

Every lower bound is above -0.5, so vLLM-GR is no worse than vLLM's beam search at K=10 by more
than 0.5 points on both splits. On Office the NDCG@10 interval excludes zero.

Against `evaluate.py`, both unconstrained runs are 5.2 to 5.7 points lower on HR@10
(`gr_none` -5.69 [-6.39, -5.01] Office, -5.21 [-5.89, -4.54] Industrial; `native` -5.61
[-6.31, -4.93], -5.25 [-5.93, -4.59]), so neither meets the `evaluate.py` bar. Without the
catalog, the checkpoints often generate text instead of an SID: 77.3% of the top-10 beams on
Office and 74.0% on Industrial are not catalog SIDs in `gr_none` (77.3% and 74.1% in `native`).
Almost all of those are not of the `<a_N><b_N><c_N>` form at all (Office examples: `AmazonBasics`,
`Pentel`, `Swingline`); 0.6% (Office) and 0.8% (Industrial) of the top-10 beams have that form but
are not in the catalog. `evaluate.py` constrains decoding to catalog SIDs. One Office row and one
to three Industrial rows of the unconstrained runs have two beams that decode to the same text
from different token ids.

`gr_table` gives the same numbers as the December 22 nightly test in
[`../2026-12-22-l4-vllm-0.36/`](../2026-12-22-l4-vllm-0.36/README.md), intervals included:
+0.97 [+0.41, +1.52] and +0.54 [+0.26, +0.84] points (Office), +0.04 [-0.46, +0.55] and
-0.10 [-0.35, +0.16] (Industrial) against `evaluate.py`. It is a rerun of the same commit on the
same card type, not that test's own run, and its per-row predictions are kept here.

Speed is reported apart from accuracy: the measured Beam loop took 80 s (Office) and 78 s
(Industrial) in `gr_none`, and 1,325 s and 1,212 s in `native` (`run_meta.json`, `loop_wall_s`).

## How it was scored

In the same session, with the recipe's `benchmarks/minionerec/compare.py` (`compare()`): each
run against `evaluate.py`, and `gr_none` against `native` with `native`'s ranked lists as the
reference. The agreement counts compare the ranked `predict` lists of the two runs row by row.
A beam is invalid when its text is not a catalog SID. Every number above is in
`<split>/analysis.json` and `<split>/analysis.md`, or can be recomputed from the predictions.

## Files

| Path | What it is |
| --- | --- |
| `<split>/<run>/predictions.json.xz` | Per-row predictions, run.py's record format: `row`, `output` (target), ranked `predict`, `ids`, `scores` (cumulative logprob), `invalid`, `unique`, `reordered` |
| `<split>/<run>/run_meta.json` | Versions, GPU, engine and Beam settings, timings |
| `<split>/analysis.json`, `analysis.md` | Each run against `evaluate.py` (every K), the run pairs, invalid SIDs |
| `scripts/` | The two run scripts (`gr_none.py`, `native_beam.py`) |
| `environment/` | GPU and driver, versions and `pip freeze` of both environments, commits, `prepare.json` per split |
| `logs/` | Step logs, step timings, the 16-row smoke check run first (upload links removed) |

Unpack with `xz -dk <split>/<run>/predictions.json.xz`. Check the files with
`sha256sum -c SHA256SUMS`, and the unpacked predictions with:

```text
0a56e5c551ccdd8cdfd4eaca9ecffaf86c5799dc3f815004c9675e99edc13bb2  Office_Products/gr_none/predictions.json
cf6c69cf1b7c120f3ef7ad974b215a71a54ad6c37740d5217387f132ec88358d  Office_Products/native/predictions.json
7b3ea89c242d383c503dc83acfa19e8c076c4cb820cae8bf6bce417736bda0e1  Office_Products/gr_table/predictions.json
09a1e893899aa94aae983c5f2cb5c60431bd16257dd9d01620b4b4eaf5aa3e91  Industrial_and_Scientific/gr_none/predictions.json
52816431028f314e770a1a0394a4e4e9873bb57522cacbf5caa1dec83b814111  Industrial_and_Scientific/native/predictions.json
d164879c69b7c686fce9c5de53192a468cbefe4ae56d7a37f281378dc5ae9ab0  Industrial_and_Scientific/gr_table/predictions.json
```

Not run: other GPUs, eager mode, HTTP serving, other decoding settings.
