# MiniOneRec on vLLM-GR over gRPC on an L4, December 22, 2026

The MiniOneRec recipe with `vllm serve --gr --grpc` as the engine: both full test splits sent as
`GenerateBatch` requests, compared with `evaluate.py` and row by row with local runs. gRPC is a
follow-up on vllm-project/vllm-gr#1265.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, one session (`environment/env.json`). Packages are in
  `environment/pip_freeze.txt`: vLLM 0.36.0rc0, torch 2.14.0+cu130, Transformers 5.27.1,
  smg-grpc-servicer 0.5.2.
- Code: vLLM-GR's runtime (`vllm_gr/`) is main at `4aaaaeca`; the recipe is that of
  vllm-project/vllm-gr#1273 at `6c4e06af` with the gRPC option added (`run.py --url grpc://...`).
  `run_meta.json` names the local build commit, `fe3aed59`.
- Inputs, checkpoints and Beam settings are the recipe's: beam width 50, 3 tokens, the Constraint
  Table, batch size 8.
- CUDA graphs on. The gRPC service does not expose the graph counters, so `run_meta.json` says
  "replay not observed". For the two full splits the server was started through
  `scripts/serve_counters.py`, which prints the counters when the server stops. They show the
  prefill graph replayed for every batch (`server_graph_counters.json`).
- Cache salts: a local run gives each row its own. A gRPC request has no field for one, so all rows
  share the prefix cache.

## Result

gRPC minus `evaluate.py`, in percentage points, with paired bootstrap 95% intervals (10,000
resamples):

| Split | Rows | HR@10 | NDCG@10 |
| --- | --- | --- | --- |
| Office | 4,866 | +0.90 [+0.33, +1.46] | +0.55 [+0.27, +0.85] |
| Industrial | 4,533 | +0.07 [-0.42, +0.55] | -0.11 [-0.35, +0.14] |

The verdict "no worse than `evaluate.py` at K=10 by more than 0.5 points" holds on both splits.
Every K is in each `grpc/report.md`.

Rows that agree (`agreement.jsonl`):

| Comparison | Rows | Same 50 beams, same order | Same top-10 set | Same top item |
| --- | --- | --- | --- | --- |
| Office, first rows, gRPC and a local run without salts | 512 | 512 | 512 | 512 |
| Office, first rows, gRPC and gRPC again, server started with the README command | 512 | 512 | 512 | 512 |
| Office, all rows, gRPC and a local run with a salt per row | 4,866 | 0 | 3,820 | 4,787 |
| Industrial, all rows, gRPC and a local run with a salt per row | 4,533 | 0 | 3,652 | 4,462 |

In the two 512-row comparisons the beam scores are equal too, on every beam. So on these rows the
lists differ from the recipe's usual local run only because of the salts. The local runs with a salt
per row are `gr_table` in [`2026-12-22-l4-unconstrained/`](../2026-12-22-l4-unconstrained/README.md).

## Files

| Path | What it is |
| --- | --- |
| `<split>/grpc/` | The full split over gRPC: predictions with scores, `report.md` and `report.json`, `run_meta.json`, the server's settings (`server.yaml`) and graph counters |
| `Office_Products/first512/` | `local_no_salts` and `grpc_repeat` |
| `agreement.jsonl` | Counts for the second table |
| `scripts/` | `agree.py` (the counts), `no_salt.py` (the local run without salts), `serve_counters.py` |
| `environment/` | GPU, packages, and `prepare.json` per split |

Unpack with `xz -dk <path>/predictions.json.xz`; check the files with `sha256sum -c SHA256SUMS`.

Not run: load or latency tests, other GPUs.
