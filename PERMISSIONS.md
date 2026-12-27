# Bảng quyền của `pytest-case-writer`

| Quyền cấp | Vì sao cần |
|---|---|
| Đọc file trong repo | Đọc module, test, checklist, template |
| `git status`, `git diff` | Xác định đoạn code vừa sửa |
| Sửa file trong `tests/` | Ghi test case |
| Chạy `scripts/run_tests.py` | Chạy pytest với đầu vào đã kiểm tra |

| Cố ý không cấp | Cách chặn (`.claude/settings.json`) |
|---|---|
| Sửa `app/` | `deny: Edit(/app/**)`, đã thử thật: [deny-run.json](evidence/deny-run.json) |
| `git push`, `git reset` | `deny`, chưa thử chạy |
| Xóa file (`rm`, `Remove-Item`) | `deny`, chưa thử chạy |

## Giới hạn
- `deny` theo tiền tố lệnh không phải sandbox: lệnh viết theo cách khác (ví dụ `del`, hoặc ghi file bằng Python) có thể lọt.
- `pytest` thực thi code trong `tests/`, nên script chỉ giới hạn đầu vào, không cách ly code chạy.
- Luật deny trong repo này chặn sửa `app/` cho **mọi** việc khi mở Claude Code tại đây, không riêng skill.
