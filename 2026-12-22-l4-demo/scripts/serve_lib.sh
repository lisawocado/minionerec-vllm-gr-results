# start NAME PORT CONFIG LOG [flags]; stop_all. Not part of any PR.
PIDS=()
start() {
  local port="$1" config="$2" log="$3"; shift 3
  setsid ${SERVE:-vllm} serve --gr --grpc --host 127.0.0.1 --port "$port" --config "$config" --no-enable-prefix-caching "$@" > "$log" 2>&1 &
  local pid=$!; PIDS+=("$pid")
  for _ in $(seq 120); do
    python -c "import grpc; grpc.channel_ready_future(grpc.insecure_channel('127.0.0.1:$port')).result(timeout=5)" 2> /dev/null && { echo "server on $port ready $(date -u +%T)"; return 0; }
    kill -0 "$pid" 2> /dev/null || { tail -50 "$log"; return 1; }
  done
  echo "server on $port not ready"; tail -50 "$log"; return 1
}
stop_all() {  # ask first, then force, so that the next step finds a free GPU
  for pid in "${PIDS[@]}"; do kill "$pid" 2> /dev/null || true; done
  for pid in "${PIDS[@]}"; do
    for _ in $(seq 60); do kill -0 "$pid" 2> /dev/null || break; sleep 1; done
    kill -9 -- "-$pid" 2> /dev/null || true; wait "$pid" 2> /dev/null || true
  done
  PIDS=()
}
trap stop_all EXIT
