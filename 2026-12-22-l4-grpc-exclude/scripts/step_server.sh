#!/usr/bin/env bash
# One gRPC server with excluded_sids on; the full split with each row's history as its list, then without lists, then the edge cases.
# SERVE="..." step_server.sh OUT WORK MINIONEREC_DIR EDGE_SCRIPT. Run from the vLLM-GR checkout, its environment first on PATH.
# The prefix cache is off, as in the #1284 run whose results equal the local engine's.
set -euo pipefail
out="$1" work="$2" mr="$3" edge="$4"
addr=127.0.0.1:50051
mkdir -p "$out"
python -m benchmarks.minionerec.run --work "$work" --out-dir "$out" --exclude-seen "$mr" --write-server-config
grep enable_sid_exclusions "$out/server.yaml"
setsid ${SERVE:-vllm} serve --gr --grpc --host 127.0.0.1 --port 50051 --config "$out/server.yaml" \
  --gr.beam_batch_sizes "$BATCH_SIZES" --no-enable-prefix-caching > "$out/server.log" 2>&1 &
pid=$!
stop() {  # ask first, then force, so that the next step finds a free GPU
  kill "$pid" 2>/dev/null || true
  for _ in $(seq 90); do kill -0 "$pid" 2>/dev/null || break; sleep 1; done
  kill -9 -- "-$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
}
trap stop EXIT
ready=
echo "server starting $(date -u +%T)"
for _ in $(seq 100); do
  python -c "import grpc; grpc.channel_ready_future(grpc.insecure_channel('$addr')).result(timeout=5)" 2> /dev/null && { ready=1; break; }
  kill -0 "$pid" || { tail -50 "$out/server.log"; exit 1; }
done
[ -n "$ready" ] || { echo "server not ready"; tail -50 "$out/server.log"; exit 1; }
echo "server ready $(date -u +%T)"
rc=0
python -m benchmarks.minionerec.run --work "$work" --out-dir "$out/exclude" --exclude-seen "$mr" --url "grpc://$addr" || rc=1
python -m benchmarks.minionerec.run --work "$work" --out-dir "$out/plain" --url "grpc://$addr" || rc=1
PYTHONPATH=. python "$edge" "$addr" "$work" "$mr" "$out" || rc=1
stop
trap - EXIT
grep -h "^PRD2-COUNTERS" "$out/server.log" | tee "$out/counters.txt" || true
exit $rc
