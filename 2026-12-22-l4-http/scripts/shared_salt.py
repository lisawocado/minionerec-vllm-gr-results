"""run.py on a local engine, but every batch uses its first row's cache salt, as an HTTP run does.

It tests whether shared salts (cached prompt starts) explain why HTTP and local lists differ.
"""
import sys

from benchmarks.minionerec import run

if __name__ == "__main__":  # vLLM's worker processes import this file again; they get nothing extra
    from vllm_gr import GRLLM

    original = GRLLM.beam_search

    def beam_search(self, prompts, *args, **kwargs):
        salt = prompts[0]["cache_salt"]
        return original(self, [{**p, "cache_salt": salt} for p in prompts], *args, **kwargs)

    GRLLM.beam_search = beam_search
    sys.exit(run.main())
