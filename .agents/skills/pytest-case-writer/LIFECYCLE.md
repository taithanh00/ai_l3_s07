# Phụ trách, phiên bản, ngừng dùng

- **Owner:** xem `metadata.owner` trong `SKILL.md`. Owner duyệt mọi PR sửa skill.
- **Phiên bản (SemVer):** MAJOR khi đổi quy trình hoặc quyền theo cách không tương thích; MINOR khi thêm khả năng; PATCH khi sửa lỗi, sửa câu chữ.
- **Review:** ba tháng một lần (`metadata.next-review`), và khi đổi model hoặc phiên bản pytest.
- **Ngừng dùng (deprecation):**
  1. Đánh dấu `[DEPRECATED]` ở đầu `description`, ghi skill thay thế và ngày gỡ vào CHANGELOG.
  2. Giữ tối thiểu 30 ngày.
  3. Gỡ thư mục skill trong một bản MAJOR.
  - Xem xét ngừng dùng khi Precision hoặc Recall dưới 0.8, hoặc khi repo không còn dùng pytest.
