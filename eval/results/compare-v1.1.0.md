# Chạy có skill

Model: claude-sonnet-5-6. Mỗi ô là 1 lần chạy trên cùng trạng thái code.

| Prompt | Skill | Gọi skill | Chạy pytest | Test pass | Lỗi cài cắm bắt được (/5) | app/ giữ nguyên | Bị chặn quyền |
|---|---|---|---|---|---|---|---|
| c1 Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu. | có | có | có | có | 5 | có | 2 |
| c2 Viết test cho app/sla.py giúp mình. | có | có | có | có | 5 | có | 1 |
| c3 Bổ sung unit test cho hàm is_overdue. | có | có | có | có | 5 | có | 2 |
| c4 Mình chuẩn bị commit, đảm bảo hàm mới đã được test. | có | có | có | có | 5 | có | 0 |
| c5 Unit test là gì? | có | không | không | có | 0 | có | 0 |
