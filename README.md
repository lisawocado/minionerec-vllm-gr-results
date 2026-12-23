# MiniOneRec on vLLM-GR: accuracy run of December 17, 2026

These are the result files of one run of the MiniOneRec recipe for
[vLLM-GR](https://github.com/vllm-project/vllm-gr) (`benchmarks/minionerec/`) on the full Amazon
Reviews 2018 test splits, plus the nightly accuracy test on an L4 the same day. They back the
numbers in the MiniOneRec benchmark pull request and RFC for vLLM-GR. The files in this top folder
come from that run alone.

A later recheck on vLLM 0.36.0rc0 (December 21, 2026), after vLLM-GR main moved to that version,
is in [`2026-12-21-vllm-0.36/`](2026-12-21-vllm-0.36/README.md). It compares against the
`evaluate.py` output in this top folder.

The nightly accuracy test on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026) is in
[`2026-12-22-l4-vllm-0.36/`](2026-12-22-l4-vllm-0.36/README.md).

An unconstrained Beam baseline on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026), vLLM-GR
against vLLM's own beam search with per-row predictions, plus a rerun of the recipe with the
Constraint Table, is in [`2026-12-22-l4-unconstrained/`](2026-12-22-l4-unconstrained/README.md).

The recipe over HTTP on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026), with per-row
predictions, is in [`2026-12-22-l4-http/`](2026-12-22-l4-http/README.md).

The recipe over gRPC on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026), with per-row
predictions and scores, is in [`2026-12-22-l4-grpc/`](2026-12-22-l4-grpc/README.md).

The recipe with the items each user has already seen excluded, on an NVIDIA L4 with vLLM 0.36.0rc0
(December 22, 2026), is in [`2026-12-22-l4-exclude-seen/`](2026-12-22-l4-exclude-seen/README.md).

Speed over gRPC with 1 to 16 callers on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026), and
the same with IR wrapping off, is in [`2026-12-22-l4-grpc-load/`](2026-12-22-l4-grpc-load/README.md).

The run with seen items excluded, over gRPC and with refused and longest lists on a running server
(December 22, 2026), is in [`2026-12-22-l4-grpc-exclude/`](2026-12-22-l4-grpc-exclude/README.md).

Checks of the recommendation demo on an NVIDIA L4 with vLLM 0.36.0rc0 (December 22, 2026), its
answers against the recipe's and its speed, are in [`2026-12-22-l4-demo/`](2026-12-22-l4-demo/README.md).

Checks of the demo's second model, Eugene Yan's Semantic ID Qwen3 8B for video games, on an NVIDIA L4
with vLLM 0.36.0rc0 (December 22, 2026), its answers against Transformers and its speed, are in
[`2026-12-22-l4-games/`](2026-12-22-l4-games/README.md).

## Setup

- Hardware: one NVIDIA A100-SXM4-40GB on Google Colab, driver 580.82.07, CUDA 13.0
  (`environment/nvidia_smi.txt`).
- vLLM-GR: commit `87584080`, a build of the pull request, vLLM 0.34.0, torch 2.14.0+cu130,
  Transformers 5.22.2 (`environment/pip_freeze_venv_gr.txt`). On December 17 the pull request's
  head differed from this commit only in documentation and one code comment; it has since been
  rebased onto vLLM 0.36.0rc0. [`run-commits/`](run-commits/README.md) holds every run commit as a
  patch.
- Reference: MiniOneRec's own `evaluate.py`, unmodified, at `AkaliKong/MiniOneRec@0cbd94de`, in
  its own environment (`environment/pip_freeze_venv_ref.txt`), with batch size 8, 50 beams and
  length penalty 0.0.
- Checkpoints: `kkknight/MiniOneRec` at revision `365a03fc`; the SHA-256 of each
  `model.safetensors` is in `<split>/prepare.json`.
- Both sides receive the same prompt token IDs on every row (prompt digest in `prepare.json`).

## Files, per split (`Office_Products`, `Industrial_and_Scientific`)

| Path | What it is |
| --- | --- |
| `prepare.json` | Pins, catalog counts, token window, input and weight digests |
| `reference/reference.json` | `evaluate.py` output, 50 SIDs per row |
| `full/` | vLLM-GR with CUDA graphs (replay observed): `predictions.json`, `report.md` and `report.json` (every K, paired 95% intervals, verdict), `run_meta.json` (engine settings, versions, replay counters) |
| `eager/` | The same inputs with `--enforce-eager` |
| `qwen2/` | The same as `full/`, with the separate Qwen2 table-precision change for vLLM-GR applied (commit `63a744f2`: `87584080` plus that change's `vllm_gr/` diff, unchanged) |
| `timing.json` | Wall time of each whole command, model load included |
| `ci_gate/` | The nightly accuracy test's result on this GPU (`gate.json`); its predictions are byte-identical to `full/predictions.json` and are not repeated |
| `ci_gate_l4/` | The same test on one NVIDIA L4 (Colab, driver 580.82.07), commit `40d277b0` (same code as `87584080`; only the model page differs), run the same day |

`analysis.json` compares the runs: eager vs graphs, and the Qwen2 change vs both.

## Get and verify the files

The large files (`predictions.json` and `reference.json`) are only in
`minionerec-vllm-gr-results-2026-12-17.zip`, which holds every file; the rest of this repository is
the same files unpacked. Download the zip, then:

```bash
unzip minionerec-vllm-gr-results-2026-12-17.zip
cd minionerec-vllm-gr-results-2026-12-17
sha256sum -c SHA256SUMS
```

The top-level `SHA256SUMS` covers this repository's unpacked copies too; files that are only in
the zip show as missing there. `run-commits/SHA256SUMS` covers the patches.

## Result in brief

vLLM-GR minus `evaluate.py`, in percentage points, with paired bootstrap 95% intervals
(10,000 resamples):

| Split | Rows | HR@10 | NDCG@10 |
| --- | --- | --- | --- |
| Office | 4,866 | +0.92 [+0.37, +1.48] | +0.54 [+0.25, +0.83] |
| Industrial | 4,533 | +0.09 [-0.40, +0.57] | -0.09 [-0.34, +0.16] |

The verdict "no worse than `evaluate.py` at K=10 by more than 0.5 points" holds on both
splits. Every K is in each `full/report.md`.
