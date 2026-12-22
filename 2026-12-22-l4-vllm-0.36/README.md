# MiniOneRec on vLLM-GR: nightly accuracy test on an L4 with vLLM 0.36.0rc0, December 22, 2026

The nightly accuracy test from the MiniOneRec pull request
(`tests/e2e/test_minionerec_accuracy_gpu.py`, run as the nightly job runs it:
`pytest --run-slow --strict-test-levels -m 'l4 and gpu_test'`) on both full test splits.
Nothing here comes from any other run.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09, CUDA 13.0 (`environment/nvidia_smi.txt`).
- vLLM-GR: the pull request's head `1b706311` (vllm-project/vllm-gr#1266), on main `3896165d`,
  with vLLM 0.36.0rc0, torch 2.14.0+cu130 and Transformers 5.27.1 (`environment/`).
- MiniOneRec at `0cbd94de`; checkpoints `kkknight/MiniOneRec` at revision `365a03fc`, as pinned
  by the recipe.
- Reference: MiniOneRec's `evaluate.py` output of December 17 in this repository's top folder,
  on the same rows (the prompt digests in `gate.json` equal the stored baseline's).

## Result

2 passed in 429.75 s, CUDA graphs with replay observed (609 Office and 567 Industrial FULL
prefill graph dispatches), batch 8, 50 beams, no invalid SIDs, 50 distinct beams on every row.

| Split | HR@10 | NDCG@10 | HR@10 vs `evaluate.py` (points, 95% CI) | NDCG@10 vs `evaluate.py` (points, 95% CI) |
| --- | --- | --- | --- | --- |
| Office_Products (4,866 rows) | 0.1683 | 0.1301 | +0.97 [+0.41, +1.52] | +0.54 [+0.26, +0.84] |
| Industrial_and_Scientific (4,533 rows) | 0.1586 | 0.1166 | +0.04 [-0.46, +0.55] | -0.10 [-0.35, +0.16] |

Both splits meet the bar: no worse than `evaluate.py` at K=10 by more than 0.5 points. Every K
is in `<split>/ci_gate/vs_evaluate_py/report.md`.

## Files

| Path | What it is |
| --- | --- |
| `<split>/ci_gate/gate.json` | The test's checks and metrics, with the stored baseline it compares against |
| `<split>/ci_gate/run_meta.json` | Versions, GPU, engine settings, graph replay counts and timings |
| `<split>/ci_gate/vs_evaluate_py/` | The test's predictions compared with `evaluate.py` (`report.md`, `report.json`) |
| `environment/` | GPU and driver, versions, `pip freeze`, the vLLM-GR and MiniOneRec commits |
| `logs/` | The step logs, including the full test output (`ci_gate.log`) |

This run's `predictions.json` files were not kept.

Check the files with:

```bash
sha256sum -c SHA256SUMS
```
