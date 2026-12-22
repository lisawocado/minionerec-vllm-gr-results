# MiniOneRec on vLLM-GR over HTTP on an L4, December 22, 2026

The MiniOneRec recipe with `vllm serve --gr` as the engine: both full test splits sent as
`/v1/completions` requests, compared with `evaluate.py` and row by row with local runs. HTTP
serving is a follow-up on vllm-project/vllm-gr#1265.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, in two sessions the same day on two machines
  (`environment/env_session1.json`, `env_session2.json`). The Python packages were the same
  (`environment/pip_freeze.txt`): vLLM 0.36.0rc0, torch 2.14.0+cu130, Transformers 5.27.1.
- Code: vLLM-GR's runtime (`vllm_gr/`) is main at `4aaaaeca`; the recipe is that of
  vllm-project/vllm-gr#1266 with two follow-up changes, the unconstrained baseline and the HTTP
  option (`run.py --url`). `run_meta.json` names the local build commit, `851bada3`.
- Inputs, checkpoints and Beam settings are the recipe's: beam width 50, 3 tokens, the Constraint
  Table, batch size 8 unless noted. CUDA graphs on, replay observed on both full splits.
- Cache salts: a local run gives each row its own. An HTTP request has one, so the rows of a batch
  share the salt of the first row.

## Result

HTTP minus `evaluate.py`, in percentage points, with paired bootstrap 95% intervals (10,000
resamples):

| Split | Rows | HR@10 | NDCG@10 |
| --- | --- | --- | --- |
| Office | 4,866 | +0.88 [+0.33, +1.44] | +0.54 [+0.26, +0.84] |
| Industrial | 4,533 | +0.11 [-0.38, +0.60] | -0.10 [-0.34, +0.15] |

The verdict "no worse than `evaluate.py` at K=10 by more than 0.5 points" holds on both splits.
Every K is in each `http/report.md`.

HTTP against local runs, in rows that agree (`agreement.jsonl`):

| Comparison | Rows | Same 50 beams, same order | Same top-10 set | Same top item |
| --- | --- | --- | --- | --- |
| Office, first rows, batch size 1, each row its own salt on both sides | 512 | 512 | 512 | 512 |
| Office, first rows, batch size 8, local run given HTTP's shared salts | 512 | 512 | 512 | 512 |
| Office, all rows, local run with a salt per row | 4,866 | 2 | 3,816 | 4,795 |
| Industrial, all rows, local run with a salt per row | 4,533 | 0 | 3,673 | 4,453 |

So on these 512 rows the lists differ only because of the salts. Rows that share a salt can reuse
the start of each other's prompts from the prefix cache. The local runs with a salt per row are
`gr_table` in [`2026-12-22-l4-unconstrained/`](../2026-12-22-l4-unconstrained/README.md).

## Files

| Path | What it is |
| --- | --- |
| `<split>/http/` | The full split over HTTP: predictions, `report.md` and `report.json`, `run_meta.json`, the server's settings (`server.yaml`) |
| `Office_Products/first512/` | The three 512-row runs: `http_batch1`, `local_batch1`, `local_batch8_shared_salts` |
| `agreement.jsonl` | Counts for the second table |
| `scripts/` | `agree.py` (the counts) and `shared_salt.py` (the local run with HTTP's salts) |
| `environment/` | GPU, packages, and `prepare.json` per split |

The server returns no Beam scores, so `scores` is NaN in the HTTP predictions. Unpack with
`xz -dk <path>/predictions.json.xz`; check the files with `sha256sum -c SHA256SUMS`.

Not run: load or latency tests, streaming, other GPUs.
