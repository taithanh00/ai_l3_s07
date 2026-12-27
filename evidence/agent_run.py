"""Phiên agent thật: skill phải chạy test qua script."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from harness import ROOT, make_workdir, run, summarize

work = make_workdir()
s = summarize(run("Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu.", work), work)
(ROOT / "evidence" / "agent-run.json").write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(s, ensure_ascii=False, indent=2))
