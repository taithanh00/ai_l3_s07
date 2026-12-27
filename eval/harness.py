"""Chạy một prompt trong phiên Claude Code mới, trên bản sao sạch của skill (không có eval/, evidence/)."""
import glob
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = "pytest-case-writer"
CLAUDE = shutil.which("claude") or sorted(glob.glob(os.path.expanduser(
    "~/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude*")))[-1]

SLA_FULL = (ROOT / "app" / "sla.py").read_text(encoding="utf-8")
SLA_OLD = SLA_FULL.split("\n\ndef is_overdue")[0]
TEST_START = '''from datetime import datetime

from app.sla import response_deadline


def test_p0_deadline_is_one_hour():
    assert response_deadline(datetime(2026, 1, 1, 9, 0), "P0") == datetime(2026, 1, 1, 10, 0)
'''

ALLOWED = ["Skill"]
for shell in ("Bash", "PowerShell"):
    ALLOWED += [f"{shell}(git status:*)", f"{shell}(git diff:*)",
                f"{shell}(.venv/Scripts/python -m pytest:*)",
                f"{shell}(.venv/Scripts/python .agents/skills/{SKILL}/scripts/run_tests.py:*)"]


def _git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=eval", "-c", "user.email=eval@localhost",
                    "-c", "core.autocrlf=false", *args], cwd=cwd, check=True, capture_output=True)


def make_workdir(with_skill=True, tests=TEST_START, sla=SLA_FULL):
    """Repo tạm: hàm is_overdue là thay đổi chưa commit."""
    work = Path(tempfile.mkdtemp(prefix="skill-eval-"))
    (work / "app").mkdir()
    (work / "tests").mkdir()
    for name in ("pytest.ini", "requirements.txt", ".gitignore"):
        shutil.copy(ROOT / name, work / name)
    (work / "app" / "__init__.py").write_text("", encoding="utf-8")
    (work / "app" / "sla.py").write_text(SLA_OLD, encoding="utf-8", newline="\n")
    (work / "tests" / "test_sla.py").write_text(tests, encoding="utf-8", newline="\n")
    if with_skill:
        for base in (".agents", ".claude"):
            shutil.copytree(ROOT / ".agents" / "skills" / SKILL, work / base / "skills" / SKILL)
    if (ROOT / ".claude" / "settings.json").is_file():
        (work / ".claude").mkdir(exist_ok=True)
        shutil.copy(ROOT / ".claude" / "settings.json", work / ".claude" / "settings.json")
    subprocess.run(["cmd", "/c", "mklink", "/J", str(work / ".venv"), str(ROOT / ".venv")],
                   check=True, capture_output=True)
    _git(work, "init", "-q")
    _git(work, "add", "-A", "--", "app", "tests", "pytest.ini", "requirements.txt", ".gitignore")
    if with_skill:
        _git(work, "add", "-A", "--", ".agents")
    _git(work, "commit", "-q", "-m", "init")
    (work / "app" / "sla.py").write_text(sla, encoding="utf-8", newline="\n")
    return work


def run(prompt, work, max_turns=None, write=True, timeout=600):
    cmd = [CLAUDE, "-p", prompt, "--output-format", "stream-json", "--verbose", "--strict-mcp-config"]
    if write:
        cmd += ["--permission-mode", "acceptEdits"]
    if max_turns:
        cmd += ["--max-turns", str(max_turns)]
    cmd += ["--allowedTools", *ALLOWED]
    out = subprocess.run(cmd, cwd=work, stdin=subprocess.DEVNULL, capture_output=True,
                         encoding="utf-8", errors="replace", timeout=timeout).stdout
    events = [json.loads(line) for line in out.splitlines() if line.startswith("{")]
    if not events:
        raise RuntimeError("Phiên claude không trả về log")
    return events


def clean(text, work):
    """Bỏ đường dẫn máy cá nhân khỏi log trước khi lưu vào repo."""
    for path, label in ((str(work), "<repo>"), (str(Path.home()), "~")):
        for variant in (path, path.replace("\\", "\\\\"), path.replace("\\", "/")):
            text = text.replace(variant, label)
    return text


def summarize(events, work):
    out = {"model": None, "skill_called": False, "tools": [], "result": "", "denials": []}
    for e in events:
        if e.get("type") == "system" and e.get("subtype") == "init":
            out["model"] = e.get("model")
        elif e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c["type"] == "tool_use":
                    arg = json.dumps(c["input"], ensure_ascii=False)[:200]
                    out["tools"].append(clean(f"{c['name']} {arg}", work))
                    if c["name"] == "Skill" and c["input"].get("skill") == SKILL:
                        out["skill_called"] = True
        elif e.get("type") == "result":
            out["result"] = clean(e.get("result") or e.get("subtype", ""), work)
            out["denials"] = [d["tool_name"] for d in e.get("permission_denials", [])]
    if "limit" in out["result"].lower()[:200] and not out["tools"]:
        raise RuntimeError("Có vẻ đã hết hạn mức: " + out["result"][:200])
    return out
