"""vLLM-GR Beam without the constraint table: benchmarks.minionerec.run with gr.constraint_mode=none.

Not part of any PR. Every other engine and Beam setting, the batching, the warmup, the record
format and run_meta.json are run.py's own; only gr_config() changes (no table). Run with the
vLLM-GR checkout on PYTHONPATH:

  PYTHONPATH=vllm-gr python gr_none.py --work W --out-dir O [--limit N]
"""
import sys

import benchmarks.minionerec.run as run

_table_config = run.gr_config


def gr_config_none(table, digests, batch_sizes, *, enforce_eager):
    gr = _table_config(table, digests, batch_sizes, enforce_eager=enforce_eager)
    gr["constraint_mode"] = "none"
    del gr["constraint_table"]
    return gr


run.gr_config = gr_config_none
raise SystemExit(run.main(sys.argv[1:]))
