# MiniOneRec with the items each user has already seen excluded, on an L4, December 22, 2026

The MiniOneRec recipe with every row's own history sent as `excluded_sids`, the per-request item
exclusion proposed in vllm-project/vllm-gr#1208. Both full test splits, compared with the same
recipe without exclusions.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09 (`environment/env.json`). Packages are in
  `environment/pip_freeze.txt`: vLLM 0.36.0rc0, torch 2.14.0+cu130, Transformers 5.27.1.
- Code: `vllm_gr/` is that of vllm-project/vllm-gr#1211 at `c3c95eee`, which carries #1209 and #1210.
  The recipe is #1273 at `c1cebf2f` and #1283 at `f75c87f7` plus `exclude-seen.diff`, which adds
  `run.py --exclude-seen`. `run_meta.json` names the local build commit, `345f2a9f`. This rebuilds
  its source tree:

  ```bash
  git clone https://github.com/vllm-project/vllm-gr && cd vllm-gr
  r1273=c1cebf2f962c5583e1acf18cf7f33c4f27b74bd5
  r1211=c3c95eee6f8975eb53a93afa1451b9608adac4ab
  r1283=f75c87f762f3f6e7e5e7c12cd23cbcb7d366ddec
  git fetch origin $r1273 $r1211 $r1283
  git checkout $r1273 && git merge --no-edit $r1211 && git merge --no-edit $r1283
  git apply --index /path/to/exclude-seen.diff
  git write-tree   # 3de10a955bd4cd37990bdbdf0c6804c7a3fe4bff
  ```

- Inputs, checkpoints and Beam settings are the recipe's: beam width 50, 3 tokens, the Constraint
  Table, batch size 8, a cache salt per row. Offline engine, CUDA graphs, replay observed. The only
  other engine setting is `gr.enable_sid_exclusions: true`.
- A run without exclusions, from the same build and session, gave the same lists and scores on every
  row as `gr_table` in [`2026-12-22-l4-unconstrained/`](../2026-12-22-l4-unconstrained/README.md), so
  only its `run_meta.json` is here.

## Result

| | Office | Industrial |
| --- | --- | --- |
| Rows | 4,866 | 4,533 |
| Seen SIDs returned without exclusions | 12,474 on 4,710 rows | 11,229 on 4,395 rows |
| Seen SIDs returned with exclusions | 0 | 0 |
| Rows with 50 distinct catalog SIDs, with exclusions | 4,866 | 4,533 |
| Rows whose list starts with the unseen SIDs of the run without exclusions, in the same order | 4,866 | 4,533 |
| Largest score difference on those SIDs | 0.0000019 | 0.0000019 |
| Beam loop with / without exclusions, one run each | 69.2 s / 69.8 s | 65.6 s / 64.8 s |

`checks.jsonl` holds these counts, and `<split>/exclude/unseen.md` compares the lists with
`evaluate.py`'s.

What this does not show: that removing seen items after the search fails on MiniOneRec. Its histories
hold at most 10 SIDs, so a client that asks for 20 items and drops the seen ones always has 10 left. A
client that asks for only 10 ends up with fewer on 87.4% (Office) and 82.5% (Industrial) of rows
(`scripts/ask_for_more.py`).

## Files

| Path | What it is |
| --- | --- |
| `<split>/exclude/` | The run with exclusions: predictions with scores, `run_meta.json`, and the unseen-items report of #1283 (`unseen.md`, `unseen.json`) |
| `<split>/plain/run_meta.json` | Settings and timing of the run without exclusions |
| `checks.jsonl` | Output of `scripts/check_exclusion.py` against the published `gr_table` runs |
| `exclude-seen.diff` | The change that adds `run.py --exclude-seen` |
| `scripts/` | `check_exclusion.py` (run from the rebuilt vLLM-GR tree with `PYTHONPATH=.`) and `ask_for_more.py` |
| `environment/` | GPU, packages, and `prepare.json` per split |

Unpack with `xz -dk <path>/predictions.json.xz`; check the files with `sha256sum -c SHA256SUMS`.

Not run: HTTP, gRPC, NPU, longer histories (the limit is 4,096 SIDs per prompt), other batch sizes.
