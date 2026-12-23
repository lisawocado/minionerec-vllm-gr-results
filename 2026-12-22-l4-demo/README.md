# The recommendation demo on an L4, December 22, 2026

Checks that the demo page of vllm-project/vllm-gr (`examples/online_serving/demo/`, branch
[`minionerec-demo`](https://github.com/lisawocado/vllm-gr/tree/minionerec-demo)) shows the same answers as the
MiniOneRec recipe, and how fast it is. 200 test rows of each category, picked at random (seed 0), on one GPU.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, one session (`environment/env.json`). Servers, page and
  browser ran on the same machine. Packages are in `environment/pip_freeze.txt`: vLLM 0.36.0rc0,
  torch 2.14.0+cu130, Transformers 5.27.1.
- Code: vllm-project/vllm-gr#1278 at `3c7939d8` with the demo added. `run_meta.json` names the local build
  commit, `6d12d5d9`.
- Changes since the run, in vllm-project/vllm-gr#1286: `45f2c999` differs from the code that ran only in the demo's
  README, two messages, the short product names on the page and one test. `7fa5db6f` then reorganized the server and
  the page. With it, the 800 saved answers of this run give the same lists, and the 800 requests are the same byte
  for byte (checked on a CPU). The commit after it only changes the page. Neither was run on a GPU again.
- Servers: `scripts/step_store.sh` starts two, with and without the Constraint Table, each with 40% of the GPU's
  memory and no prefix cache. `server.yaml` shows the settings before `--no-enable-prefix-caching`.
- One row per request. Beam settings are the recipe's: beam width 50, 3 tokens.

## Results

| | Office | Industrial |
| --- | --- | --- |
| Page's 50 answers equal `run.py --url`, same order, with the Constraint Table | 200 of 200 | 200 of 200 |
| The same without it | 200 of 200 | 200 of 200 |
| Top-10 entries that are not products, with / without the Constraint Table | 0% / 78% | 0% / 75% |
| Page's web endpoint, median / p95, with the Constraint Table | 46.7 / 48.0 ms | 46.7 / 48.5 ms |
| Click in the browser to the new list, median / slowest | 65 / 71 ms (54 clicks) | 65 / 66 ms (40 clicks) |
| Swapping two neighbouring purchases changes the top 10 | 186 of 186 rows | 182 of 184 rows |

**Memory.** One Office server with `--gpu-memory-utilization 0.33` used at most 7,054 MiB (sampled about every 0.2 s)
and gave the same 50 answers in the same order on all 200 rows. This is an L4 with a limit, not a real 8 GB card.

**Against the full runs of the recipe.** [`2026-12-22-l4-unconstrained/`](../2026-12-22-l4-unconstrained/README.md)
sent 8 rows per request, this run sent 1. On the same rows, with the Constraint Table:

| | Office | Industrial |
| --- | --- | --- |
| Same first answer | 195 of 200 | 196 of 200 |
| Same ten answers, any order | 151 of 200 | 162 of 200 |
| Same ten answers, same order | 72 of 200 | 75 of 200 |
| Next purchase in the top 10, here / there | 26 / 26 | 37 / 37 |

## Files

| Path | What it is |
| --- | --- |
| `office/`, `industrial/` | `check.json` (answers), `page.json` (browser), and for each server `predictions.json.xz` from `run.py --url`, `run_meta.json`, `server.yaml` |
| `memory_cap/` | The run with limited memory; `memory_mib.txt` has the samples |
| `scripts/` | What ran on the GPU machine |
| `environment/` | GPU, packages and `prepare.json` |

Unpack with `xz -dk office/table/predictions.json.xz`; check the files with `sha256sum -c SHA256SUMS`.

Not run: full splits through the page, several users at once, other GPUs.
