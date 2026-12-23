#!/usr/bin/env bash
# One store: two servers on one GPU, the recipe's answers, the demo's answers, the recording, the page in a browser.
# step_store.sh OUT WORK MINIONEREC REF   from the vLLM-GR checkout, its environment first on PATH. Not part of any PR.
set -euo pipefail
pkg="$(cd "$(dirname "$0")" && pwd)"; out="$1" work="$2" mor="$3" ref="$4"; mkdir -p "$out"
source "$pkg/serve_lib.sh"
python "$pkg/subset.py" "$work" "$out/work200" "$ref"
port=50051
for mode in table none; do
  python -m benchmarks.minionerec.run --work "$out/work200" --out-dir "$out/$mode" --batch-size 1 --constraint-mode $mode --gpu-memory-utilization 0.4 --write-server-config
  start $port "$out/$mode/server.yaml" "$out/$mode/server.log"
  port=$((port + 1))
done
nvidia-smi --query-gpu=memory.used --format=csv 2> /dev/null || true
python -m benchmarks.minionerec.run --work "$out/work200" --out-dir "$out/table" --batch-size 1 --url grpc://127.0.0.1:50051
python -m benchmarks.minionerec.run --work "$out/work200" --out-dir "$out/none" --batch-size 1 --url grpc://127.0.0.1:50052 --constraint-mode none
opts=(--work "$work" --minionerec-dir "$mor" --url grpc://127.0.0.1:50051 --unconstrained-url grpc://127.0.0.1:50052)
setsid python -m examples.online_serving.demo.server "${opts[@]}" --port 8800 > "$out/page.log" 2>&1 & PIDS+=($!)
for _ in $(seq 60); do python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8800/api/store')" 2> /dev/null && break; sleep 1; done
rc=0
python "$pkg/check_answers.py" http://127.0.0.1:8800 "$out" "$out/work200" "$ref" || rc=1
python -m examples.online_serving.demo.record "${opts[@]}" --out "$out/recorded" --gpu "${GPU_TEXT:-one NVIDIA L4}" --picks "${PRD2_PICKS:-3}" || rc=1
if python -c "import playwright" 2> /dev/null; then python "$pkg/page_gpu.py" http://127.0.0.1:8800 "$out" || rc=1; else echo "no browser: page part skipped"; fi
stop_all; trap - EXIT
find "$out/work200" -type l -exec unlink {} \;
exit $rc
