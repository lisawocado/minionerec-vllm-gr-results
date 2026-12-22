# MiniOneRec on vLLM-GR: recheck of December 21, 2026 on vLLM 0.36.0rc0

vLLM-GR main moved from vLLM 0.34.0 to 0.36.0rc0 (vllm-project/vllm-gr#1220) after the December 17
run in the top folder of this repository. This folder holds a shorter recheck of the MiniOneRec
recipe on the new main. Nothing here comes from any other run.

## Setup

- Hardware: one NVIDIA A100-SXM4-80GB on Google Colab, driver 580.82.07, CUDA 13.0
  (`environment/nvidia_smi.txt`). The December 17 run used the 40 GB A100.
- vLLM-GR: main at `3896165d` with the MiniOneRec pull request on top, vLLM 0.36.0rc0,
  torch 2.14.0+cu130, Transformers 5.27.1 (`environment/`). The commit that ran has the same code
  as the pull request's head `968cbc06`; only documentation and a script comment differ.
- Reference: MiniOneRec's `evaluate.py` does not use vLLM, so it was not run again. Every
  comparison here is against its December 17 output in this repository's top folder
  (`<split>/reference/reference.json`), on the same rows. The prompt digests and checkpoint
  SHA-256 values in `<split>/prepare.json` equal the December 17 ones.

## Files

| Path | What it is |
| --- | --- |
| `Office_Products/full/` | vLLM-GR with CUDA graphs (replay observed), run by the recipe: `predictions.json`, `report.md` and `report.json` (every K, paired 95% intervals, verdict), `run_meta.json`, `timing.json` |
| `Office_Products/eager/` | The same inputs with `--enforce-eager` |
| `Office_Products/qwen2/` | The same as `full/`, with the separate Qwen2 table-precision change applied (see below) |
| `<split>/ci_gate/` | The nightly accuracy test (`-m 'l4 and gpu_test'`) on this GPU: `gate.json`, `run_meta.json`, and `vs_evaluate_py/` (its predictions compared with `evaluate.py`). Industrial's predictions are here; Office's are byte-identical to `full/predictions.json` and are not repeated |
| `<split>/prepare.json` | Pins, catalog counts, input and weight digests |
| `analysis.json`, `SUMMARY.md` | All runs compared: with `evaluate.py`, eager vs graphs, the Qwen2 change, and this run vs December 17 |
| `checks/unit_tests.log` | CPU tests on the GPU host: the recipe's selection (279 passed, 1 skipped) and the Qwen2 change's first version (13 failed, see below) |
| `checks/qwen2_unit_tests_corrected.log` | The corrected Qwen2 change: 58 passed on main, 62 passed with the change (the download path of the patch is shortened) |
| `checks/use_cache_check.json` | vLLM 0.36.0rc0 still refuses the checkpoints' `"use_cache": null` |

About the Qwen2 run: the GPU run used the first version of that change. Its unit tests failed
because it looked up the model type before checking whether the settings apply, which breaks test
stubs without a model config. The corrected version (branch `qwen2-table-precision`, commit
`226b1cae`) only moves that lookup back inside the condition, so it behaves the same with a real
model config. Its unit tests are in `checks/qwen2_unit_tests_corrected.log`.

The large `predictions.json` files are only in `minionerec-vllm-gr-results-2026-12-21.zip`. To
check the files:

```bash
unzip minionerec-vllm-gr-results-2026-12-21.zip
cd minionerec-vllm-gr-results-2026-12-21
sha256sum -c SHA256SUMS
```

## Result in brief

vLLM-GR minus `evaluate.py`, in percentage points, with paired bootstrap 95% intervals
(10,000 resamples). Office is the recipe run; Industrial is the nightly test's run, which writes
the same predictions as the recipe (on Office the two are byte-identical).

| Split | Rows | HR@10 | NDCG@10 | December 17, vLLM 0.34.0 |
| --- | --- | --- | --- | --- |
| Office | 4,866 | +0.86 [+0.31, +1.42] | +0.53 [+0.24, +0.82] | +0.92 / +0.54 |
| Industrial | 4,533 | +0.11 [-0.38, +0.62] | -0.08 [-0.33, +0.16] | +0.09 / -0.09 |

The verdict "no worse than `evaluate.py` at K=10 by more than 0.5 points" holds on both splits.
Every Industrial interval includes zero; the lowest is HR@20, -0.49 [-1.06, +0.09]. Compared with
December 17, the top-10 sets differ on 961 Office and 816 Industrial rows, and HR@10 moves by
-0.06 [-0.18, +0.06] and +0.02 [-0.09, +0.13] points.

Eager vs CUDA graphs on Office: top-10 sets differ on 1,132 of 4,866 rows, HR@10
-0.02 [-0.12, +0.08] points. With the Qwen2 change: 959 rows.

Not run in this recheck: `evaluate.py` (reused, see above), Industrial eager and Qwen2 runs, the
nightly test on an L4.
