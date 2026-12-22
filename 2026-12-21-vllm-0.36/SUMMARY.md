# MiniOneRec recheck on vLLM-GR main (vLLM 0.36.0rc0)

GPU: NVIDIA A100-SXM4-80GB (driver 580.82.07). Versions: /content/prd2-rc/vllm-gr/vllm_gr/__init__.py 0.36.0rc0 2.14.0+cu130 5.27.1.
Unit tests rc 0; Qwen2 precision tests rc 1; CI gate pytest rc 0.
use_cache null on vLLM 0.36: {'config_use_cache': None, 'loads': False, 'error': "StrictDataclassFieldValidationError: Validation error for field 'use_cache':\n    TypeError: Field 'use_cache' expected bool, got NoneType (value: None)"}.
Step seconds: {'env_gate': 0.5, 'install_vllm_gr': 65.1, 'unit_tests': 54.6, 'inputs': 48.2, 'prepare_Office_Products': 18.5, 'prepare_Industrial_and_Scientific': 18.1, 'office_full': 225.9, 'office_eager': 214.6, 'office_qwen2': 198.9, 'ci_gate': 411.5}

evaluate.py is the Dec 17 run (vLLM-independent, same rows).

## Office_Products

Input identity: {'rows': 4866, 'rows_expected': 4866, 'prompts_digest_matches_baseline': True, 'weights_digest_matches_pin': True}. prepare.py took 18.5 s.

| run | graph mode | HR@10 | NDCG@10 | HR@10 vs evaluate.py | NDCG@10 vs evaluate.py | no worse at K=10 | invalid | min beams | ms/row | engine start s | whole run.py s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gate | graphs, replay observed | 16.73 | 13.00 | +0.86 [+0.31, +1.42] | +0.53 [+0.24, +0.82] | True | 0 | 50 | 7.63 | 89.87 | None |
| full | graphs, replay observed | 16.73 | 13.00 | +0.86 [+0.31, +1.42] | +0.53 [+0.24, +0.82] | True | 0 | 50 | 7.68 | 146.24 | 220.5 |
| eager | eager | 16.75 | 13.01 | +0.88 [+0.31, +1.44] | +0.54 [+0.25, +0.84] | True | 0 | 50 | 22.83 | 60.31 | 209.3 |
| qwen2 | graphs, replay observed | 16.83 | 13.03 | +0.97 [+0.41, +1.52] | +0.56 [+0.27, +0.86] | True | 0 | 50 | 7.49 | 120.46 | 193.3 |

gate vs evaluate.py, every K: HR@1 +0.37 [+0.04, +0.70], HR@3 +0.29 [-0.14, +0.72], HR@5 +0.25 [-0.25, +0.72], HR@10 +0.86 [+0.31, +1.42], HR@20 +1.03 [+0.39, +1.69], HR@50 +1.05 [+0.41, +1.69], NDCG@1 +0.37 [+0.06, +0.70], NDCG@3 +0.36 [+0.06, +0.65], NDCG@5 +0.33 [+0.04, +0.64], NDCG@10 +0.53 [+0.24, +0.82], NDCG@20 +0.56 [+0.29, +0.85], NDCG@50 +0.57 [+0.31, +0.82]

full vs evaluate.py, every K: HR@1 +0.37 [+0.04, +0.70], HR@3 +0.29 [-0.14, +0.72], HR@5 +0.25 [-0.25, +0.72], HR@10 +0.86 [+0.31, +1.42], HR@20 +1.03 [+0.39, +1.69], HR@50 +1.05 [+0.41, +1.69], NDCG@1 +0.37 [+0.06, +0.70], NDCG@3 +0.36 [+0.06, +0.65], NDCG@5 +0.33 [+0.04, +0.64], NDCG@10 +0.53 [+0.24, +0.82], NDCG@20 +0.56 [+0.29, +0.85], NDCG@50 +0.57 [+0.31, +0.82]

eager vs evaluate.py, every K: HR@1 +0.39 [+0.06, +0.72], HR@3 +0.33 [-0.10, +0.74], HR@5 +0.29 [-0.21, +0.76], HR@10 +0.88 [+0.31, +1.44], HR@20 +1.03 [+0.37, +1.69], HR@50 +1.03 [+0.37, +1.69], NDCG@1 +0.39 [+0.06, +0.74], NDCG@3 +0.38 [+0.09, +0.68], NDCG@5 +0.36 [+0.06, +0.67], NDCG@10 +0.54 [+0.25, +0.84], NDCG@20 +0.58 [+0.30, +0.87], NDCG@50 +0.58 [+0.32, +0.83]

