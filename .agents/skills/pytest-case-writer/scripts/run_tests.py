"""Chạy pytest với đầu vào đã kiểm tra. Dùng: run_tests.py [tests/test_x.py ...]

Mã thoát: 0 pass, 1 fail, 2 từ chối đầu vào.
Đây không phải sandbox: pytest vẫn thực thi code Python trong repo.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd().resolve()
TESTS = ROOT / "tests"
NAME = re.compile(r"test_\w+\.py")


def reject(reason):
    print(f"TỪ CHỐI: {reason}", file=sys.stderr)
    sys.exit(2)


def check(arg):
    if arg.startswith("-"):
        reject(f"không nhận tùy chọn dòng lệnh: {arg}")
    path = (ROOT / arg).resolve()
    if not path.is_relative_to(TESTS):
        reject(f"chỉ chạy file trong tests/: {arg}")
    if not NAME.fullmatch(path.name) or not path.is_file():
        reject(f"không phải file test_*.py đang tồn tại: {arg}")
    return str(path)


def main(args):
    if not TESTS.is_dir():
        reject("phải chạy từ thư mục gốc của repo (không thấy tests/)")
    targets = [check(a) for a in args] or [str(TESTS)]
    sys.exit(subprocess.run([sys.executable, "-m", "pytest", "-q", *targets], timeout=120).returncode)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
