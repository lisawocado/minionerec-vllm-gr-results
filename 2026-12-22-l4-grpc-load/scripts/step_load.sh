#!/usr/bin/env bash
# One server, SWEEPS load tests, then the full split once. SERVE="..." step_load.sh OUT WORK SWEEPS [server flags]
# Run from the vLLM-GR checkout with the vLLM-GR environment first on PATH. SERVE defaults to the README's `vllm`.
set -euo pipefail
out="$1" work="$2" sweeps="$3"; shift 3
addr=127.0.0.1:50051
python -m benchmarks.minionerec.run --work "$work" --out-dir "$out" --write-server-config
setsid ${SERVE:-vllm} serve --gr --grpc --host 127.0.0.1 --port 50051 --config "$out/server.yaml" \
  --gr.beam_batch_sizes '[1, 2, 4, 8]' --no-enable-prefix-caching "$@" > "$out/server.log" 2>&1 &
pid=$!
stop() {  # ask first, then force, so that the next step finds a free GPU
  kill "$pid" 2>/dev/null || true
  for _ in $(seq 90); do kill -0 "$pid" 2>/dev/null || break; sleep 1; done
  kill -9 -- "-$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
}
trap stop EXIT
ready=
for _ in $(seq 120); do
  python -c "import grpc; grpc.channel_ready_future(grpc.insecure_channel('$addr')).result(timeout=5)" 2> /dev/null && { ready=1; break; }
  kill -0 "$pid" || { tail -50 "$out/server.log"; exit 1; }
done
[ -n "$ready" ] || { echo "server not ready"; tail -50 "$out/server.log"; exit 1; }
echo "server ready $(date -u +%T)"
for i in $(seq "$sweeps"); do
  python -m benchmarks.minionerec.grpc_load --work "$work" --out-dir "$out/sweep$i" --url "grpc://$addr" ${LOAD_FLAGS:-} | tee "$out/sweep$i.md"
done
python -m benchmarks.minionerec.run --work "$work" --out-dir "$out" --url "grpc://$addr" ${RUN_FLAGS:-}
stop
trap - EXIT
grep -h "^PRD2-COUNTERS" "$out/server.log" | tee "$out/counters.txt" || true
