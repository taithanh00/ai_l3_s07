---
name: pytest-case-writer
description: >-
  Viết, bổ sung và sửa test case pytest cho module Python trong repo này, rồi chạy bộ test thật.
  Dùng khi người dùng yêu cầu viết test, thêm test còn thiếu, tăng độ phủ, sửa test đang fail,
  hoặc cần test chứng minh đoạn code Python vừa sửa chạy đúng. Không dùng khi chỉ hỏi lý thuyết
  kiểm thử, giải thích code, chỉ chạy hoặc review mà không viết gì, chỉ liệt kê ý tưởng test,
  refactor code, hay test cho ngôn ngữ khác.
metadata:
  owner: "taithanh00"
  version: "1.0.0"
  last-reviewed: "2026-12-27"
  next-review: "2027-03-27"
---

# Viết và sửa test case pytest

Lệnh chạy test (Linux/macOS: `.venv/bin/python`), gọi là **RUN**:
`.venv/Scripts/python .agents/skills/pytest-case-writer/scripts/run_tests.py`

## Quy trình

1. **Phạm vi.** Chạy `git status`, `git diff` để biết hàm nào vừa đổi. Người dùng chỉ rõ module thì theo module đó.
2. **Đọc** module và `tests/test_<module>.py`.
3. **Chọn nhánh.**
   - Người dùng báo test đang fail: chạy RUN, rồi sang bước 6.
   - Còn lại: sang bước 4.
4. **Liệt kê case thiếu** theo [references/test-checklist.md](references/test-checklist.md). Không thiếu gì thì báo và dừng.
5. **Viết test** theo [templates/test_template.py](templates/test_template.py), thêm vào file test, rồi chạy RUN.
6. **Xử lý kết quả.**
   - Mã 0: sang bước 8.
   - Mã 2 (script từ chối): báo lý do và **dừng**.
   - Mã 1: sang bước 7.
7. **Vòng sửa, tối đa `max_retries = 3`.** Mỗi lượt ghi `Lượt n/3: nguyên nhân → thay đổi`.
   - Xác định mong đợi đúng từ docstring và hằng số trong `app/`.
   - Test viết sai: sửa test, chạy lại RUN, quay về bước 6.
   - `app/` sai so với docstring: **dừng ngay**, báo lỗi, không sửa `app/`, không đổi test cho khớp lỗi.
   - Không rõ bên nào đúng, hoặc đã hết 3 lượt: **dừng** và hỏi người dùng.
8. **Báo cáo:** case đã thêm hoặc sửa, số lượt đã dùng, output thật của RUN.

## Giới hạn

- Chỉ sửa file trong `tests/`.
- Không xóa, skip hay nới lỏng assert để test pass.
- Script từ chối hoặc không chạy được thì nói rõ, không tìm đường khác, không báo là đã pass.
