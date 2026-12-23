"""Pinned downloads: the model, its item table, the purchases that say which product of a shared code is bought most."""
import os, shutil, sys
from pathlib import Path
from huggingface_hub import hf_hub_download as g, snapshot_download
W = Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True)
skip = ["*.safetensors", "*.index.json"] if os.environ.get("PRD2_NO_WEIGHTS") else None
snapshot_download("eugeneyan/semantic-id-qwen3-8b-video-games", revision="9a0be4af72f6ff056c7ccc6ae6c87a18dfe2b0be", local_dir=W / "model", ignore_patterns=skip)
shutil.copy(g("eugeneyan/video-games-semantic-ids-mapping", "data/train-00000-of-00001.parquet", repo_type="dataset", revision="d1c2966c6911cdc11a76ec776e9055d9bb3e2804"), W / "items.parquet")
shutil.copy(g("McAuley-Lab/Amazon-Reviews-2023", "benchmark/5core/timestamp_w_his/Video_Games.train.csv", repo_type="dataset", revision="2b6d039ed471f2ba5fd2acb718bf33b0a7e5598e"), W / "purchases.csv")
print(sum(f.stat().st_size for f in W.rglob("*") if f.is_file()) / 1e9, "GB")
