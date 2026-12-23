# The demo's second model on an L4, December 22, 2026

Checks that the demo page of vllm-project/vllm-gr (`examples/online_serving/demo/`, branch
[`semantic-id-games-demo`](https://github.com/lisawocado/vllm-gr/tree/semantic-id-games-demo)) works with a second
model: Eugene Yan's [Semantic ID Qwen3 8B](https://huggingface.co/eugeneyan/semantic-id-qwen3-8b-video-games) for
video games. 400 shoppers of the public test file, each sent as one request, on one GPU.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09 (`environment/env.json`). Server, page and browser ran on the same
  machine. Packages are in `environment/pip_freeze.txt`: vLLM 0.36.0rc0.
- Code: vllm-project/vllm-gr#1289 as a local commit, `02dc810`. Its pushed commit, `8e62ff5e`, differs from the code
  that ran only in page files and a page test.
- Data, at the revisions in `scripts/get_model.py`: the model and its item table (Apache-2.0), and Amazon Reviews 2023
  (Hou et al., 2024) for the purchase histories.
- Server: `scripts/step_games.sh` starts one, with the Constraint Table and no prefix cache. `server.yaml` shows the
  settings before `--no-enable-prefix-caching`.
- `WORK` in `server.yaml` stands for the folder with the model and the table. Machine paths and the GPU's ID were
  taken out of `server.yaml`, `pip_freeze.txt` and `env.json`. Nothing else in the result files was changed.
- Beam width 50, 3 tokens. The model's codes have four tokens and a Constraint Table holds three, so the search stops
  after the third.
- Reference: the same prompts in Transformers on a Kaggle T4 in float16. vLLM-GR ran in bfloat16, so identical lists
  were not expected.

## Results

| | |
| --- | --- |
| Same prompt tokens as in Transformers | 400 of 400 |
| Answers that are not a product | 0 |
| Top 10 shared with Transformers, average | 9.4 of 10 |
| Same first product | 366 of 400 |
| Next purchase in the top 10, vLLM-GR / Transformers | 21 / 21 |
| Page's own server, median / p95 per request | 204.3 / 241.1 ms |
| Click in the browser to the new list, median / slowest | 215.2 / 226.8 ms (46 clicks) |
| GPU memory in use | 19,328 MiB |

## Files

| Path | What it is |
| --- | --- |
| `games/` | `check.json` (answers), `page.json` (browser), `memory.txt`, `server.yaml` |
| `games/answers.json.xz` | the 50 codes of vLLM-GR for each of the 400 shoppers, best first |
| `games/transformers.json.xz` | the 400 histories as product IDs, the prompts, and the codes from Transformers |
| `scripts/` | What ran on the GPU machine |
| `environment/` | GPU and packages |

Unpack with `xz -dk games/answers.json.xz`; check the files with `sha256sum -c SHA256SUMS`.

Not run: other GPUs, Ascend NPU, several users at once, the model without the Constraint Table.
