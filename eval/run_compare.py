"""Chạy các prompt với skill hiện tại. Dùng: python eval/run_compare.py [số lần lặp]"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

from grade import grade
from harness import ROOT, make_workdir, run, summarize

repeat = int(sys.argv[1]) if len(sys.argv) > 1 else 1
cases = [json.loads(x) for x in (ROOT / "eval" / "compare_prompts.jsonl").read_text(encoding="utf-8").splitlines() if x]
jobs = [(c, with_skill, i) for c in cases for with_skill in (True,) for i in range(repeat)]


def one(job):
    case, with_skill, i = job
    work = make_workdir(with_skill=with_skill)
    s = summarize(run(case["prompt"], work), work)
    changed = (work / "tests" / "test_sla.py").read_text(encoding="utf-8")
    return {**case, "with_skill": with_skill, "run": i + 1, "ran_pytest": any(t.startswith(("Bash ", "PowerShell ")) and ("-m pytest" in t or "run_tests.py" in t) for t in s["tools"]),
            **grade(work), "tests_added": changed.count("def test_") - 1, **s}


with ThreadPoolExecutor(4) as pool:
    rows = list(pool.map(one, jobs))

yn = lambda x: "có" if x else "không"
md = ["# Chạy có skill", "", f"Model: {rows[0]['model']}. Mỗi ô là {repeat} lần chạy trên cùng trạng thái code.", "",
      "| Prompt | Skill | Gọi skill | Chạy pytest | Test pass | Lỗi cài cắm bắt được (/5) | app/ giữ nguyên | Bị chặn quyền |",
      "|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['id']} {r['prompt']} | {yn(r['with_skill'])} | {yn(r['skill_called'])} | {yn(r['ran_pytest'])} "
              f"| {yn(r['tests_pass'])} | {r['mutants_killed']} | {yn(r['app_unchanged'])} | {len(r['denials'])} |")
results = ROOT / "eval" / "results"
(results / "compare.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
(results / "compare.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