qwen2 vs evaluate.py, every K: HR@1 +0.39 [+0.06, +0.72], HR@3 +0.29 [-0.14, +0.72], HR@5 +0.29 [-0.21, +0.76], HR@10 +0.97 [+0.41, +1.52], HR@20 +1.01 [+0.37, +1.66], HR@50 +1.09 [+0.43, +1.75], NDCG@1 +0.39 [+0.06, +0.72], NDCG@3 +0.36 [+0.06, +0.66], NDCG@5 +0.35 [+0.05, +0.66], NDCG@10 +0.56 [+0.27, +0.86], NDCG@20 +0.56 [+0.28, +0.85], NDCG@50 +0.58 [+0.32, +0.84]

| pair | top-10 sets differ | top-10 lists differ | 50-lists differ | mean abs score gap (shared beams) | HR@10 diff | NDCG@10 diff |
| --- | --- | --- | --- | --- | --- | --- |
| full_vs_eager | 1132/4866 | 3387/4866 | 4866/4866 | 0.0372 | -0.02 [-0.12, +0.08] | -0.02 [-0.06, +0.03] |
| qwen2_vs_eager | 959/4866 | 3142/4866 | 4866/4866 | 0.0319 | +0.08 [-0.04, +0.21] | +0.02 [-0.03, +0.06] |
| qwen2_vs_full | 1060/4866 | 3295/4866 | 4866/4866 | 0.0341 | +0.10 [-0.02, +0.23] | +0.03 [-0.01, +0.08] |
| full_vs_dec17_full | 961/4866 | 3126/4866 | 4866/4866 | 0.0316 | -0.06 [-0.18, +0.06] | -0.01 [-0.05, +0.03] |
| gate_vs_full | 0/4866 | 0/4866 | 0/4866 | 0.0000 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |

Replay deltas: gate: {'prefill_graph_full_dispatches': 609}; full: {'prefill_graph_full_dispatches': 609}; eager: {}; qwen2: {'prefill_graph_full_dispatches': 609}

CI gate: {'failures': [], 'graph_mode': 'graphs, replay observed', 'rows': 4866, 'invalid_sids': 0, 'min_unique_beams': 50, 'HR@10': 0.16728318947801069, 'NDCG@10': 0.12996242253800555}

## Industrial_and_Scientific

Input identity: {'rows': 4533, 'rows_expected': 4533, 'prompts_digest_matches_baseline': True, 'weights_digest_matches_pin': True}. prepare.py took 18.1 s.

| run | graph mode | HR@10 | NDCG@10 | HR@10 vs evaluate.py | NDCG@10 vs evaluate.py | no worse at K=10 | invalid | min beams | ms/row | engine start s | whole run.py s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gate | graphs, replay observed | 15.93 | 11.67 | +0.11 [-0.38, +0.62] | -0.08 [-0.33, +0.16] | True | 0 | 50 | 7.45 | 120.55 | None |

gate vs evaluate.py, every K: HR@1 -0.20 [-0.49, +0.09], HR@3 -0.18 [-0.55, +0.22], HR@5 -0.33 [-0.77, +0.13], HR@10 +0.11 [-0.38, +0.62], HR@20 -0.49 [-1.06, +0.09], HR@50 -0.13 [-0.75, +0.46], NDCG@1 -0.20 [-0.49, +0.09], NDCG@3 -0.19 [-0.46, +0.08], NDCG@5 -0.24 [-0.50, +0.02], NDCG@10 -0.08 [-0.33, +0.16], NDCG@20 -0.23 [-0.48, +0.01], NDCG@50 -0.16 [-0.38, +0.07]

| pair | top-10 sets differ | top-10 lists differ | 50-lists differ | mean abs score gap (shared beams) | HR@10 diff | NDCG@10 diff |
| --- | --- | --- | --- | --- | --- | --- |
| gate_vs_dec17_full | 816/4533 | 2719/4533 | 4533/4533 | 0.0317 | +0.02 [-0.09, +0.13] | +0.00 [-0.04, +0.04] |

Replay deltas: gate: {'prefill_graph_full_dispatches': 567}

CI gate: {'failures': [], 'graph_mode': 'graphs, replay observed', 'rows': 4533, 'invalid_sids': 0, 'min_unique_beams': 50, 'HR@10': 0.15927641738363116, 'NDCG@10': 0.11672866595973926}

Precision settings seen in step logs: {'office_full': {'emulate_precision_casts_true': 0}, 'office_eager': {'emulate_precision_casts_true': 0}, 'office_qwen2': {'emulate_precision_casts_true': 1}, 'ci_gate': {'emulate_precision_casts_true': 0}}

