"""run.py on a local engine without cache salts, as over gRPC, whose requests cannot carry one. Not part of any PR."""
import sys

from benchmarks.minionerec import run

if __name__ == "__main__":  # vLLM's worker processes import this file again; they get nothing extra
    from vllm_gr import GRLLM

    original = GRLLM.beam_search

    def beam_search(self, prompts, *args, **kwargs):
        prompts = [{k: v for k, v in p.items() if k != "cache_salt"} for p in prompts]
        return original(self, prompts, *args, **kwargs)

    GRLLM.beam_search = beam_search
    sys.exit(run.main())
