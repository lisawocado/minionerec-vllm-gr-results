# The vLLM-GR commits that produced these numbers

The GPU runs used build commits of the two vLLM-GR pull requests that are not on any public
branch. Each `.patch` file here is the `git format-patch` output of one such commit on top of
its vLLM-GR `main` base. Applying it rebuilds the exact source tree of the run:

```bash
git clone https://github.com/vllm-project/vllm-gr && cd vllm-gr
git checkout <base>
git am /path/to/<name>.patch
git rev-parse HEAD^{tree}   # prints the tree below
```

| Run | Patch | Commit | Base (`main`) | Tree |
| --- | --- | --- | --- | --- |
| Dec 17, A100, both splits (vLLM 0.34.0) | `minionerec-run-2026-12-17-a100.patch` | `87584080` | `1f9364b5` | `f8486fa962e604cec5e90b2941ac904b8f3f87f3` |
| Dec 17, A100, Qwen2 precision change | `qwen2-precision-run-2026-12-17.patch` | `63a744f2` | `1f9364b5` | `8088b99108c69010f92f26328e33f81b35a0aa5d` |
| Dec 17, L4, nightly accuracy test | `minionerec-run-2026-12-17-l4.patch` | `40d277b0` | `1f9364b5` | `70685d0f4b50d879bdcef27d578ce62fcb44281d` |
| Dec 21, A100 80 GB, recheck (vLLM 0.36.0rc0) | `minionerec-run-2026-12-21-a100.patch` | `58d71621` | `3896165d` | `6adc0149c4434d5e39580e38eb3d732a4fa0f0b3` |
| Dec 21, A100 80 GB, Qwen2 precision change | `qwen2-precision-run-2026-12-21.patch` | `afbb4a99` | `3896165d` | `78861c413dfcacf46addf752559cad304f22d9d6` |

The two Qwen2 patches hold two commits each: the recipe commit, then the Qwen2 change.

The Dec 21 runs are on the same `main` as the posted pull requests. What differs:

- `minionerec-run-2026-12-21-a100-vs-posted-d88e92c2.diff`: from `58d71621` to the MiniOneRec
  pull request's branch at `d88e92c2`. Documentation and code comments only.
- `qwen2-precision-run-2026-12-21-vs-posted-a2187275.diff`: from `afbb4a99` to the Qwen2 pull
  request's branch at `a2187275`, limited to that pull request's files. The posted version
  evaluates the model-type lookup inside the condition instead of before it, and adds one
  comment; it was not rerun on a GPU.

The Dec 17 runs were on vLLM-GR `main` at `1f9364b5` (vLLM 0.34.0), before the pull requests
were rebased onto vLLM 0.36.0rc0.
