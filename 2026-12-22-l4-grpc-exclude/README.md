# MiniOneRec with `excluded_sids` over gRPC on an L4, December 22, 2026

The run of [`2026-12-22-l4-exclude-seen/`](../2026-12-22-l4-exclude-seen/README.md) again, with each
row's history sent as `excluded_sids` (vllm-project/vllm-gr#1208) through the gRPC service instead of
the offline engine. Both full test splits, plus refused and longest lists on the running server.

## Setup

- Hardware: one NVIDIA L4, driver 615.71.09 (`environment/env.json`). Packages are in
  `environment/pip_freeze.txt`: vLLM 0.36.0rc0, torch 2.14.0+cu130, Transformers 5.27.1.
- Code: the tree of the run above plus `grpc.diff`, which adds the gRPC field to vLLM-GR and
  `--exclude-seen` with `grpc://` to the recipe. `run_meta_*.json` name the local build commit,
  `7e373f35`. Its `vllm_gr/` is vllm-project/vllm-gr#1211 at `c3c95eee` plus the gRPC field. To
  rebuild it, follow the commands in that run's README, then:

  ```bash
  git apply --index /path/to/grpc.diff
  git write-tree   # 41d10cad6bf1b7c2684493e8ed7dfdf55adf2366
  ```

- Server: one per split. `scripts/step_server.sh` starts it with the recipe's settings,
  `gr.enable_sid_exclusions: true`, and two overrides: beam batch sizes 1, 2 and 8 (Industrial also 5)
  and no prefix cache. `run_meta_*.json` show the settings before these overrides.
- Requests: 8 rows per `GenerateBatch`, beam width 50, 3 tokens, the Constraint Table.
- CUDA graphs on. The prefill graph was replayed for every request (`server_graph_counters.json`).
  There is no counter for the Beam steps: `full_dispatches` is always 0.

## Result

| | Office | Industrial |
| --- | --- | --- |
| Rows | 4,866 | 4,533 |
| Seen SIDs returned without lists | 12,474 on 4,710 rows | 11,229 on 4,395 rows |
| Seen SIDs returned with lists | 0 | 0 |
| Rows with 50 distinct catalog SIDs, with lists | 4,866 | 4,533 |
| Rows with the beams, order and scores of the offline run, with lists | 4,866 | 4,533 |
| The same without lists | 4,866 | 4,533 |
| Beam loop with / without lists, one run each | 68.2 s / 67.6 s | 63.3 s / 62.4 s |

Both `predictions.json` files of each split are byte-identical to files published here before, so they
are not repeated:

| Run | Same as | SHA-256 after `xz -d` |
| --- | --- | --- |
| Office, with lists | `2026-12-22-l4-exclude-seen/Office_Products/exclude/` | `eec1bc4e87baa7dace624ea4fd537b00d7fa0aa6a699a707ff91bebd49850d72` |
| Office, without | `2026-12-22-l4-unconstrained/Office_Products/gr_table/` | `7b3ea89c242d383c503dc83acfa19e8c076c4cb820cae8bf6bce417736bda0e1` |
| Industrial, with lists | `2026-12-22-l4-exclude-seen/Industrial_and_Scientific/exclude/` | `89a53b278a68c54b3f72993dff0204a5f349b428ea2c2bcfe7454a2a3f5c442a` |
| Industrial, without | `2026-12-22-l4-unconstrained/Industrial_and_Scientific/gr_table/` | `d164879c69b7c686fce9c5de53192a468cbefe4ae56d7a37f281378dc5ae9ab0` |

On each running server (`edge_cases.json`, from `scripts/edge_cases.py`):

- **Mixed batches.** 64 rows, every second one with a list: rows with a list match the run with lists,
  the others the run without.
- **Longest list.** 4,096 entries, the row's history among SIDs the catalog does not have: the same
  result as the history alone.
- **Refused.** 16 bytes, a negative token, a token outside the vocabulary, 4,097 entries, and a list
  that leaves nothing for its prompt: each returns `INVALID_ARGUMENT` naming the prompt, and the next
  batch returns the usual results.
- **One row alone, through `Generate`.** 50 beams, no seen SID, and the first beam of the batch of 8.
  The other top-10 beams come in another order or differ (`same_top10_as_in_the_full_run` is false).
  That happens without lists too: in [`2026-12-22-l4-http/`](../2026-12-22-l4-http/README.md), rows
  sent alone (`first512/local_batch1`) and the batches of 8 above have the same top 10 in the same
  order on 174 of 512 rows.

## Files

| Path | What it is |
| --- | --- |
| `<split>/run_meta_exclude.json`, `run_meta_plain.json` | Settings and timing of the runs with and without lists |
| `<split>/edge_cases.json` | The checks listed above |
| `<split>/server_graph_counters.json` | The server's graph counters when it stopped |
| `checks.jsonl` | With lists against without: counts from `check_exclusion.py` of the run above |
| `agreement.jsonl` | gRPC against the offline runs: `agree.py` of [`2026-12-22-l4-grpc-load/`](../2026-12-22-l4-grpc-load/README.md) |
| `grpc.diff` | The code added to the run above |
| `scripts/` | The server step and the edge cases |
| `environment/` | GPU, packages, and `prepare.json` per split |

Check the files with `sha256sum -c SHA256SUMS`.

Not run: several callers at once, the prefix cache on, histories longer than 10 SIDs other than the
4,096-entry list, other GPUs, NPU.
