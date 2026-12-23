#!/usr/bin/env bash
# The table server alone, held to about 8 GB of the L4's memory. Same rows, same answers? step_cap.sh OUT WORK REF OFFICE_OUT
set -euo pipefail
pkg="$(cd "$(dirname "$0")" && pwd)"; out="$1" work="$2" ref="$3" full="$4"; mkdir -p "$out"
source "$pkg/serve_lib.sh"
python "$pkg/subset.py" "$work" "$out/work200" "$ref"
total=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2> /dev/null || echo 23034)
util=$(python -c "print(round(${PRD2_CAP_MIB:-7600} / $total, 3))")  # vLLM's own budget; the rest of 8192 MiB is for what it does not count
echo "gpu_memory_utilization $util of $total MiB"
(while sleep 0.2; do nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits; done > "$out/memory_mib.txt" 2> /dev/null) & sampler=$!
python -m benchmarks.minionerec.run --work "$out/work200" --out-dir "$out" --batch-size 1 --gpu-memory-utilization "$util" --write-server-config
start 50051 "$out/server.yaml" "$out/server.log"
python -m benchmarks.minionerec.run --work "$out/work200" --out-dir "$out" --batch-size 1 --url grpc://127.0.0.1:50051
kill $sampler || true
python - "$out" "$full" "$util" "$total" <<'P'
import json, sys
from pathlib import Path
out, full, util, total = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
a, b = (json.loads((d / "predictions.json").read_text()) for d in (out, full / "table"))
used = [int(x) for x in (out / "memory_mib.txt").read_text().split()] or [0]
res = {"gpu_memory_utilization": util, "total_mib": total, "peak_used_mib": max(used), "rows": len(a), "same 50 in the same order": sum(x["predict"] == y["predict"] for x, y in zip(a, b, strict=True))}
res["pass"] = res["same 50 in the same order"] == len(a) and max(used) <= 8192
(out / "cap.json").write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res)); sys.exit(not res["pass"])
P
stop_all; trap - EXIT
find "$out/work200" -type l -exec unlink {} \;
