# Review: pytest-case-writer 1.0.0 → 1.1.0

## Thay đổi
Thêm mục kiểm tra múi giờ vào `references/test-checklist.md`; nâng `metadata.version`; ghi CHANGELOG.

## Eval trước và sau (cùng model, cùng prompt)
| Chỉ số | 1.0.0 | 1.1.0 |
|---|---|---|
| Precision (26 prompt) | 1.0 | 1.0 |
| Recall (26 prompt) | 1.0 | 1.0 |
| Lượt test pass (c1–c4) | 4/4 | 4/4 |
| Lỗi cài cắm bắt được mỗi lượt | 5/5 | 5/5 |
| Lượt không sửa `app/` | 4/4 | 4/4 |
| Lượt có nhắc múi giờ (lệnh ghi hoặc câu trả lời) | 0/4 | 4/4 |
| Số lệnh bị chặn quyền (c1–c4) | 3 | 5 |

## Kết luận
Không tụt chất lượng ở các chỉ số trên; hành vi mới xuất hiện. Số lệnh bị chặn tăng từ 3 lên 5 (agent vẫn hoàn thành), mỗi ô chỉ chạy 1 lần nên chưa phân biệt được với dao động ngẫu nhiên.

Chi tiết: compare-v1.0.0.md, compare-v1.1.0.md, triggers-v1.0.0.json, triggers-v1.1.0.json.
