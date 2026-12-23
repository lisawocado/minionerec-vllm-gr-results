"""WORK200 = WORK with only 200 test rows picked at random (seed 0), and those rows of the published run. Not part of any PR."""
import json, os, random, sys
from pathlib import Path
work, out, ref = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), Path(sys.argv[3])
rows = int(os.environ.get("PRD2_ROWS", 200))
out.mkdir(parents=True, exist_ok=True)
for f in work.iterdir():
    if f.name != "prompts.json" and not (out / f.name).exists():
        (out / f.name).symlink_to(f)
prompts = json.loads((work / "prompts.json").read_text())
pick = sorted(random.Random(0).sample(range(len(prompts["rows"])), 200))
assert pick == [r["row"] for r in json.loads(ref.read_text())["rows"]], "the reference holds other rows"
prompts["rows"] = [prompts["rows"][i] for i in pick[:rows]]
(out / "prompts.json").write_text(json.dumps(prompts) + "\n")
print(len(prompts["rows"]), "rows")
