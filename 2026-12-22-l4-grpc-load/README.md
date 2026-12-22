# MiniOneRec on vLLM-GR over gRPC under load on an L4, December 22, 2026

Speed and latency of the MiniOneRec recipe's gRPC server when several callers send at once, plus the
same with vLLM's IR wrapping off (`ir_enable_torch_wrap: false`). Office Products rows only. A
follow-up on vllm-project/vllm-gr#1265.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, one session (`environment/env.json`). Client and server
  ran on the same machine. Packages are in `environment/pip_freeze.txt`: vLLM 0.36.0rc0,
  torch 2.14.0+cu130, Transformers 5.27.1.
- Code: vLLM-GR's runtime (`vllm_gr/`) is main at `4aaaaeca`; the recipe is that of
  vllm-project/vllm-gr#1278 at `3c7939d8` with the load test added
  (`benchmarks/minionerec/grpc_load.py`). `run_meta.json` names the local build commit, `7ee12752`.
- Server: `scripts/step_load.sh` starts it with the recipe's `server.yaml` and two overrides, beam
  batch sizes 1, 2, 4 and 8 and no prefix cache. `run_meta.json` and `server.yaml` show the recipe's
  settings before these overrides. The second server adds
  `--compilation-config '{"ir_enable_torch_wrap": false}'`.
- Beam settings are the recipe's: beam width 50, 3 tokens, the Constraint Table.
- CUDA graphs on. The prefill graph was replayed for every request (`server_graph_counters.json`).
  There is no counter for the Beam steps: `full_dispatches` is always 0.
- Load: a closed loop. Each caller sends its next request when the last one returns. 300 requests
  per line of the table, after one untimed pass per batch size. Two sweeps with IR wrapping on, one
  with it off.

## Speed

Rows per second, and latency p50 / p99 in ms:

| Rows per request | Callers | Rows/s, sweep 1 | sweep 2 | wrapping off | p50 / p99, sweep 1 | sweep 2 | wrapping off |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 22.4 | 22.0 | 22.2 | 45 / 46 | 45 / 47 | 45 / 46 |
| 1 | 2 | 23.1 | 22.7 | 22.9 | 86 / 88 | 88 / 89 | 87 / 89 |
| 1 | 4 | 23.1 | 22.6 | 22.9 | 173 / 176 | 177 / 179 | 175 / 176 |
| 1 | 8 | 23.1 | 22.7 | 22.9 | 347 / 349 | 353 / 355 | 349 / 352 |
| 1 | 16 | 23.0 | 22.7 | 22.9 | 694 / 697 | 705 / 707 | 698 / 700 |
| 2 | 1 | 38.5 | 36.1 | 37.9 | 52 / 53 | 55 / 58 | 53 / 54 |
| 2 | 2 | 39.5 | 36.3 | 37.7 | 101 / 104 | 110 / 112 | 106 / 109 |
| 2 | 4 | 39.5 | 36.3 | 37.2 | 202 / 206 | 220 / 226 | 215 / 218 |
| 2 | 8 | 39.3 | 36.3 | 37.1 | 407 / 413 | 441 / 451 | 431 / 435 |
| 2 | 16 | 38.9 | 36.3 | 36.6 | 823 / 829 | 881 / 886 | 875 / 883 |
| 4 | 1 | 54.9 | 53.4 | 53.0 | 72 / 80 | 74 / 81 | 75 / 83 |
| 4 | 2 | 54.6 | 53.2 | 53.4 | 146 / 158 | 150 / 162 | 150 / 161 |
| 4 | 4 | 53.9 | 53.3 | 53.1 | 296 / 317 | 299 / 320 | 300 / 317 |
| 4 | 8 | 53.5 | 53.2 | 53.5 | 598 / 618 | 600 / 623 | 597 / 626 |
| 4 | 16 | 53.3 | 53.1 | 53.4 | 1201 / 1236 | 1205 / 1233 | 1197 / 1228 |
| 8 | 1 | 67.8 | 68.7 | 69.3 | 115 / 134 | 115 / 132 | 114 / 131 |
| 8 | 2 | 68.7 | 69.1 | 70.2 | 231 / 255 | 230 / 253 | 227 / 249 |
| 8 | 4 | 68.5 | 69.0 | 70.1 | 465 / 499 | 462 / 502 | 456 / 489 |
| 8 | 8 | 68.8 | 69.0 | 70.0 | 930 / 977 | 925 / 967 | 911 / 957 |
| 8 | 16 | 68.9 | 68.9 | 70.4 | 1854 / 1905 | 1854 / 1932 | 1816 / 1858 |

- The engine runs one Beam request at a time. More callers add waiting, not throughput; more rows in
  a request do raise it.
- In all 18,000 requests the beams and scores were those of the untimed pass.
- The two sweeps differ by up to 10%, most at 2 rows per request. With IR wrapping off, rows/s is
  within 3% of the mean of the two sweeps on every line.

## Results on the full split

After the load test each server ran the full Office split once, 8 rows per request, one caller:
71.1 s with IR wrapping on, 71.7 s with it off. The same split took 53.2 s in
[`2026-12-22-l4-grpc/`](../2026-12-22-l4-grpc/README.md), another session, with the prefix cache on.

| Rows | HR@10 | NDCG@10 |
| --- | --- | --- |
| 4,866 | 0.1683, +0.97 [+0.41, +1.52] | 0.1301, +0.54 [+0.26, +0.84] |

Differences are vLLM-GR minus `evaluate.py`, in percentage points, with paired bootstrap 95%
intervals (10,000 resamples). The verdict "no worse than `evaluate.py` at K=10 by more than 0.5
points" holds. The numbers are the same for both servers, because their `predictions.json` files are
byte-identical (SHA-256 `7b3ea89c...`), so only one copy is here.

Rows that agree with this run (`agreement.jsonl`):

| Compared with | Same 50 beams, same order | Same top-10 set | Same top item |
| --- | --- | --- | --- |
| IR wrapping off | 4,866 | 4,866 | 4,866 |
| The recipe's local run, a cache salt per row (`gr_table` in [`2026-12-22-l4-unconstrained/`](../2026-12-22-l4-unconstrained/README.md)) | 4,866 | 4,866 | 4,866 |
| gRPC with the prefix cache on ([`2026-12-22-l4-grpc/`](../2026-12-22-l4-grpc/README.md)) | 0 | 3,820 | 4,787 |

In the first two the scores are equal too.

## Files

| Path | What it is |
| --- | --- |
| `ir_wrapping_on/`, `ir_wrapping_off/` | `load_sweep*.json` with every latency and its table (`.md`), and the full split: `report.md` and `report.json`, `run_meta.json`, `server.yaml`, graph counters |
| `ir_wrapping_on/predictions.json.xz` | The full split's beams and scores, for both servers |
| `agreement.jsonl` | Counts for the last table |
| `scripts/` | `step_load.sh` (server, load test, full split), `serve_counters.py` (prints the graph counters when the server stops), `agree.py` (the counts) |
| `environment/` | GPU, packages and `prepare.json` |

Unpack with `xz -dk ir_wrapping_on/predictions.json.xz`; check the files with
`sha256sum -c SHA256SUMS`.

Not run: Industrial, overload, arrivals at a fixed rate, other GPUs, IR wrapping off with the prefix
cache on.
