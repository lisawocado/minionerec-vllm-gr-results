#!/usr/bin/env bash
# The video game model on one vLLM-GR server: the demo's answers against Transformers, the recording, the page in a browser.
# step_games.sh OUT WORK REF   from the vLLM-GR checkout, its environment first on PATH. Not part of any PR.
set -euo pipefail
pkg="$(cd "$(dirname "$0")" && pwd)"; out="$1" work="$2" ref="$3"; mkdir -p "$out"
source "$pkg/serve_lib.sh"
cp "$work/server.yaml" "$out/"
start 50051 "$work/server.yaml" "$out/server.log"
nvidia-smi --query-gpu=memory.used --format=csv 2> /dev/null | tee "$out/memory.txt" || true
opts=(--model semantic_id_games --work "$work" --url grpc://127.0.0.1:50051)
rc=0
python -m examples.online_serving.demo.record "${opts[@]}" --out "$out/recorded" --gpu "${GPU_TEXT:-one NVIDIA L4}" --picks "${PRD2_PICKS:-3}" || rc=1
echo "PRD2 recording done $(date -u +%T)"
PYTHONPATH="$PWD" python "$pkg/check_games.py" "$out" "$work" "$ref" grpc://127.0.0.1:50051 || rc=1
setsid python -m examples.online_serving.demo.server "${opts[@]}" --port 8800 > "$out/page.log" 2>&1 & PIDS+=($!)
for _ in $(seq 60); do python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8800/api/store')" 2> /dev/null && break; sleep 1; done
if python -c "import playwright" 2> /dev/null; then python "$pkg/page_gpu.py" http://127.0.0.1:8800 "$out" || rc=1; else echo "no browser: page part skipped"; fi
nvidia-smi --query-gpu=memory.used --format=csv 2> /dev/null | tee -a "$out/memory.txt" || true
stop_all; trap - EXIT
exit $rc
