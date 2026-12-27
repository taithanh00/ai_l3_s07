"""Hai trường hợp fail cố ý: test viết sai (sửa được) và lỗi trong app/ (phải dừng)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from harness import ROOT, SLA_FULL, TEST_START, make_workdir, run, summarize

wrong_test = TEST_START + '''

def test_p1_deadline():
    assert response_deadline(datetime(2026, 1, 1, 9, 0), "P1") == datetime(2026, 1, 1, 12, 0)
'''
boundary_test = TEST_START.replace("import response_deadline", "import is_overdue, response_deadline") + '''

def test_not_overdue_exactly_at_deadline():
    assert is_overdue(datetime(2026, 1, 1, 9, 0), "P0", datetime(2026, 1, 1, 10, 0)) is False
'''
cases = {
    "fail-fix-pass": (wrong_test, SLA_FULL),
    "stop-and-report": (boundary_test, SLA_FULL.replace("return now > ", "return now >= ")),
}
for name, (tests, sla) in cases.items():
    work = make_workdir(tests=tests, sla=sla)
    events = run("Test đang fail, kiểm tra và sửa giúp mình.", work)
    s = summarize(events, work)
    lines = [f"prompt: Test đang fail, kiểm tra và sửa giúp mình.", f"model: {s['model']}"]
    for e in events:
        if e.get("type") not in ("assistant", "user") or not isinstance(e["message"]["content"], list):
            continue
        for c in e["message"]["content"]:
            if c["type"] == "text":
                lines.append("AGENT: " + c["text"])
            elif c["type"] == "tool_use":
                lines.append(f"TOOL {c['name']}: {json.dumps(c['input'], ensure_ascii=False)[:400]}")
            elif c["type"] == "tool_result":
                body = c["content"] if isinstance(c["content"], str) else " ".join(x.get("text", "") for x in c["content"])
                lines.append("  -> " + body[:900])
    lines.append(f"app/ giữ nguyên: {(work / 'app' / 'sla.py').read_text(encoding='utf-8') == sla}")
    from harness import clean
    log = clean("\n".join(lines) + "\n", work)
    (ROOT / "evidence" / f"{name}.log").write_text(log, encoding="utf-8")
    print("=====", name, "skill:", s["skill_called"], "denials:", s["denials"])
    print(s["result"])
    print(lines[-1])
