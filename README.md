# S06: quy trình và vòng sửa lỗi có giới hạn

- [SKILL.md](.agents/skills/pytest-case-writer/SKILL.md): các bước đánh số, điểm quyết định, điểm dừng, `max_retries = 3`.
- [evidence/fail-fix-pass.log](evidence/fail-fix-pass.log): cài một test sai, agent sửa và pass.
- [evidence/stop-and-report.log](evidence/stop-and-report.log): cài lỗi trong `app/`, agent dừng và báo.

Chạy lại: `python evidence/run_loop.py` (cần Claude Code).

Giới hạn: `max_retries` là chỉ dẫn trong SKILL.md, không có cơ chế đếm cứng; chưa thử trường hợp dùng hết 3 lượt.
